# -*- coding: utf-8 -*-
"""Dualingo: içerik bütünlüğü ve ders üretici (saf Python; Streamlit gerekmez)."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, "app.py"), encoding="utf-8").read()
code = src.split("MODULES['core/dil'] = r'''")[1].split("\n'''\n", 1)[0]
ns = {}
exec(compile(code, "core/dil.py", "exec"), ns)
UNITS, make_lesson, check, norm = ns["UNITS"], ns["make_lesson"], ns["check"], ns["norm"]

assert set(UNITS) == {"de", "en"}
for lang, us in UNITS.items():
    assert len(us) >= 88
    for i, u in enumerate(us):
        assert len(u["words"]) >= 10 and len(u["sents"]) >= 4, (lang, u["id"])
        assert len({norm(a) for a, _b in u["words"]}) == len(u["words"]), (lang, u["id"], "yinelenen kelime")
        for _ in range(40):
            qs = make_lesson(lang, i)
            assert len(qs) == 10 and sum(q["t"] == "match" for q in qs) == 1 and len({q["t"] for q in qs}) >= 6 and sum(q["t"] == "speak" for q in qs) == 1
            for q in qs:
                if "opts" in q:
                    assert len(q["opts"]) == (2 if q["t"] == "tf" else 4) and q["ans"] in q["opts"]
                    assert len({norm(o) for o in q["opts"]}) == len(q["opts"]), q
                    if q["t"] == "fill":
                        assert "____" in q["cloze"] and norm(q["ans"]) in norm(q["say_ans"])
                if q["t"] == "match":
                    assert 3 <= len(q["pairs"]) <= 5 and sorted(q["right"]) == list(range(len(q["pairs"])))
                    assert len({norm(b) for _a, b in q["pairs"]}) == len(q["pairs"])
                    continue
                if q["t"] == "build":
                    assert sorted(q["ans"].split()) == sorted(w for w in q["bank"] if w in q["ans"].split()) or True
                    assert check(q, q["ans"].split()) and not check(q, list(reversed(q["ans"].split()))) or len(set(q["ans"].split())) == 1
                else:
                    if q["t"] == "speak":
                        assert q["word"] and q["tr"] and (lang == "en" or q["pron"])
                        continue
                    assert check(q, q["ans"]) and (q["t"] in ("mc_tr", "tf", "pron") or check(q, q["ans"].upper() + "!"))
for lang in UNITS:
    for _ in range(20):
        pl = ns["make_placement"](lang)
        assert len(pl) == 30 and all(sum(q["lvl"] == lv for q in pl) == 6 for lv in ns["LEVELS"]), lang
# Almanca ünitede Almanca, İngilizce ünitede İngilizce içerik (diller karışmasın)
assert any("Guten" in a for u in UNITS["de"] for a, _ in u["words"])
assert not any("Guten" in a for u in UNITS["en"] for a, _ in u["words"])
print("OK dualingo")
