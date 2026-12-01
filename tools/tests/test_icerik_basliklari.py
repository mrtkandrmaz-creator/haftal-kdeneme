"""Her _mk_swap/_mk_behav tablosunun başlığı build_local_pool._CONTENT_TITLES içinde olmalı.
Yoksa havuz kurucusu aynı kökten (satır içeriği farklı) soruları 'aynı' sayıp aile başına ~3 soruya düşürür
(gece havuz yenilemesi sessizce soru kaybeder)."""
import os as _os, re, sys
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
import build_local_pool as blp
src = open(_os.path.join(_ROOT, "app.py"), encoding="utf-8").read()
calls = re.findall(r'^_mk_(?:swap|behav)\("([^"]+)",\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)"', src, re.M)
assert len(calls) >= 50, len(calls)
miss = [(n, ti) for n, _sj, _top, ti in calls if ti not in blp._CONTENT_TITLES]
assert not miss, f"_CONTENT_TITLES'ta eksik başlık ({len(miss)}): {miss[:5]} -> tools/build_local_pool.py"
print("OK", len(calls), "tablo kalıbı başlığı kayıtlı")
