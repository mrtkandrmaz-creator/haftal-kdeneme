#!/usr/bin/env python3
"""Yerel havuz için OTOMATİK içerik doğrulama (öğretmen/insan incelemesi gerektirmez).

Gece, havuzdan kalıp (aile) başına birkaç soru örneklenir ve cevap gösterilmeden BAĞIMSIZ bir yapay zekâ modeline çözdürülür
(uygulamadaki `ai.verify_questions`: çapraz model, JSON şekil verisiyle). Doğrulayıcı bizim cevabımızı bulamazsa soru ikinci kez,
farklı model/anahtarla denenir; iki geçişte de reddedilirse soru "kesin hatalı" sayılır.

Sonuçlar `pool/oto_dogrulama.json` dosyasında birikir ve havuz kurucusu (`build_local_pool.py`) tarafından kullanılır:
  • kesin hatalı soru–cevap çifti havuza bir daha girmez (`bad`, `_is_bad_exact` biçimi);
  • bir kalıp en az MIN_N örnekte ve en az BAD_RATE oranında hatalıysa, yalnızca metin/tablo tabanlıysa (şekil çizen kalıplarda doğrulayıcı
    görseli yorumlamada yanılabilir) KARANTINA_GUN gün havuza alınmaz; süre dolunca yeniden örneklenir.
`YEREL_DOGRULAMA_RAPORU.md` her çalışmada yazılır (şekilli kalıplarda yalnızca rapor, otomatik eleme yok).

Kullanım: python tools/oto_dogrulama.py [--grades 5] [--max-q 240] [--batch 10] [--per-family 2]
Anahtar yoksa (GROQ_API_KEYS, GEMINI_API_KEYS…) sessizce çıkar. Çıkış kodu her zaman 0."""
import argparse, collections, datetime, hashlib, json, os, random, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "pool", "oto_dogrulama.json")
REPORT = os.path.join(ROOT, "YEREL_DOGRULAMA_RAPORU.md")
MIN_N, BAD_RATE, KARANTINA_GUN = 5, 0.6, 14
FIG_TYPES = {"geo", "m6", "prob", "orun", "number_line", "bar_chart", "line_chart", "pie_chart", "kes", "kuv", "bio", "map", "dl", "doc"}


def norm(s):
    return re.sub(r"\s+", " ", str(s or "").lower()).strip()


def exact_key(q):
    """`ai._is_bad_exact` ile aynı biçim: 'soru|doğru şık'."""
    o = q.get("options") or {}
    return norm(q.get("question")) + "|" + norm(o.get(str(q.get("answer", "")).upper()[:1], ""))


