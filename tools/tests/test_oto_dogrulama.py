"""Otomatik doğrulama mantığı (sahte doğrulayıcıyla): iki geçiş, ulaşılamama, kalıp karantinası, süre dolumu, şekilli kalıpta otomatik eleme yok."""
import datetime, os as _os, random, sys
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
import oto_dogrulama as od


def mk(i, fam="f1", shape=None, ans="A"):
    return {"question": f"Soru {i}?", "options": {"A": f"a{i}", "B": f"b{i}", "C": f"c{i}", "D": f"d{i}"}, "answer": ans, "fam": fam, "shape": shape, "subject": "Fen Bilimleri"}


def fake(rule):
    """rule(q, offset) -> 'ok' | 'bad' | None(ulaşılamadı). Gerçek verify_questions gibi: reddedilen listede yok, doğrulanan vfd=True."""
    def v(chunk, off):
        out, miss = [], False
        for q in chunk:
            r = rule(q, off)
            if r is None:
                return None
            if r == "ok":
                q["vfd"] = True
                out.append(q)
            elif r == "unv":
                out.append(q)
        return out
    return v


od.PACE = 0; od.RETRY_WAIT = 0

# 0) ulaşılamayan grup yeniden denenir: ilk 2 çağrı ulaşılamaz, 3.sü çalışır -> ok
calls = {'n': 0}
def flaky(chunk, off):
    calls['n'] += 1
    if calls['n'] <= 2:
        return None
    for q in chunk:
        q['vfd'] = True
    return chunk
q0 = [mk(9)]
assert od.run_pass(flaky, q0, 1, 0)[od.sig(q0[0])] == 'ok' and calls['n'] == 3
# üst üste ulaşılamayan gruplar sonrası kalan denenmez
calls['n'] = 0
def dead(chunk, off):
    calls['n'] += 1
    return None
qq = [mk(i) for i in range(20, 32)]
r = od.run_pass(dead, qq, 1, 0)
assert set(r.values()) == {'unv'} and calls['n'] == od.STOP_AFTER * (od.RETRIES + 1), calls

# 1) iki geçiş: her iki geçişte reddedilen -> bad; yalnız ilkinde reddedilen -> ok; hiç ulaşılamayan -> unv
qs = [mk(1), mk(2), mk(3), mk(4)]
rule = lambda q, off: "bad" if q["question"] == "Soru 1?" else (("bad" if off < 11 else "ok") if q["question"] == "Soru 2?" else "ok")
res = od.check(fake(rule), qs, batch=2)
assert res[od.sig(qs[0])] == "bad" and res[od.sig(qs[1])] == "ok" and res[od.sig(qs[2])] == "ok", res
res2 = od.check(fake(lambda q, off: None), qs, batch=2)
assert set(res2.values()) == {"unv"}, res2

# 2) kalıp istatistiği ve karantina (metin kalıbı karantinaya girer, şekilli kalıp girmez)
s = od.load_state("/nonexistent.json")
tx = [mk(i, "metin_kalibi") for i in range(6)]
fg = [mk(100 + i, "sekil_kalibi", shape={"type": "geo"}) for i in range(6)]
res = {od.sig(q): ("bad" if i < 5 else "ok") for i, q in enumerate(tx)}
res.update({od.sig(q): "bad" for q in fg})
od.update(s, tx + fg, res, today=datetime.date(2026, 12, 1))
assert "metin_kalibi" in s["karantina"] and "sekil_kalibi" not in s["karantina"], s["karantina"]
assert od.exact_key(tx[0]) in s["bad"], "kesin hatalı soru–cevap çifti kaydedilmeli"
assert od.exact_key(tx[0]) == "soru 0?|a0"
assert od.active_quarantine(s, datetime.date(2026, 12, 5)) == {"metin_kalibi"}
assert od.active_quarantine(s, datetime.date(2026, 12, 20)) == set(), "karantina süre dolunca kalkmalı"

# 3) az örnekte karantina yok
s2 = od.load_state("/nonexistent.json")
few = [mk(i, "az") for i in range(3)]
od.update(s2, few, {od.sig(q): "bad" for q in few})
assert not s2["karantina"]

# 4) örnekleme: en az denetlenen kalıp önce, daha önce sorulanlar tekrar seçilmez
by = {"x": [mk(i, "x") for i in range(5)], "y": [mk(50 + i, "y") for i in range(5)]}
st = od.load_state("/nonexistent.json")
st["fam"]["x"] = {"ok": 9, "bad": 0, "unv": 0}
st["ok"] = [od.sig(by["y"][0])]
sm = od.pick(by, st, per_family=2, max_q=2, rng=random.Random(1))
assert len(sm) == 2 and all(q["fam"] == "y" for q in sm) and od.sig(by["y"][0]) not in {od.sig(q) for q in sm}
print("OK oto_dogrulama mantığı")
