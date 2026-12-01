#!/usr/bin/env python3
"""Yeni soru kalıbı (aile) denetleyicisi.

Kullanım (depo kökünden):
  python tools/kalip_denetle.py _tf_gn_halk_oyunu [_tf_gn_yemek ...] [--sinif 5] [--n 200] [--html cikti.html]
  python tools/kalip_denetle.py _tf_gn_            # önek verilirse o önekle başlayan tüm kalıplar

Her kalıp için denetler:
  1. kayıtta var mı, adı birden çok kez kayıtlı mı
  2. üretim başarısı (_norm_q kapılarından geçen oran), farklı soru sayısı
  3. yapı: 4 tekil şık, cevap şıkta, kalite kapısı, cevap sızıntısı, yinelenen
  4. yönlendirme: anahtar sözcükleri hangi ünitelere uyuyor, soru konu denetimini (_on_topic / topic_other_unit) geçiyor mu
  5. kazanım etiketi (ITEM): müfredattaki bir kazanım metniyle birebir eşleşiyor mu; etiketsiz kalıp, etiketli kardeşlerinin
     yanında ünite kapsam süzgecini (`_item_scope`) bozar mı
  6. havuz yineleme anahtarı: tablo başlığı `_CONTENT_TITLES`'a eklenmeli mi (içerik farklı ama kök aynı sorular elenir)
  7. cevap harfi dengesi, zorluk kaydı (_DIFF_OF)
  8. --html ile örnek sorular (tablolar ve şekiller çizilmiş) incelenebilir
Çıkış kodu: hata varsa 1 (uyarılar çıkış kodunu etkilemez)."""
import argparse, collections, hashlib, html, json, os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
os.environ["DENEMEMATIK_NO_POOL"] = "1"
import build_pool as bp  # noqa: E402
import build_local_pool as blp  # noqa: E402
import tutarlilik_taramasi as tt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def registries(ai, g):
    return {"Matematik": [(f, k) for f, k, gr in ai._MF_GENS if int(g) in gr], "Fen Bilimleri": ai._FF_GENS, "Sosyal Bilgiler": ai._SF_GENS,
            "Türkçe": ai._TF_GENS, "Din Kültürü ve Ahlak Bilgisi": ai._DF_GENS, "İngilizce": ai._EF_GENS}


