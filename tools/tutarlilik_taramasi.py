#!/usr/bin/env python3
"""Havuz tutarlılık taraması: python tools/tutarlilik_taramasi.py [sınıf=5] [ders|hepsi] [çıktı.json]
Her soru için: yapı (4 tekil şık, cevap şıkta), güncel kalite kapıları (_norm_q), şekil–metin uyumu,
metindeki sayıların şekilde yazılı olması, cevabın şekilde/tabloda aynen görünmemesi, yinelenen soru."""
import collections, json, os, re, sys, tempfile, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
import build_pool as bp  # noqa

NUM = re.compile(r"\d+(?:[.,]\d+)?")
# birimli sayı: "12 cm", "3,5 kg", "40°", "5 N", "250 mL" …
_UNIT_NUM = re.compile(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:cm²|m²|cm2|m2|cm|mm|km|dm|kg|gram|litre|mL|ml|°|derece|\bN\b|\bg\b|\bm\b|\bL\b)(?![A-Za-zçğıöşüÇĞİÖŞÜ])")
SUBJ = ["Matematik", "Fen Bilimleri", "Türkçe", "Sosyal Bilgiler", "Din Kültürü ve Ahlak Bilgisi", "İngilizce"]


_HIPOTEZ = re.compile(r"asılırsa|eklenirse|çıkarılırsa|artırılırsa|azaltılırsa|ölçülecek|sürdürülürse|uzatılırsa|alınırsa|konulursa|konursa")


def nums(t):
    return {x.replace(",", ".") for x in NUM.findall(str(t))}


def scan(ai, qs, subject, lab):
    bad = collections.defaultdict(list)
    seen = {}
    for i, q in enumerate(qs):
        qt, ps, o, a, sh = str(q.get("question") or ""), str(q.get("passage") or ""), q.get("options"), str(q.get("answer") or "").upper()[:1], q.get("shape")
        tag = f"{q.get('fam','?')}|{(q.get('unit') or '')[:30]}"
        if not isinstance(o, dict) or sorted(o) != list("ABCD") or a not in "ABCD" or len({str(v).strip().lower() for v in o.values()}) < 4 or not str(o.get(a, "")).strip():
            bad["yapı"].append((tag, qt[:90]))
            continue
        k = hashlib.md5((qt + ps + json.dumps(o, sort_keys=True, ensure_ascii=False) + json.dumps(sh, sort_keys=True, ensure_ascii=False, default=str)).encode()).hexdigest()
        if k in seen:
            bad["yinelenen"].append((tag, qt[:90]))
        seen[k] = 1
        clean = {x: v for x, v in q.items() if x not in ("unit", "topics", "d", "ts", "pool", "local", "seed", "vfd", "_gp", "id", "tpl", "pid", "listen", "kz", "fam")}
        try:
            r = ai._norm_q(clean, subject)
        except Exception as e:  # noqa
            r = None
        if not r:
            bad["kapı"].append((tag, qt[:90]))
        elif str((r.get("options") or {}).get(r.get("answer"), "")).strip() != str(o.get(a, "")).strip():
            bad["kapı-cevap-değişti"].append((tag, qt[:90]))
        if isinstance(sh, dict):
            js = json.dumps(sh, ensure_ascii=False, default=str)
            body = qt.split("\n")[0] + " " + qt
            cm = nums(js) | nums(ps) | nums(" ".join(map(str, o.values())))
            # 1) ölçü değerleri (birimli sayılar: cm, m, kg, g, L, N, °…) şekilde/tabloda yazılı olmalı (proje kuralı)
            olc = [n.replace(",", ".") for n in _UNIT_NUM.findall(body)]
            # bilinen istisnalar: çizimin kendisi (açıölçer 0°, tanım sabitleri 90/180/360°, yay çiziminde her cisimde "100 g", "1 kg = 10 N" bilgisi)
            # ve soruda "…asılırsa / eklenirse / ölçülecek" gibi varsayımsal (sorulan) değerler
            skip = {"0", "90", "180", "360"} | ({"100"} if sh.get("sub_type") == "yay" else set()) | ({"1", "10"} if sh.get("sub_type") == "dina" else set())
            hip = " ".join(c for c in re.split(r"(?<=[.?!])\s+", body) if _HIPOTEZ.search(c))
            olc = [n for n in olc if n not in cm and n not in skip and n not in {x.replace(",", ".") for x in _UNIT_NUM.findall(hip)}]
            if olc:
                bad["ölçü-şekilde-yok"].append((tag, f"{olc[:4]} | {qt[:80]}"))
            # 2) diğer sayılar: yalnızca bilgi (sorulan değer, çizilen adet, hikâyedeki öncül ve binlik ayraç parçaları çoğu zaman şekilde yer almaz)
            if sh.get("type") in ("geo", "m6", "prob", "orun", "number_line", "bar_chart", "line_chart", "pie_chart", "table", "kes") and subject == "Matematik":
                miss = [n for n in nums(body) if n not in cm]
                miss = [n for n in miss if n not in ("0", "1", "2", "90", "180", "360", "100", "1000") and n not in olc]
                if miss:
                    bad["bilgi:sayı-şekilde-yok"].append((tag, f"{miss[:4]} | {qt[:80]}"))
            try:
                if ai.leaks_answer({"question": qt, "options": o, "answer": a, "shape": sh, "passage": ps}):
                    bad["cevap-sızıntı"].append((tag, qt[:90]))
            except Exception:
                pass
    _celiski(qs, bad)
    return bad


