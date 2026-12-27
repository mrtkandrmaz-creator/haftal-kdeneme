# -*- coding: utf-8 -*-
"""5. sınıf Fen: kütle/ağırlık şekilli aileler — tek doğru, metindeki değer görselde, şekil çizilebilir; spread_order soru kaybetmez."""
import glob, gzip, importlib, json, os, random, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp  # noqa: E402
ai, cur, st = bp.load_pkg(os.path.join(ROOT, "app.py"))
vm = importlib.import_module(ai.__name__.rsplit(".", 1)[0] + ".visuals")
ok = 0
for f in (ai._ff5_agr_kure, ai._ff5_agr_dag):
    for i in range(400):
        q = f("Fen Bilimleri")
        if not q:
            continue
        _r = ai._norm_q(q, "Fen Bilimleri")
        assert _r and _r.get("shape"), q  # şekil düşmemeli
        assert len(set(q["options"].values())) == 4
        if i < 5:
            assert vm.render_shape(q["shape"], dpi=60) is not None
        sh = q["shape"]
        if sh["sub_type"] == "agirlik_dag":  # metindeki değer görselde de yazılı
            kn = [n for n, v in sh["vals"].items()][0]
            assert kn in q["question"] or kn in q["passage"]
            assert sh["vals"][kn].split()[0] in (q["question"] + q["passage"])
        ok += 1
assert ok > 700, ok
fam = glob.glob(os.path.join(ROOT, "pool/5/fen_bilimleri/kuvvetin_olculmesi*.json.gz"))[0]
qs = json.load(gzip.open(fam, "rt", encoding="utf-8"))["qs"]
assert sum(1 for q in qs if str(q.get("fam")).startswith("_ff5_agr")) >= 30
random.seed(1)
L = [{"subject": "A", "question": f"s{i % 2}", "tpl": f"f{i % 2}", "id": i} for i in range(10)]
o = ai.spread_order(L)
assert sorted(q["id"] for q in o) == list(range(10)) and all(a["tpl"] != b["tpl"] for a, b in zip(o, o[1:]))
print("OK agirlik")
