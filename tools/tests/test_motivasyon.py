"""Günlük Motivasyon: kablolama, içerik kalitesi ve sayfa davranışı (sahte streamlit)."""
import os, re, sys, types, datetime
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APP = open(os.path.join(_ROOT, "app.py"), encoding="utf-8").read()
for needle in ["MODULES['ui/motivasyon']", "'ui/motivasyon'", "motivasyon as motiv_ui", '"motiv": motiv_ui.home', '("motiv", "amber"', 'key="nv_motiv"']:
    assert needle in APP, "app.py'de eksik: " + needle
src = re.search(r"MODULES\['ui/motivasyon'\] = r'''(.*?)\n'''\n", APP, re.S).group(1)
pkg = types.ModuleType("ui"); pkg.__path__ = []; sys.modules["ui"] = pkg
stt = types.ModuleType("ui.state"); stt.nav = lambda *a, **k: None; sys.modules["ui.state"] = stt; pkg.state = stt
fake = types.ModuleType("streamlit"); sys.modules["streamlit"] = fake
mod = types.ModuleType("ui.motivasyon"); mod.__package__ = "ui"
exec(compile(src, "motivasyon.py", "exec"), mod.__dict__)
assert len(mod.MESAJLAR) >= 30 and len(set(m for m, _ in mod.MESAJLAR)) == len(mod.MESAJLAR), "mesajlar yetersiz ya da tekrarlı"
assert len(set(mod.IPUCLARI)) == len(mod.IPUCLARI) and len(set(mod.GOREVLER)) == len(mod.GOREVLER)
for m, e in mod.MESAJLAR:
    assert 20 < len(m) < 140 and e, m

class _Ctx:
    def __enter__(self): return self
    def __exit__(self, *a): return False
class _St:
    def __init__(self, state):
        self.session_state = dict(state); self.calls = []
    def __getattr__(self, n):
        def f(*a, **k):
            self.calls.append((n, a, k))
            if n == "columns": return [_Ctx() for _ in range(a[0] if isinstance(a[0], int) else len(a[0]))]
            if n == "container": return _Ctx()
            if n == "checkbox": return self.session_state.get(k.get("key"), False)
        return f
def run(state):
    s = _St(state); mod.st = s; mod.home(); return s
def texts(s): return " ".join(str(c[1][0]) for c in s.calls if c[0] in ("markdown", "success") and c[1])
s = run({})
keys = [c[2].get("key") for c in s.calls if c[0] == "button"]
for k in ("back_motiv", "motiv_next", "motiv_today", "motiv_oyun"):
    assert k in keys, k
assert sum(1 for c in s.calls if c[0] == "checkbox") == 3, "3 minik görev olmalı"
assert "Bugünün ipucu" in texts(s)
# aynı gün aynı mesaj; 'Başka mesaj' değiştirir; hepsi gösterilebilir
t0 = texts(run({})); assert t0 == texts(run({}))
mod.st = _St({}); mod.sonraki(); assert mod.st.session_state["motiv_kayma"] == 1
seen = {texts(run({"motiv_kayma": i})) for i in range(len(mod.MESAJLAR))}
assert len(seen) >= len(mod.MESAJLAR) - 2, "başka mesaj yeterince farklı olmalı"
# tüm görevler işaretlenince tebrik çıkar
g = mod._gun()
done = {f"motiv_g{i}_{g}": True for i in range(3)}
assert "Harikasın" in texts(run(done))
print("motivasyon testleri geçti")
