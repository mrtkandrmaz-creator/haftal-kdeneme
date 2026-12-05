"""7. sınıf Matematik kalıpları (Maarif temaları 1-7): her kalıp yeterince soru üretir, şekilli ve kalite kapısından geçer,
metindeki değerler şekilde de bulunur, kazanım kodu 7. sınıfa aittir."""
import os, sys, tempfile, random, re, importlib.util
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(_ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp
ai, cur, store = bp.load_pkg(os.path.join(_ROOT, "app.py"))
sys.argv = ["check_figures.py", os.path.join(_ROOT, "app.py"), os.path.join(tempfile.mkdtemp(), "x.html"), "1"]
_sp = importlib.util.spec_from_file_location("check_figures", os.path.join(_ROOT, "tools", "check_figures.py"))
cf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(cf)

random.seed(11)
reg = {getattr(getattr(f, "__wrapped__", f), "__name__", f.__name__): f for f, k, g in ai._MF_GENS if 7 in g and "_mf7_" in getattr(getattr(f, "__wrapped__", f), "__name__", f.__name__)}
assert len(reg) >= 33, "7. sınıf kalıp sayısı az: %d" % len(reg)
bad = []
for n, f in reg.items():
    code = (ai._MF_ITEMCODE.get(n) or [""])[0]
    if not code.startswith("MAT.7."):
        bad.append((n, "kod", code))
    ok = 0
    for _ in range(60):
        r = f("Matematik")
        q = ai._norm_q(r, "Matematik") if r else None
        if not q:
            continue
        ok += 1
        if not q.get("shape"):
            bad.append((n, "şekilsiz")); break
        t = dict(q); t["question"] = re.sub(r"\((?:π|1 dm³)[^)]*\)", "", q["question"])
        sh2 = cf.vis.normalize_shape(q["shape"]) or q["shape"]
        ft = cf.fig_texts(sh2)[1] if sh2.get("type") != "table" else ""
        if cf.check(t, ft, sh2):
            bad.append((n, "değer-şekilde-yok", q["question"][:60])); break
    if ok < 10:
        bad.append((n, "az-soru", ok))
assert not bad, "7. sınıf sorunları: %s" % bad[:8]
print("7. sınıf kalıp:", len(reg))
