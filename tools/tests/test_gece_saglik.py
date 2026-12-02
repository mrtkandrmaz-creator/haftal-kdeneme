"""Gece sağlık değerlendirmesi: anahtarsızlık, ulaşılamayan doğrulayıcı, eski kayıt ve adım hataları ciddi sorun sayılır."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import gece_saglik as g
B = "2026-12-02"
ok = {"t": B, "n": 240, "ok": 219, "bad": 21, "unv": 0, "anahtar": True}
assert g.degerlendir([ok], {"OTO": "success"}, B) == ([], [])
assert g.degerlendir([], {}, B)[0], "geçmiş yoksa ciddi"
assert g.degerlendir([dict(ok, t="2026-11-30")], {}, B)[0], "eski kayıt ciddi"
assert g.degerlendir([dict(ok, anahtar=False, n=0)], {}, B)[0], "anahtar yok ciddi"
assert g.degerlendir([dict(ok, unv=200)], {}, B)[0], "ulaşılamayan çok ciddi"
assert not g.degerlendir([dict(ok, unv=20)], {}, B)[0], "az ulaşılamayan ciddi değil"
c, u = g.degerlendir([ok], {"OTO": "failure", "BANKA": "failure"}, B)
assert len(c) == 1 and len(u) == 1
print("tamam")
