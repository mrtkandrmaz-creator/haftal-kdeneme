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

# --- Fen 5 Kuvvet dersi
kh = re.search(r'_KUVVET_STEPS = r"""(.*?)"""', body, re.S).group(1)
assert kh.count("STEPS.push") >= 11 and "QZ=[" in kh and "Dinamometre" in kh and "Sürtünme" in kh
assert 'id": "fen5_kuvvet"' in body and "/*STEPS*/" in body
us = [(u, t) for u, t in cur.units("5", "Fen Bilimleri") if any("Kuvvetin etkileri" in x for x in t)]
assert us and len(us[0][1]) >= 4, "Fen kuvvet kazanımları"
print("OK anlatim kuvvet")
assert "_ANL_SES" in body and "speechSynthesis" in body and "tr-TR" in body and "_ANL_SES +" in body
print("OK anlatim ses")
ch = re.search(r'_CANLI_STEPS = r"""(.*?)"""', body, re.S).group(1)
assert ch.count("STEPS.push") >= 8 and "QZ=[" in ch and 'id": "fen5_canli"' in body and 'tr:not([data-d])' in body
us = [(u, t) for u, t in cur.units("5", "Fen Bilimleri") if any("Canlıları benzerlik ve farklılıklarına göre" in x for x in t)]
assert us and us[0][0] == "Canlılar Dünyası"
print("OK anlatim canli")
