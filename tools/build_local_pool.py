# -*- coding: utf-8 -*-
"""Denemematik — yerel soru ailelerinden havuz doldurucu (API anahtarı gerekmez).

Kodla üretilen (cevabı hesaplanan) soru ailelerinden ünite başına çeşitli, tekrarsız, kural filtrelerinden
geçmiş soruları pool/<sınıf>/<ders>.json içine yazar. Yapay zekâ havuz kayıtlarına dokunmaz; yalnızca
önceki 'src':'local' kayıtlarını yeniler.
Kullanım:  python tools/build_local_pool.py --grades 5 --max-per-unit 3000
"""
import argparse, collections, json, os, random, re, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
import build_pool as bp

ROOT = bp.ROOT


_UNIT_KZ = {"Temel Geometrik Çizimler": ["MAT.5.3.1", "MAT.5.3.2"], "Açı Ölçme": ["MAT.5.3.3", "MAT.5.3.4"], "Açı İlişkileri": ["MAT.5.3.4"],
            "Çokgenler ve Çember": ["MAT.5.3.5", "MAT.5.3.6", "MAT.5.3.7"], "Basamak Değerlerini": ["MAT.5.1.1"], "Doğal Sayılarla Dört İşlem": ["MAT.5.1.2"],
            "Dikdörtgenin Çevre": ["MAT.5.4.1", "MAT.5.4.2", "MAT.5.4.3", "MAT.5.4.4"], "Kesirler": ["MAT.5.1.3", "MAT.5.1.4"], "Ondalık Gösterim": ["MAT.5.1.3"],
            "Veri Toplama": ["MAT.5.5.1", "MAT.5.5.2"], "İşlemlerle Cebirsel": ["MAT.5.2.1", "MAT.5.2.2", "MAT.5.2.3", "MAT.5.2.4"], "Veriden Olasılığa": ["MAT.5.6.1", "MAT.5.6.2"], "İki Çemberin Kesişmesiyle": ["MAT.5.3.7"]}
_UNIT_KZ_EXTRA = {"Veri Toplama": ["MAT.5.2.3"]}  # örüntü kalıpları (yalnız kendi kalıp kodu 5.2.3 ise bu kazanıma bağlanır)


def _kz_of(ai, unit, fam):
    """Soru, doğrulandığı ünitenin kazanımlarına bağlanır; kalıbın kendi kazanım kodu varsa onunla kesişimi (daha dar) alınır."""
    uk, ex = [], []
    for k, v in _UNIT_KZ.items():
        if unit.startswith(k):
            uk, ex = list(v), list(_UNIT_KZ_EXTRA.get(k, []))
    fk = list((getattr(ai, "_MF_ITEMCODE", {}) or {}).get(fam) or [])
    both = [c for c in fk if c in uk or c in ex]
    return both or fk or uk


