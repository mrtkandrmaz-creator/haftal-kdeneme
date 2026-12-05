"""5. sınıf Matematik geometri kalıpları: metinde verilen değerler şekilde de bulunmalı (ortak _GX katmanı)."""
import os, sys, tempfile, random, importlib.util
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(_ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp
ai, cur, store = bp.load_pkg(os.path.join(_ROOT, "app.py"))
sys.argv = ["check_figures.py", os.path.join(_ROOT, "app.py"), os.path.join(tempfile.mkdtemp(), "x.html"), "1"]
_sp = importlib.util.spec_from_file_location("check_figures", os.path.join(_ROOT, "tools", "check_figures.py"))
cf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(cf)

reg = {f.__name__: f for f, k, g in ai._MF_GENS if 5 in g}
assert len(ai._GX) >= 35
missing = [n for n in ai._GX if n not in reg]
assert not missing, "kayıtlı olmayan aile: %s" % missing
random.seed(7)
bad = []
for n in ai._GX:
    f = reg[n]
    tot = sh = 0
    for _ in range(60):
        q = f("Matematik")
        if not q:
            continue
        tot += 1
        s = q.get("shape")
        if not s:
            continue
        sh += 1
        # şeklin çizilebildiği ve metindeki sayıların şekilde bulunduğu
        png, ft = cf.fig_texts(s)
        miss = cf.check(q, ft, s)
        if miss:
            bad.append((n, miss, q["question"][:90]))
    assert tot >= 30, (n, tot)
    assert sh >= 0.95 * tot, (n, sh, tot)
assert not bad, bad[:5]
# çember sorusu: yarıçap veriliyorsa şekil 'Çap' yazmamalı
for _ in range(60):
    q = ai._mf_cember_cap("Matematik")
    if q and "yarıçapı" in q["question"]:
        assert not q["shape"].get("show_diameter"), "yarıçap sorusunda şekil çap gösteriyor"
print("geo gorsel testleri geçti:", len(ai._GX), "aile")
