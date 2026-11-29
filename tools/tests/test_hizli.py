"""Hızlı okuma: metin/soru tutarlılığı, puanlama, gelişim özeti ve program mantığı."""
import os as _os, sys, tempfile, datetime as dt
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
_os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp
ai, cur, store = bp.load_pkg(_os.path.join(_ROOT, "app.py"))
from core import hizli as hz

errs = []
def chk(c, m):
    if not c:
        errs.append(m)

# --- içerik: her düzeyde ≥3 metin, 4 soru, 4 farklı seçenek, doğru seçenek ilk sırada ve metinle çelişmiyor
for lv in (1, 2, 3):
    chk(len([t for t in hz.TEXTS if t["level"] == lv]) >= 20, f"düzey {lv}: en az 20 metin")
ids = [t["id"] for t in hz.TEXTS]
chk(len(ids) == len(set(ids)), "metin kimlikleri benzersiz")
lo = {1: 95, 2: 110, 3: 120}
for t in hz.TEXTS:
    n = hz.count_words(t["text"])
    chk(n >= lo[t["level"]], f"{t['id']}: {n} kelime, düzeye göre kısa")
    chk(len(t["qs"]) == 4, f"{t['id']}: 4 soru olmalı")
    for i, (q, o) in enumerate(t["qs"]):
        chk(len(o) == 4 and len(set(o)) == 4, f"{t['id']} s{i+1}: 4 farklı seçenek")
        chk(q.strip().endswith(("?", ".")), f"{t['id']} s{i+1}: soru işareti/nokta")
        # kural: şıklar arasında doğru cevap mutlaka var; karıştırma doğru indeksi korur
        for salt in range(8):
            sh, ci = hz.shuffled(t["id"], i, o, salt)
            chk(sorted(sh) == sorted(o) and sh[ci] == o[0], f"{t['id']} s{i+1}: karıştırma doğruyu kaybetmemeli")
    # doğru cevap dağılımı: ilk sırada sabit kalmasın
    pos = {hz.shuffled(t["id"], i, o, 0)[1] for i, (q, o) in enumerate(t["qs"])}
    chk(len(pos) >= 2, f"{t['id']}: doğru şık hep aynı sırada")
# yazım: çift boşluk/boş metin yok
for t in hz.TEXTS:
    chk("  " not in t["text"] and t["text"] == t["text"].strip(), f"{t['id']}: boşluk hatası")

# --- puanlama
s = hz.score(200, 80, 3, 4)
chk(s == {"wpm": 150, "comp": 75, "eff": 112} or (s["wpm"] == 150 and s["comp"] == 75 and s["eff"] in (112, 113)), f"puan {s}")
chk(hz.score(200, 0, 4, 4)["wpm"] == 12000, "süre 1 sn'ye sabitlenir")
chk(hz.valid(150) and not hz.valid(5) and not hz.valid(5000), "geçerlilik sınırları")
chk(hz.verdict(150, 100)[0] == "🟢" and hz.verdict(150, 70)[0] == "🟡" and hz.verdict(300, 40)[0] == "🔴", "karar")

# --- seçim: en az yakın zamanda okunan, düzeyi korur
log = []
seen = []
for _ in range(42):
    t = hz.pick_text(1, log)
    chk(t["level"] == 1, "düzey korunmalı")
    seen.append(t["id"])
    log = hz.add(log, {"tid": t["id"], "wpm": 100, "comp": 75, "eff": 75})
chk(len(set(seen[:20])) == 20 and seen[:20] == seen[20:40], f"20 metin sırayla dönmeli: {seen}")
chk(all(a != b for a, b in zip(seen, seen[1:])), "art arda aynı metin gelmemeli")

# --- gelişim özeti
chk(hz.summary([]) is None and "Henüz" in hz.story(None), "boş özet")
L = [{"wpm": 100, "comp": 50, "eff": 50}, {"wpm": 120, "comp": 75, "eff": 90}, {"wpm": 140, "comp": 75, "eff": 105}, {"wpm": 150, "comp": 100, "eff": 150}]
sm = hz.summary(L)
chk(sm["d_wpm"] == 50 and sm["d_comp"] == 50 and sm["d_eff"] == 100 and sm["pct_eff"] == 200, f"özet {sm}")
chk(sm["best"]["eff"] == 150 and sm["trend"] == "up", "en iyi / trend")
chk("Neydik" in hz.story(sm) and "Ne olduk" in hz.story(sm), "neydik/ne olduk cümlesi")
chk(hz.summary(L[:1])["trend"] == "new" and "Başlangıç" in hz.story(hz.summary(L[:1])), "tek ölçüm")
down = hz.summary(L + [{"wpm": 90, "comp": 50, "eff": 45}, {"wpm": 90, "comp": 50, "eff": 45}, {"wpm": 90, "comp": 50, "eff": 45}])
chk(down["trend"] == "down", "düşüş trendi")
chk(len(hz.add([{}] * 300, {"wpm": 1})) == 300, "kayıt sınırı")

# --- hedef / konum
chk(hz.target(None, "5") >= 120 and hz.target(sm, "5") % 5 == 0, "hedef 5'in katı")
chk(hz.position(100, "5")[0].startswith("Hedef aralığın altında") and hz.position(160, "5")[0].endswith("üstünde"), "konum")
chk(hz.level_for_grade("5") == 1 and hz.level_for_grade("7") == 2 and hz.level_for_grade("LGS") == 3, "sınıf→düzey")

# --- program
p = hz.plan(120)
chk(len(p) == 14 and [d["day"] for d in p if d["test"]] == [1, 7, 14], "14 gün, ölçüm günleri 1-7-14")
chk(p[0]["pacer"] == 120 and p[-1]["pacer"] <= 120 * 1.3 + 3, "pacer en fazla %30 artar")
chk(all(a["pacer"] <= b["pacer"] for a, b in zip(p, p[1:])), "pacer azalmaz")
chk(len({d["focus"] for d in p}) >= 7, "teknik çeşitliliği")
chk(hz.current_day("") == 0 and hz.current_day("2026-01-01", dt.date(2026, 1, 1)) == 1
    and hz.current_day("2026-01-01", dt.date(2026, 1, 5)) == 5 and hz.current_day("2026-01-01", dt.date(2026, 3, 1)) == 14, "gün numarası")
t = dt.date(2026, 5, 10)
chk(hz.streak(["2026-05-10", "2026-05-09", "2026-05-08", "2026-05-05"], t) == 3, "seri 3")
chk(hz.streak(["2026-05-09", "2026-05-08"], t) == 2, "bugün yoksa dünden say")
chk(hz.streak([], t) == 0, "boş seri")
chk(len(hz.TECHNIQUES) == 8 and all(x["how"] and x["drill"] and x["why"] for x in hz.TECHNIQUES), "teknik kartları dolu")
if errs:
    print("\n".join(errs)); sys.exit(1)
print("hızlı okuma tamam")