def _bkey(ai, q):
    """Yineleme anahtarı. Açılış cümlesi ve harf/rakam değişimleri soruyu 'farklı' yapmaz; içerik (şekildeki sözcükler,
    sorulan öge, doğru cevabın sözcüğü) farklıysa farklı soru sayılır. Yalnızca 'Konu:' açılışlı şekilli sorulara uygulanır."""
    import json as _j
    qt = str(q.get("question") or "")
    sh = q.get("shape")
    if not sh:
        ps = str(q.get("passage") or "")
        if len(ps) >= 20:  # öncüllü/metinli soru: kök aynı olsa da önculler (içerik) farklıysa farklı soru
            import hashlib as _h0
            ans0 = str((q.get("options") or {}).get(str(q.get("answer", "")).upper()[:1], ""))
            return "p:" + _h0.md5((re.sub(r"\d+", "0", qt.lower()) + "|" + ps + "|" + ans0).encode()).hexdigest()[:16]
        # şekilsiz, metinsiz soru: kök aynı olsa da öncüller (I. II. III.) ya da doğru ifadenin kendisi farklıysa farklı soru
        import hashlib as _h1
        opts0 = q.get("options") or {}
        ans1 = str(opts0.get(str(q.get("answer", "")).upper()[:1], ""))
        if q.get("topic") == "Vocabulary" and ans1:  # "odd one out": kök sabit, içerik (doğru sözcük) farklı
            return "v:" + ai._stem(q) + "|" + ans1.lower()
        if re.search(r"(^|\n)\s*I\.\s", qt):
            return "o:" + _h1.md5(re.sub(r"\d+", "0", qt.lower()).encode()).hexdigest()[:16]
        if len(ans1) >= 28 and ans1.rstrip().endswith((".", "!")):  # cevap tam cümle (doğru ifadeyi seç): içerik cevaptadır
            return "s:" + _h1.md5((ai._stem(q) + "|" + ans1.lower()).encode()).hexdigest()[:16]
        return ai._stem(q)
    core = qt
    if core.startswith("Konu:"):
        core = "\n".join(core.split("\n")[1:]) or core
    for e in getattr(ai, "_VY_EN", []):  # İngilizce açılış cümlesi
        if core.startswith(e + " "):
            core = core[len(e) + 1:]
            break
    ls = core.split("\n")
    if len(ls) > 1 and any(ls[0].endswith(x) for x in getattr(ai, "_VY_SUF", [])):  # Türkçe açılış satırı
        core = "\n".join(ls[1:])
    core = re.sub(r"\b[A-ZÇĞİÖŞÜ]\b", "X", core)
    core = re.sub(r"\d+", "0", core.lower())
    ans = str((q.get("options") or {}).get(str(q.get("answer", "")).upper()[:1], ""))
    if isinstance(sh, dict) and sh.get("type") == "bar_chart":  # grafikte soruyla ilgisiz çubuklar soruyu farklı yapmaz
        import hashlib as _h
        ops = "|".join(sorted(str(v) for v in (q.get("options") or {}).values()))
        return "k:" + _h.md5((core + "|" + ans + "|" + ops).encode()).hexdigest()[:16]
    js = _j.dumps(sh, ensure_ascii=False, sort_keys=True)
    if len(ans) == 1:  # cevap bir harf: şekilde o harfle gösterilen sözcüğü anahtara kat
        for m in re.finditer(r'"h": "(.)", "w": "([^"]+)"', js):
            if m.group(1) == ans:
                ans = "w:" + m.group(2)
    js = re.sub(r'"(h|harf|k)": "[A-ZÇĞİÖŞÜ]"', '"h": "X"', js)
    words = ",".join(sorted(re.findall(r'"(?:w|k)": "([^"]+)"', js)))
    rows = js if sh.get("type") != "dil" else ""
    import hashlib
    return "k:" + hashlib.md5((core + "|" + ans + "|" + words + "|" + rows).encode()).hexdigest()[:16]


_CONTENT_TITLES = {"Grup, rol ve görev", "Kurum ve görevi", "Davranışlar", "Vatandaşlık durumları", "Olay ve tarihi", "Dinleme davranışları", "Oyun sırasındaki davranışlar", "Namaz ve kılınma zamanı", "Caminin bölümü ve işlevi", "Kur'an'la ilgili kavramlar", "Peygamber, olay ve öğüt", "Kur'an'a karşı davranışlar", "Nimetlere karşı davranışlar", "Abdest alırken davranışlar", "Namaza hazırlık ve namazdaki davranışlar", "Peygamberlerden örnek alınan davranışlar", "Dua ederken davranışlar", "Anadolu'daki tarihî yerler", "Atık azaltma davranışları", "Atık, maddesi ve geri dönüşümü", "Bütçe ve tasarruf davranışları", "Büyüklük, birimi ve ölçü aracı", "Cami ve özelliği", "Deprem anındaki davranışlar", "Devre elemanı, türü ve görevi", "Elektrik güvenliği davranışları", "Elektrik kullanım davranışları", "Eski ve yeni teknolojiler", "Hücre yapısı ve görevi", "Isı yalıtımı örnekleri", "Işık kaynağı ve açıklaması", "Kavram ve açıklaması", "Komşu devlet, konumu ve başkenti", "Olay ve hâl değişimi", "Organel ve görevi", "Ortak miras ögesi, türü ve açıklaması", "Ortak mirası koruma davranışları", "Sistem, organları ve görevi", "Sürtünme ile ilgili uygulamalar", "Teknoloji kullanım davranışları", "Teknolojik ürün, kullanım alanı ve katkısı", "Vatandaşlık davranışları", "Yapı düzeyi ve tanımı", "Yapı, bulunduğu hücre ve görevi", "Yardımlaşma ve dayanışma davranışları", "İhtiyaç ve istekler", "İl, ekonomik faaliyet ve açıklaması", "Dizin bükülmesi sırasında kasların durumu", "Kolun bükülmesi sırasında kasların durumu", "Halk oyunu, özelliği ve yöresi", "El sanatı, malzemesi ve ürünü", "Yemek, ana malzemesi ve yöresi", "Deyim, kullanıldığı durum ve anlamı", "Atasözü, anlamı ve verdiği ders", "Misafire karşı davranışlar", "Bayram gelenekleri", "Empati kurma davranışları", "Konuşma biçimleri", "Komşuluk davranışları", "Aile içi iletişim davranışları", "Millî bayram, andığı olay ve tarihi", "Anma ve bayram törenlerindeki davranışlar", "Kızgınlıkla başa çıkma davranışları", "Yayın uzaması", "WHERE ARE THEY?"}


