# -*- coding: utf-8 -*-
"""MAT.5.3.7: iki çemberin kesişimi — havuz ≥1000 şekilli soru, yalnız bu kazanım seçilince hepsi şekilli ve konuya uygun."""
import collections, glob, gzip, json, os, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp  # noqa: E402

f = glob.glob(os.path.join(ROOT, "pool/5/matematik/iki_cemberin_kesismesiyle*.json.gz"))[0]
qs = json.load(gzip.open(f, "rt", encoding="utf-8"))["qs"]
assert len(qs) >= 1000, len(qs)
assert all(q.get("shape") for q in qs)
assert all(q.get("kz") == ["MAT.5.3.7"] for q in qs)
assert len({q["question"] for q in qs}) >= 1000
for q in qs:
    o = q["options"]
    assert q["answer"] in o and len(set(o.values())) == len(o)
    s = q["shape"]
    if s.get("sub_type") == "cember_kesisim":
        assert abs(s["r1"] - s["r2"]) < s["d"] < s["r1"] + s["r2"], s
ai, cur, st = bp.load_pkg(os.path.join(ROOT, "app.py"))
os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(ROOT, "pool")
M = getattr(cur, "MEB_MAT", None) or getattr(st, "MEB_MAT", None)
th, ks = [x for x in M["5"] if x[0].startswith("3. Tema")][0]
assert "kenar ve açılarına göre yorumlanması" in ks[-1]
out = ai.pool_questions("Matematik", cur.GRADE_LABELS["5"], th + ": " + ks[-1], n=30)
assert len(out) == 30 and all(q.get("shape") for q in out)
assert all(str(q.get("fam", "")).startswith("_mf5_kes") for q in out)
print("test_kesisim OK", len(qs))
# sınav akışı: yalnız MAT.5.3.7 seçilince havuz + canlı kalıplar yalnız bu konudan soru verir (başka kazanım sızmaz)
qs2, _e = ai.generate_mc([{"subject": "Matematik", "n": 30, "topics": th + ": " + ks[-1]}], cur.GRADE_LABELS["5"], cur.DIFFICULTIES[2], "x", keys=[], use_bank=False, deposit=False)
assert len(qs2) == 30, len(qs2)
assert all(str(q.get("fam") or q.get("tpl") or "").startswith("_mf5_kes") for q in qs2), [q.get("fam") or q.get("tpl") for q in qs2]
print("sınav akışı OK")
