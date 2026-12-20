# -*- coding: utf-8 -*-
"""Özel Deneme: seçilen ders/konulardan 20-40-60-80 soru dağıtımı ve üretimi."""
import os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp  # noqa: E402

ai, cur, st = bp.load_pkg(os.path.join(ROOT, "app.py"))
os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(ROOT, "pool")
src = open(os.path.join(ROOT, "app.py"), encoding="utf-8").read()
i = src.index("MODULES['ui/wizard'] = r'''") + len("MODULES['ui/wizard'] = r'''")
code = src[i:src.index("'''", i)]
ns = {"cur": cur}
exec(code[code.index("OZEL_N = "):code.index("def ozel():")], ns)
assert ns["OZEL_N"] == [20, 40, 60, 80]
us = dict(cur.units("5", "Matematik"))
un = [u for u in us if u.startswith("3. Tema")][0]
k7 = [t for t in us[un] if "MAT.5.3.7" in t]
w = {"subs": ["Matematik", "Fen Bilimleri", "Türkçe"], "usel": {"Matematik": [un]}, "kz": {f"Matematik|{un}": k7}}
sel = ns["_ozel_selection"]("5", w)
for n in (20, 40, 60, 80):
    for by in (False, True):
        plan, counts = ns["_ozel_plan"](sel, n, by)
        assert sum(p["n"] for p in plan) == n == sum(counts.values()) and max(p["n"] for p in plan) <= 10
plan, _ = ns["_ozel_plan"](sel, 40, False)
qs, err = ai.generate_mc(plan, cur.GRADE_LABELS["5"], cur.DIFFICULTIES[2], "x", keys=[], use_bank=False, deposit=False)
assert len(qs) == 40
mq = [q for q in qs if q["subject"] == "Matematik"]
assert mq and all(str(q.get("fam") or q.get("tpl")).startswith("_mf5_kes") for q in mq)
print("test_ozel_deneme OK")