def _mask(q):
    t = re.sub(r"\d+([.,]\d+)?", "0", str(q.get("question") or ""))
    sh = q.get("shape") or {}
    if q.get("topic") == "Vocabulary" and not sh:  # "odd one out": kök sabit, içerik (doğru sözcük) farklı
        t += "|" + str((q.get("options") or {}).get(str(q.get("answer", "")).upper()[:1], "")).lower()
    ps = str(q.get("passage") or "")
    if len(ps) >= 20 and not sh:
        t += "|" + re.sub(r"\s+", " ", ps.lower())[:400]
    ttl = str(sh.get("title") or "")
    cont = ""
    if ttl in _CONTENT_TITLES or ttl.endswith(("deney düzenekleri", "deneyi")) or (sh.get("type") == "doc" and "NOT true" in str(q.get("question") or "")):  # içeriği (sözcükler) asıl farkı oluşturan eşleştirme/davranış tabloları: satır içeriği de anahtara girer
        import hashlib as _h1
        cont = "|" + _h1.md5(json.dumps(sh.get("rows") if sh.get("type") != "doc" else sh.get("blocks"), ensure_ascii=False).encode()).hexdigest()[:12]
    return re.sub(r"\s+", " ", t.lower()).strip() + "|" + str(sh.get("type") or "") + "|" + re.sub(r"\d+", "0", ttl) + cont