_NEG = re.compile(r"yanlış|doğru değil|söylenemez|değildir|olmaz|incorrect|not correct|false|except", re.I)
_POS = re.compile(r"hangisi doğru|doğrudur|doğru olan|correct|true|hangisi söylenebilir|hangisi ifade", re.I)


def _n(s):
    return re.sub(r"[^\w]+", " ", str(s).lower()).strip()


def _celiski(qs, bad):
    """Havuz içi çelişkiler (yapay zekâsız): (1) aynı soru + aynı şıklar + aynı şekil/metin, farklı doğru cevap;
    (2) aynı ifade (aynı okuma metniyle) bir soruda doğru, başka soruda yanlış sayılmış ('hangisi doğrudur / yanlıştır' soruları)."""
    same, led = collections.defaultdict(set), collections.defaultdict(lambda: [0, 0, set()])
    tags = {}
    for q in qs:
        o, a = q.get("options"), str(q.get("answer") or "").upper()[:1]
        if not isinstance(o, dict) or a not in o:
            continue
        qt, ps, sh = str(q.get("question") or ""), str(q.get("passage") or ""), q.get("shape")
        k = hashlib.md5((_n(qt) + _n(ps) + "|".join(sorted(_n(v) for v in o.values())) + json.dumps(sh, sort_keys=True, ensure_ascii=False, default=str)).encode()).hexdigest()
        same[k].add(_n(o[a]))
        tags[k] = (q.get("fam", "?"), qt[:80])
        if sh:
            continue
        last = qt.split("\n")[-1]
        neg = bool(_NEG.search(last))
        pos = bool(_POS.search(last)) and not neg
        if not (neg or pos):
            continue
        for kk, v in o.items():
            e = led[_n(ps)[:400] + "§" + _n(v)]
            e[0 if ((kk == a) if pos else (kk != a)) else 1] += 1
            e[2].add(q.get("fam", "?"))
    for k, v in same.items():
        if len(v) > 1:
            bad["çelişki-aynı-soru"].append((f"{tags[k][0]}|", tags[k][1]))
    for s_, e in led.items():
        if e[0] and e[1] and len(s_.split("§")[-1]) > 12:
            bad["çelişki-ifade"].append((f"{sorted(e[2])[0]}|", s_.split("§")[-1][:90]))


def main():
    g = sys.argv[1] if len(sys.argv) > 1 else "5"
    which = sys.argv[2] if len(sys.argv) > 2 else "hepsi"
    out = sys.argv[3] if len(sys.argv) > 3 else ""
    os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(bp.ROOT, "pool") if hasattr(bp, "ROOT") else "pool"
    ai, cur, store = bp.load_pkg(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app.py"))
    lab = cur.GRADE_LABELS[g]
    res = {}
    for sj in (SUBJ if which == "hepsi" else [which]):
        _, qs = bp.read_pool(ai, lab, sj)
        b = scan(ai, qs, sj, lab)
        res[sj] = {"n": len(qs), **{k: len(v) for k, v in b.items()}}
        print(sj, res[sj], flush=True)
        for k, v in b.items():
            c = collections.Counter(t.split("|")[0] for t, _ in v)
            print("   ", k, c.most_common(12))
            for t, s in v[:3]:
                print("      ·", t, "→", s)
        res[sj]["_ornek"] = {k: v[:400] for k, v in b.items()}
    if out:
        json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
