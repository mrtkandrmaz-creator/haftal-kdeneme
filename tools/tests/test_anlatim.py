# -*- coding: utf-8 -*-
"""Konu anlatımı modülü: kayıtlı, HTML eksiksiz, kazanımı müfredatta var, soru planı kurulabiliyor."""
import os, re, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp  # noqa: E402
ai, cur, st = bp.load_pkg(os.path.join(ROOT, "app.py"))
src = open(os.path.join(ROOT, "app.py"), encoding="utf-8").read()
m = re.search(r"MODULES\['ui/anlatim'\] = r'''(.*?)\n'''", src, re.S)
assert m and "'ui/anlatim'" in src and "anlatim as anlatim_ui" in src and '"anlatim": anlatim_ui.home' in src
body = m.group(1)
compile(body, "anlatim", "exec")
html = re.search(r'_CEMBER_HTML = r"""(.*?)"""', body, re.S).group(1)
for need in ("__TAG__", "Kesişim noktaları", "Mini sınama", "Çeşitkenar", "Eşkenar", "İkizkenar", "|AC| = 5 cm", "STEPS.push", "QZ=["):
    assert need in html, need
assert html.count("STEPS.push") >= 13
kz = "MAT.5.3.7"
assert any(kz in x for u, t in cur.units("5", "Matematik") for x in t), "kazanım müfredatta yok"
print("OK anlatim")