_STRICT = "İki Çemberin Kesişmesiyle"  # MAT.5.3.7 ünitesi: yalnız kendi kazanımının kalıpları, daha yüksek aile/biçim sınırı


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grades", default="5")
    ap.add_argument("--subjects", default="")
    ap.add_argument("--max-per-unit", type=int, default=3000)
    ap.add_argument("--tries", type=int, default=250, help="aile başına üretim denemesi")
    ap.add_argument("--per-form", type=int, default=3, help="aynı kalıptan (sayılar maskeli) en çok kaç soru")
    ap.add_argument("--bad-dir", default="", help="userdata dalındaki data/ klasörü: hatalı bildirilen soru/kalıplar havuza girmez ve eski kayıtlardan silinir")
    ap.add_argument("--per-family", type=int, default=60, help="bir ünitede aile başına en çok soru")
    ap.add_argument("--only-unit", default="", help="yalnız adında bu metin geçen üniteleri yeniden üret; diğer ünitelerin yerel kayıtlarına dokunma")
    ap.add_argument("--skip-fam", default="", help="virgülle ayrılmış aile adları: bu ünite üretiminde kullanılmaz")
    args = ap.parse_args()
    random.seed()
    os.environ["DENEMEMATIK_NO_POOL"] = "1"
    os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(ROOT, "pool")
    os.environ["DENEMEMATIK_SRC_DIR"] = os.path.join(ROOT, "sources")
    ai, cur, _st = bp.load_pkg(os.path.join(ROOT, "app.py"))
    D = cur.DIFFICULTIES
    import shutil
    bd = args.bad_dir
    dirs = [bd] if bd else []
    if bd and os.path.isdir(os.path.join(bd, "profiles")):
        dirs += [os.path.join(bd, "profiles", p) for p in os.listdir(os.path.join(bd, "profiles"))]
    import oto_dogrulama as _od  # gece otomatik doğrulama (bağımsız yapay zekâ): kesin hatalı soru–cevap çiftleri ve karantinadaki kalıplar
    _oto = _od.load_state()
    for fn in ("bad.json", "bad_keys.json", "bad_forms.json", "quarantine.json", "bad_facts.json"):  # tüm profillerin hatalı bildirimleri birleştirilir
        acc = [x for x in _oto.get("bad", []) if isinstance(x, str)] if fn == "bad_keys.json" else []
        for d_ in dirs:
            try:
                with open(os.path.join(d_, fn), encoding="utf-8") as f:
                    acc += [x for x in json.load(f) if isinstance(x, str)]
            except Exception:
                pass
        if acc:
            with open(os.path.join(_st.DATA, fn), "w", encoding="utf-8") as f:
                json.dump(sorted(set(acc)), f, ensure_ascii=False)
    # konu dışı bildirimleri ((kalıp, ünite) çifti) ve hatalı kalıp bildirimleri: tüm profillerde toplam >= 2 ise o kalıp/ünite havuza girmez
    off_n, tpl_n = collections.Counter(), collections.Counter()
    for d_ in dirs:
        try:
            with open(os.path.join(d_, "offtopic_cnt.json"), encoding="utf-8") as f:
                for k_, v_ in json.load(f).items():
                    off_n[k_] += int(v_)
        except Exception:
            pass
        try:
            with open(os.path.join(d_, "bad_tpls.json"), encoding="utf-8") as f:
                for k_, v_ in json.load(f).items():
                    tpl_n[k_] += int((v_ or {}).get("n", 1)) if isinstance(v_, dict) else 1
        except Exception:
            pass
    skip_pair = {tuple(k_.split("|", 1)) for k_, n_ in off_n.items() if n_ >= 2 and "|" in k_}
    skip_fam = {k_ for k_, n_ in tpl_n.items() if n_ >= 2}
    skip_fam |= _od.active_quarantine(_oto)
    if skip_pair or skip_fam:
        print(f"   bildirimlerden havuza alınmayacak: {len(skip_pair)} (kalıp, ünite) çifti, {len(skip_fam)} kalıp")
    want = [s.strip() for s in args.subjects.split(",") if s.strip()]
    tot = 0
    for g in [x.strip() for x in args.grades.split(",") if x.strip()]:
        label = cur.GRADE_LABELS.get(g, g + ". Sınıf")
        C = cur.C[g]
        reg = {"Matematik": [(f, k) for f, k, gr in ai._MF_GENS if int(g) in gr], "Fen Bilimleri": ai._FF_GENS, "Sosyal Bilgiler": ai._SF_GENS,
               "Türkçe": ai._TF_GENS, "Din Kültürü ve Ahlak Bilgisi": ai._DF_GENS, "İngilizce": ai._EF_GENS}
        _g6 = getattr(ai, "_G6_ONLY", set())
        _g7 = getattr(ai, "_G7_ONLY", set())
        _g5 = getattr(ai, "_G5_ONLY", set())
        _g8 = getattr(ai, "_G8_ONLY", set())
        # yalnız 5., 6. ya da 7. sınıfa ait aileler başka sınıfın havuzuna girmez
        reg = {k: (v if k == "Matematik" else [(f, kw) for f, kw in v if not (f.__name__ in _g6 and str(g) != "6") and not (f.__name__ in _g7 and str(g) != "7") and not (f.__name__ in _g5 and str(g) != "5") and not (f.__name__ in _g8 and str(g) != "8")]) for k, v in reg.items()}
        if str(g) == "7":  # 7. sınıf Fen: başka sınıfların kalıpları (düzey uyumsuzluğu) kullanılmaz, yalnız 7. sınıfa özgü aileler
            reg["Fen Bilimleri"] = [(f, kw) for f, kw in reg["Fen Bilimleri"] if f.__name__ in _g7]
            reg["Sosyal Bilgiler"] = [(f, kw) for f, kw in reg["Sosyal Bilgiler"] if f.__name__ in _g7]
            for _sj in ("Türkçe", "İngilizce", "Din Kültürü ve Ahlak Bilgisi"):
                if _sj in reg:
                    reg[_sj] = [(f, kw) for f, kw in reg[_sj] if f.__name__ in _g7]
        if str(g) == "8":
            for _sj in list(reg):
                if _sj != "Matematik":
                    reg[_sj] = [(f, kw) for f, kw in reg[_sj] if f.__name__ in _g8]
        for sj, fams in reg.items():
            if want and sj not in want:
                continue
            path, have = bp.read_pool(ai, label, sj)
            _ou = args.only_unit
            keep = [q for q in have if q.get("src") != "local" or (_ou and _ou not in str(q.get("unit") or ""))]
            _n0 = len(keep)
            keep = [q for q in keep if not ai._is_bad(ai._stem(q)) and not ai._is_bad_form(q) and not ai._is_bad_exact(q.get("question"), (q.get("options") or {}).get(str(q.get("answer", "")).upper()[:1]))]
            if len(keep) != _n0:
                print(f"   hatalı bildirimlerden silinen (yapay zekâ kayıtları): {_n0 - len(keep)}")
            stems = {_bkey(ai, q) for q in keep}
            new = []
            _tsets = bp.unit_topic_sets(C[sj])
            for unit, topics in C[sj]:
                if args.only_unit and args.only_unit not in unit:
                    continue
                utxt = unit + ": " + "; ".join(topics)
                per = []
                for f, kw in fams:
                    if f.__name__ in args.skip_fam.split(","):
                        continue
                    if (args.only_unit or _STRICT in unit) and sj == "Matematik":  # yalnız ünitenin kazanımına ait aileler
                        _uk = set(_kz_of(ai, unit, ""))
                        if not (_uk & set((getattr(ai, "_MF_ITEMCODE", {}) or {}).get(f.__name__) or [])):
                            continue
                    if not any(ai._kw_hit(utxt.lower(), k) for k in kw):
                        continue
                    if f.__name__ in skip_fam or (f.__name__, unit) in skip_pair:
                        continue
                    item = getattr(f, "ITEM", None)
                    got, forms = [], collections.Counter()
                    for _ in range(max(args.tries, 1500) if _STRICT in unit else args.tries):
                        if len(got) >= (max(args.per_family, 220) if _STRICT in unit else args.per_family):
                            break
                        try:
                            r = f(sj)
                            q = ai._norm_q(r, sj) if r else None
                        except Exception:
                            q = None
                        if not q or not ai._on_topic(q, utxt, sj, label):
                            continue
                        if bp.topic_other_unit(q, unit, _tsets):
                            continue
                        if sj == "Matematik" and "MAT.5.1.1" in _kz_of(ai, unit, f.__name__) and not bp.mat511_ok(f.__name__, q):
                            continue  # altı basamaklı sayılar: yalnız 6 basamaklı, günlük hayat problemi yok
                        s, m = _bkey(ai, q), _mask(q)
                        if not s or s in stems or forms[m] >= (max(args.per_form, 20) if _STRICT in unit else args.per_form):
                            continue
                        stems.add(s)
                        forms[m] += 1
                        got.append(q)
                    per.append((f.__name__, got))
                pick, i = [], 0
                _mx = max(args.max_per_unit, 6000) if _STRICT in unit else args.max_per_unit
                while len(pick) < _mx and any(i < len(x[1]) for x in per):
                    for fn, gl in per:
                        if i < len(gl) and len(pick) < _mx:
                            pick.append((fn, gl[i]))
                    i += 1
                for fn, q in pick:
                    d = ai._DIFF_OF.get(fn, 2)
                    d = d if isinstance(d, int) else 2
                    clean = {k: v for k, v in q.items() if k not in bp.KEEP_DROP}
                    try:
                        json.dumps(clean, ensure_ascii=False)
                    except Exception:
                        continue
                    kz = _kz_of(ai, unit, fn) if sj == "Matematik" else []
                    new.append({**clean, **({"kz": kz} if kz else {}), "unit": unit, "topics": ", ".join(topics)[:160], "d": d, "ts": int(time.time()), "src": "local", "fam": fn})
                print(f"{label} | {sj} | {unit[:42]} | {len(pick)} soru ({len(per)} aile)")
            bp.write_pool(path, keep + new)
            tot += len(new)
    print("TOPLAM yerel havuz sorusu:", tot)


if __name__ == "__main__":
    main()