def render(q):
    sh = q.get("shape")
    fig = ""
    if isinstance(sh, dict) and sh.get("type") == "table":
        fig = f"<b>{html.escape(str(sh.get('title', '')))}</b><table border=1 cellpadding=4><tr>" + "".join(f"<th>{html.escape(str(h))}</th>" for h in sh.get("headers", [])) + "</tr>" + \
              "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in sh.get("rows", [])) + "</table>"
    elif isinstance(sh, dict):
        fig = f"<i>şekil: {html.escape(str(sh.get('type')))}</i> <small>{html.escape(json.dumps(sh, ensure_ascii=False, default=str)[:300])}</small>"
    opts = "".join(f"<div>{'<b>' if k == q['answer'] else ''}{k}) {html.escape(str(v))}{' ✓</b>' if k == q['answer'] else ''}</div>" for k, v in q["options"].items())
    return f"<div style='border:1px solid #ccc;border-radius:8px;padding:8px;margin:8px 0'>{html.escape(q.get('passage') or '')}<p>{html.escape(q['question']).replace(chr(10), '<br>')}</p>{fig}{opts}<small>{html.escape(str(q.get('explanation', ''))[:240])}</small></div>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kaliplar", nargs="+", help="kalıp adı ya da öneki")
    ap.add_argument("--sinif", default="5")
    ap.add_argument("--n", type=int, default=200, help="kalıp başına üretim denemesi")
    ap.add_argument("--html", default="")
    a = ap.parse_args()
    ai, cur, _st = bp.load_pkg(os.path.join(ROOT, "app.py"))
    g = a.sinif
    label = cur.GRADE_LABELS.get(g, g + ". Sınıf")
    C = cur.C[g]
    regs = registries(ai, g)
    sel = []
    for sj, fams in regs.items():
        for f, kw in fams:
            if any(f.__name__ == n or (n.endswith("_") and f.__name__.startswith(n)) for n in a.kaliplar):
                sel.append((sj, f, kw))
    if not sel:
        print("Kalıp bulunamadı:", a.kaliplar)
        return 1
    names = collections.Counter(f.__name__ for fams in regs.values() for f, _ in fams)
    items_of = {sj: {u: list(its) for u, its in cur.units(g, sj)} for sj in regs}
    tsets = {sj: bp.unit_topic_sets(C[sj]) for sj in regs if sj in C}
    content_titles = getattr(blp, "_CONTENT_TITLES", set())
    err = warn = 0
    page = []
    for sj, f, kw in sel:
        nm = f.__name__
        E, W = [], []
        if names[nm] > 1:
            E.append(f"'{nm}' adı {names[nm]} kez kayıtlı (ikinci tanım birincisini ezer)")
        qs, fail = [], 0
        for _ in range(a.n):
            try:
                r = f(sj)
                q = ai._norm_q(r, sj) if r else None
            except Exception as e:  # noqa
                q = None
            if q:
                qs.append(q)
            else:
                fail += 1
        rate = 100 * len(qs) / max(1, a.n)
        if not qs:
            E.append("hiç soru üretmedi (ya da hepsi _norm_q kapılarında elendi)")
        elif rate < 40:
            W.append(f"üretim başarısı düşük: %{rate:.0f} ({fail}/{a.n} deneme elendi)")
        # yapı / kalite
        if qs:
            tagged = [{**q, "fam": nm, "unit": ""} for q in qs]
            bad = tt.scan(ai, tagged, sj, label)
            for k, v in bad.items():
                if k == "yinelenen" or k.startswith("bilgi:"):
                    continue
                E.append(f"{k}: {len(v)} soru (örnek: {v[0][1][:80]})")
            keyc = collections.Counter(tt.hashlib.md5((q["question"] + (q.get("passage") or "") + json.dumps(q["options"], sort_keys=True, ensure_ascii=False) + json.dumps(q.get("shape"), sort_keys=True, ensure_ascii=False, default=str)).encode()).hexdigest() for q in qs)
            distinct = len(keyc)
            if distinct < 5:
                W.append(f"yalnız {distinct} farklı soru üretiyor (içerik/ilgili değer havuzu dar)")
            # havuz yineleme anahtarı
            bk = {blp._bkey(ai, q) for q in qs}
            if len(bk) < max(3, distinct // 3):
                titles = {str((q.get("shape") or {}).get("title", "")) for q in qs if isinstance(q.get("shape"), dict)}
                W.append(f"havuzda yineleme anahtarı içeriği ayırt etmiyor ({distinct} farklı soru → {len(bk)} anahtar); tablo başlıkları {sorted(titles)[:3]} tools/build_local_pool.py `_CONTENT_TITLES` listesine eklenmeli" if not (titles & content_titles) else f"içerik çeşidi az: {distinct} soru yalnızca {len(bk)} farklı içeriğe iniyor (tablo/ifade havuzu dar; çeşit için kalıba yeni içerik ekle)")
            # cevap harfi
            if len(qs) >= 40:
                lc = collections.Counter(q["answer"] for q in qs)
                top, n_top = lc.most_common(1)[0]
                if n_top / len(qs) > 0.6:
                    W.append(f"cevap harfi dengesiz: {dict(lc)}")
        # yönlendirme
        routed, ok_units = [], []
        for unit, topics in C[sj]:
            utxt = unit + ": " + "; ".join(topics)
            if any(ai._kw_hit(utxt.lower(), k) for k in kw):
                routed.append((unit, topics))
        if not routed:
            E.append(f"anahtar sözcükler {kw} hiçbir üniteye uymuyor (soru hiçbir sınava girmez)")
        for unit, topics in routed:
            utxt = unit + ": " + "; ".join(topics)
            passed = 0
            for q in qs[:60]:
                try:
                    if ai._on_topic(q, utxt, sj, label) and not bp.topic_other_unit(q, unit, tsets.get(sj, {})):
                        passed += 1
                except Exception:
                    pass
            tot = min(60, len(qs))
            if tot and passed == 0:
                W.append(f"'{unit}' ünitesine yönleniyor ama sorular konu denetiminde hep eleniyor (konu etiketi/anahtar sözcük)")
            elif tot and passed < tot * 0.5:
                W.append(f"'{unit}': sorular konu denetiminde %{100 * (tot - passed) // tot} oranında eleniyor")
            if passed:
                ok_units.append(unit)
        if len(ok_units) > 1:
            W.append(f"{len(ok_units)} üniteye birden giriyor: {ok_units[:4]} (istenmiyorsa anahtar sözcüğü daralt)")
        # ITEM / ünite kapsam süzgeci: tüm kazanımlar seçiliyken ve her kazanım tek başına seçiliyken kalıp tutuluyor mu?
        item = getattr(f, "ITEM", None)
        for unit, topics in routed:
            its = items_of[sj].get(unit, [])
            if not its:
                continue
            utxt = unit + ": " + "; ".join(topics)
            by = {ff.__name__: ff for ff, kk in regs[sj] if any(ai._kw_hit(utxt.lower(), k) for k in kk)}
            if nm not in by:
                continue
            kept = ai._item_scope(by, sj, label, "; ".join(its))
            if item is not None and item not in its:
                W.append(f"'{unit}': ITEM '{item}' müfredattaki kazanım metniyle birebir eşleşmiyor (müfredat: {its[:2]}…); kazanımlar seçilince süzgeç kalıbı dışarıda bırakır")
            elif nm not in kept:
                W.append(f"'{unit}': tüm kazanımlar seçilince kalıp süzgeçten düşüyor")
            if len(kept) < 0.6 * len(by):
                W.append(f"'{unit}': kazanım süzgeci ünitedeki {len(by)} kalıptan yalnız {len(kept)}'ini tutuyor (ITEM etiketleri müfredatla eşleşmiyor; sınav az çeşide düşer)")
            if item is None:
                lone = sum(1 for it in its if nm in ai._item_scope(by, sj, label, it))
                if lone == 0:
                    W.append(f"'{unit}': hiçbir tek kazanım seçiminde tutulmuyor")
        # hard variant
        if getattr(f, "__name__", "").endswith("_5") is False and any(h[1] == nm for h in getattr(ai, "_HARD_ARGS", [])):
            if names.get(nm + "_5", 0) == 0:
                W.append("zor sürümü (_5) kayıtlı değil")
        state = "HATA" if E else ("UYARI" if W else "TEMİZ")
        print(f"[{state}] {sj} · {nm}  (üretim %{rate:.0f}, {len(qs)} soru, {len(routed)} üniteye yönleniyor)")
        for m in E:
            print("   ✗", m)
        for m in W:
            print("   !", m)
        err += len(E)
        warn += len(W)
        if a.html and qs:
            import random
            page.append(f"<h3>{nm} <small>({sj})</small></h3>" + "".join(render(q) for q in random.sample(qs, min(4, len(qs)))))
    if a.html:
        open(a.html, "w", encoding="utf-8").write("<meta charset=utf-8><body style='font:14px system-ui;max-width:900px;margin:16px'>" + "".join(page))
        print("örnekler:", a.html)
    print(f"\n{len(sel)} kalıp: {err} hata, {warn} uyarı")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