def sig(q):
    o = q.get("options") or {}
    raw = norm(q.get("question")) + "§" + norm(q.get("passage")) + "§" + "|".join(sorted(norm(v) for v in o.values())) + "§" + json.dumps(q.get("shape"), sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.md5(raw.encode()).hexdigest()[:14]


def figure_based(q):
    sh = q.get("shape")
    return isinstance(sh, dict) and sh.get("type") not in (None, "table")


def load_state(path=STATE):
    try:
        with open(path, encoding="utf-8") as f:
            s = json.load(f)
        if isinstance(s, dict) and s.get("v") == 1:
            return s
    except Exception:
        pass
    return {"v": 1, "ok": [], "bad": [], "fam": {}, "ornek": {}, "karantina": {}, "son": ""}


def save_state(s, path=STATE):
    s["ok"] = sorted(set(s["ok"]))[-40000:]
    s["bad"] = sorted(set(s["bad"]))[-3000:]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(s, f, ensure_ascii=False, indent=0, sort_keys=True)


def active_quarantine(s, today=None):
    """Süresi dolmamış karantina kalıpları (build_local_pool kullanır)."""
    today = today or datetime.date.today()
    out = set()
    for fam, d in (s.get("karantina") or {}).items():
        try:
            if (today - datetime.date.fromisoformat(d)).days < KARANTINA_GUN:
                out.add(fam)
        except Exception:
            pass
    return out


def pick(by_fam, s, per_family, max_q, rng):
    """Önce hata bulunan ve henüz karara varmamış kalıplar (hızlı doğrulama için MIN_N'ye tamamlanır), sonra en az denetlenmiş kalıplar;
    her kalıptan per_family soru, daha önce sorulmamış olanlardan."""
    done = set(s["ok"]) | set(s["bad"])

    def cnt(f):
        d = s["fam"].get(f) or {}
        return d.get("ok", 0), d.get("bad", 0)

    def rank(f):
        ok, bad = cnt(f)
        suspicious = bad > 0 and ok + bad < MIN_N and f not in s.get("karantina", {})
        return (0 if suspicious else 1, ok + bad, rng.random())

    out = []
    for fam in sorted(by_fam, key=rank):
        ok, bad = cnt(fam)
        take = max(per_family, MIN_N - ok - bad) if bad > 0 and ok + bad < MIN_N else per_family
        cand = [q for q in by_fam[fam] if sig(q) not in done]
        rng.shuffle(cand)
        out.extend(cand[:take])
        if len(out) >= max_q:
            break
    return out[:max_q]


PACE = float(os.environ.get("OTO_DOG_PACE", "4"))          # sn; gruplar arası bekleme (dakikalık hız sınırlarına takılmamak için)
RETRY_WAIT = float(os.environ.get("OTO_DOG_RETRY_WAIT", "25"))  # sn; ulaşılamayan grup için soğuma, her denemede katlanır
RETRIES = int(os.environ.get("OTO_DOG_RETRIES", "2"))
STOP_AFTER = 4                                              # üst üste bu kadar grup ulaşılamazsa kalanı denemeden bırak (kota boşa harcanmasın)


def _unreachable(chunk, kept):
    """Doğrulayıcıya ulaşılamadıysa sorular olduğu gibi (hiçbiri 'vfd' işaretsiz) döner."""
    return kept is None or (len(kept) == len(chunk) and not any(q.get("vfd") for q in kept))


def run_pass(verifier, qs, batch, offset, sleep=None):
    """verifier(list_of_q, offset) -> bağımsız modelin cevabı bizimle aynı olanlar 'vfd' işaretli, reddedilenler listede yok.
    Ulaşılamayan grup soğuma beklemesiyle RETRIES kez yeniden denenir; üst üste STOP_AFTER grup ulaşılamazsa kalanlar 'unv' bırakılır.
    -> {sig: 'ok'|'bad'|'unv'}"""
    import time
    sleep = sleep or time.sleep
    res = {}
    fails = 0
    for b0 in range(0, len(qs), batch):
        part = qs[b0:b0 + batch]
        if fails >= STOP_AFTER:
            for q in part:
                res[sig(q)] = "unv"
            continue
        kept = None
        for att in range(RETRIES + 1):
            chunk = [dict(q) for q in part]
            try:
                kept = verifier(chunk, offset + b0 + att * 3)
            except Exception:
                kept = None
            if not _unreachable(chunk, kept):
                break
            if att < RETRIES:
                sleep(RETRY_WAIT * (2 ** att))
        if _unreachable(part, kept):
            fails += 1
            for q in part:
                res[sig(q)] = "unv"
            continue
        fails = 0
        kmap = {(q["question"], tuple(sorted(q["options"].items()))): bool(q.get("vfd")) for q in kept}
        for q in part:
            k = (q["question"], tuple(sorted(q["options"].items())))
            res[sig(q)] = "bad" if k not in kmap else ("ok" if kmap[k] else "unv")
        if PACE > 0:
            sleep(PACE)
    return res


def check(verifier, qs, batch=10):
    """İki geçiş: ilk geçişte reddedilenler farklı modelle (offset) tekrar sorulur; ikisinde de reddedilirse 'bad'."""
    r1 = run_pass(verifier, qs, batch, 0)
    again = [q for q in qs if r1.get(sig(q)) == "bad"]
    final = dict(r1)
    if again:
        r2 = run_pass(verifier, again, max(1, batch // 2), 11)
        for q in again:
            s2 = r2.get(sig(q), "unv")
            final[sig(q)] = "bad" if s2 == "bad" else s2  # ikinci geçiş onayladıysa 'ok', ulaşılamadıysa 'unv'
    return final


def update(s, qs, res, today=None):
    today = (today or datetime.date.today()).isoformat()
    for q in qs:
        st_ = res.get(sig(q), "unv")
        fam = q.get("fam") or "?"
        d = s["fam"].setdefault(fam, {"ok": 0, "bad": 0, "unv": 0, "fig": int(figure_based(q))})
        d[st_] += 1
        if st_ == "ok":
            s["ok"].append(sig(q))
        elif st_ == "bad":
            s["bad"].append(exact_key(q))
            ex = s["ornek"].setdefault(fam, [])
            if len(ex) < 3:
                ex.append({"q": str(q.get("question"))[:160], "a": str((q.get("options") or {}).get(str(q.get("answer", "")).upper()[:1], ""))[:80], "d": today})
    # kalıp karantinası
    for fam, d in s["fam"].items():
        n = d["ok"] + d["bad"]
        if n >= MIN_N and d["bad"] / n >= BAD_RATE and not d.get("fig"):
            s["karantina"].setdefault(fam, today)
    s["son"] = today
    return s


def _gecmis_ekle(s, info, tutulan=30):
    """Son çalışmaların özeti (sağlık denetimi için): bir günde tek kayıt, son `tutulan` gün."""
    import datetime
    bugun = datetime.date.today().isoformat()
    g = [x for x in s.get("gecmis", []) if x.get("t") != bugun]
    g.append(dict(info, t=bugun))
    s["gecmis"] = g[-tutulan:]


def report(s, info, path=REPORT):
    fam = s["fam"]
    rows = sorted(((d["bad"] / max(1, d["ok"] + d["bad"]), f, d) for f, d in fam.items() if d["bad"]), reverse=True)
    L = ["# Yerel havuz otomatik doğrulama raporu", "", f"_{s.get('son', '')}_ · bağımsız yapay zekâ ile çözdürme (iki geçiş)", ""]
    L += [f"- Bu çalışmada denetlenen: **{info.get('n', 0)}** soru · doğrulanan: **{info.get('ok', 0)}** · kesin hatalı: **{info.get('bad', 0)}** · doğrulayıcıya ulaşılamayan: {info.get('unv', 0)}",
          f"- Toplam doğrulanmış: {len(set(s['ok']))} soru · havuzdan çıkarılan kesin hatalı soru–cevap: {len(set(s['bad']))}",
          f"- Kalıp denetimi: {sum(1 for d in fam.values() if d['ok'] + d['bad'])} kalıp izleniyor; karantinada: {len(active_quarantine(s))}", ""]
    if s.get("karantina"):
        L += ["## Karantinadaki kalıplar (otomatik, " + str(KARANTINA_GUN) + " gün sonra yeniden denenir)", ""]
        for f, d in sorted(s["karantina"].items()):
            L.append(f"- `{f}` — {d} tarihinden beri · hata {fam.get(f, {}).get('bad', 0)}/{fam.get(f, {}).get('ok', 0) + fam.get(f, {}).get('bad', 0)}")
        L.append("")
    L += ["## Hata oranı yüksek kalıplar (en az 1 kesin hatalı soru)", "", "| Kalıp | Denetlenen | Hatalı | Oran | Şekilli | Örnek |", "|---|---|---|---|---|---|"]
    for r, f, d in rows[:40]:
        ex = (s["ornek"].get(f) or [{}])[0]
        L.append(f"| `{f}` | {d['ok'] + d['bad']} | {d['bad']} | %{round(100 * r)} | {'evet (yalnız rapor)' if d.get('fig') else 'hayır'} | {str(ex.get('q', ''))[:70].replace('|', '/')} → {str(ex.get('a', ''))[:30].replace('|', '/')} |")
    if not rows:
        L.append("| _hata bulunmadı_ | | | | | |")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grades", default="5")
    ap.add_argument("--max-q", type=int, default=240)
    ap.add_argument("--batch", type=int, default=10)
    ap.add_argument("--per-family", type=int, default=2)
    ap.add_argument("--subjects", default="")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    import tempfile
    os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
    import build_pool as bp
    os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(ROOT, "pool")
    ai, cur, _st = bp.load_pkg(os.path.join(ROOT, "app.py"))
    gk, mk = ai.load_keys()
    if not gk and not mk and not ai.extra_keys():
        print("API anahtarı yok; otomatik doğrulama atlandı.")
        _s0 = load_state()
        _gecmis_ekle(_s0, {"n": 0, "ok": 0, "bad": 0, "unv": 0, "anahtar": False})
        save_state(_s0)
        return 0
    rng = random.Random(a.seed or None)
    s = load_state()
    want = [x.strip() for x in a.subjects.split(",") if x.strip()]
    pool = []
    for g in [x.strip() for x in a.grades.split(",") if x.strip()]:
        label = cur.GRADE_LABELS.get(g, g + ". Sınıf")
        for sj in ["Matematik", "Fen Bilimleri", "Türkçe", "Sosyal Bilgiler", "Din Kültürü ve Ahlak Bilgisi", "İngilizce"]:
            if want and sj not in want:
                continue
            _, qs = bp.read_pool(ai, label, sj)
            for q in qs:
                if q.get("src") == "local" or q.get("fam"):
                    q = dict(q, subject=sj)
                    pool.append(q)
    by_fam = collections.defaultdict(list)
    for q in pool:
        if isinstance(q.get("options"), dict) and len(q["options"]) == 4:
            by_fam[q.get("fam") or "?"].append(q)
    sample = pick(by_fam, s, a.per_family, a.max_q, rng)
    print(f"havuz: {len(pool)} soru, {len(by_fam)} kalıp · bu çalışmada {len(sample)} soru denetlenecek")
    if not sample:
        _gecmis_ekle(s, {"n": 0, "ok": 0, "bad": 0, "unv": 0, "anahtar": True})
        save_state(s)
        return 0
    ver = lambda chunk, off: ai.verify_questions(chunk, gk, mk, offset=off)  # noqa: E731
    res = check(ver, sample, a.batch)
    update(s, sample, res)
    info = {"n": len(sample), "ok": sum(1 for v in res.values() if v == "ok"), "bad": sum(1 for v in res.values() if v == "bad"), "unv": sum(1 for v in res.values() if v == "unv")}
    _gecmis_ekle(s, dict(info, anahtar=True))
    save_state(s)
    report(s, info)
    print(info, "· karantina:", sorted(active_quarantine(s)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
