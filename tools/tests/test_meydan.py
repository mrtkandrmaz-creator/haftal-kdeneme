"""Meydan okuma: haftalık hedefler, puan, sezon, aile sıralaması, rozet/kutlama."""
import os as _os, sys, tempfile, time, datetime as dt
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
_os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp
ai, cur, store = bp.load_pkg(_os.path.join(_ROOT, "app.py"))
from core import coach
from core import challenge as ch

errs = []
def chk(c, m):
    if not c:
        errs.append(m)

def ts(d, h=12):
    return dt.datetime.combine(d, dt.time(h)).replace(tzinfo=dt.timezone(dt.timedelta(hours=3))).timestamp()
def ex(i, d, pct=80, total=10, per=None):
    return {"id": f"h{i}", "ts": ts(d), "mode": "leaf", "pct": pct, "total": total, "correct": int(total * pct / 100), "title": f"T{i}",
            "per": per or {"Fen": {"pct": pct, "correct": 1, "total": 1}}, "topics": {}}

today = dt.date(2026, 11, 18)  # Çarşamba
mon = ch.monday(today)
chk(mon == dt.date(2026, 11, 16) and mon.weekday() == 0, "pazartesi")
# içerik: her meydan okuma 3 hedef, bilinen ölçüt, yönlendirme
for c in ch.CHALLENGES:
    chk(len(c["goals"]) == 3 and all(m in ch.LABEL and m in ch.GO and t > 0 for m, t in c["goals"]), f"meydan okuma {c['id']}")
chk(len({c["id"] for c in ch.CHALLENGES}) == len(ch.CHALLENGES), "tekil id")
# ardışık haftalar farklı meydan okuma
ws = [mon + dt.timedelta(days=7 * i) for i in range(16)]
chk(all(ch.pick(ws[i])["id"] != ch.pick(ws[i + 1])["id"] for i in range(15)), "ardışık haftalar farklı")
chk(len({ch.pick(w)["id"] for w in ws[:8]}) == 8, "8 haftada hepsi döner")

# boş veri
sm = ch.summary([], {}, today)
chk(sm["week_pts"] == 0 and sm["season"]["points"] == 0 and sm["season"]["tier"] == -1 and not sm["done_weeks"], "boş özet")
chk(sm["days_left"] == 4 and sm["season"]["days_left"] == 12, f"kalan gün {sm['days_left']} {sm['season']['days_left']}")
chk(ch.board.__name__ == "board", "board var")

# puan: 10 soru %80 => 8*10 + 10*2 + 15 gün = 115
H = [ex(1, today)]
D = ch.day_stats(H, {})
chk(ch.day_points(D[today.isoformat()]) == 115, f"gün puanı {ch.day_points(D[today.isoformat()])}")
# diğer araçlar etkin gün sayılır
s = {"reviews": {today.isoformat(): 4}, "zm_daily": {(today - dt.timedelta(days=1)).isoformat(): {"q": 20, "sec": 300}},
     "hz_log": [{"d": today.isoformat(), "wpm": 150}], "sim_days": {today.isoformat(): 2}}
D = ch.day_stats([], s)
chk(D[today.isoformat()]["rev"] == 4 and D[today.isoformat()]["hz"] == 1 and D[today.isoformat()]["sim"] == 2, "diğer araçlar")
chk(ch.day_points(D[today.isoformat()]) == 4 * 5 + 20 + 2 * 10 + 15, "diğer araç puanı")

# haftalık meydan okuma tamamlama (bu hafta için hedefleri doğrudan kur)
p = ch.progress(ch.day_stats([], {}), mon)
chk(p["n_done"] == 0 and not p["done"] and all(g["pct"] == 0 for g in p["goals"]), "boş hafta")
goals = ch.pick(mon)["goals"]
big = []
dd = {}
for k, (m, t) in enumerate(goals):
    pass
# tüm ölçütleri aşan bir hafta: 6 gün x 30 soru, farklı dersler, tekrar/zihin/okuma/telafi
Hh = [ex(100 + i, mon + dt.timedelta(days=i), pct=90, total=30, per={"Fen": {}, "Matematik": {}, "Türkçe": {}}) for i in range(6)]
Hh += [ex(200 + i, mon + dt.timedelta(days=i), pct=90, total=30, per={"Sosyal Bilgiler": {}}) for i in range(3)]
Ss = {"reviews": {(mon + dt.timedelta(days=i)).isoformat(): 10 for i in range(6)},
      "zm_daily": {(mon + dt.timedelta(days=i)).isoformat(): {"q": 30, "sec": 200} for i in range(6)},
      "hz_log": [{"d": (mon + dt.timedelta(days=i)).isoformat(), "wpm": 150} for i in range(4)],
      "sim_days": {(mon + dt.timedelta(days=i)).isoformat(): 2 for i in range(6)}}
D = ch.day_stats(Hh, Ss)
pg = ch.progress(D, mon)
chk(pg["done"] and pg["n_done"] == 3, f"hafta tamam {[(g['metric'], g['value'], g['target']) for g in pg['goals']]}")
chk(all(g["value"] >= g["target"] for g in pg["goals"]), "değerler hedefi aştı")
P = ch.point_map(D, today)
raw = sum(ch.day_points(v) for v in D.values())
chk(sum(P.values()) == raw + ch.BONUS, "bonus tam bir kez eklenir")
chk(max(P, key=lambda k: (P[k] - ch.day_points(D.get(k, {"q": 0, "correct": 0, "rev": 0, "zm": 0, "hz": 0, "sim": 0, "active": False}))) ) == today.isoformat(), "bonus bugüne (gelecek gün yok)")
chk(ch.done_weeks(D, today) == [mon], "tamamlanan hafta listesi")
sm = ch.summary(Hh, Ss, today)
chk(sm["week"]["done"] and sm["week_pts"] == raw + ch.BONUS and sm["streak"] >= 3, f"özet {sm['week_pts']} {raw}")

# sezon basamakları
chk(ch.tier_of(499) == -1 and ch.tier_of(500) == 0 and ch.tier_of(1500) == 1 and ch.tier_of(3000) == 2 and ch.tier_of(99999) == 3, "basamak eşikleri")
si = sm["season"]
chk(si["name"] == "Kasım 2026 Sezonu" and si["points"] == raw + ch.BONUS and si["tier"] == ch.tier_of(si["points"]), "sezon adı/puan")
chk(0 <= si["pct"] <= 1 and (si["next"] is None or si["next"][2] > si["points"]), "sezon ilerleme")
# geçmiş sezonlar: Ekim verisi
old = [ex(300 + i, dt.date(2026, 10, 5 + i), pct=100, total=30) for i in range(15)]
sm2 = ch.summary(old + Hh, Ss, today)
names = [x["name"] for x in sm2["seasons"]]
chk(names[:2] == ["Kasım 2026", "Ekim 2026"], f"sezon listesi {names}")
chk(sm2["seasons"][1]["tier"] >= 1 and not sm2["seasons"][1]["current"] and sm2["seasons"][0]["current"], "geçmiş sezon basamağı")
chk(ch.summary([], {}, dt.date(2026, 12, 31))["season"]["days_left"] == 0, "yıl sonu kalan gün")

# rozetler
B = {b[1]: b[3] for b in ch.badges(Hh, Ss, today)}
chk(B["İlk Meydan Okuma"] and not B["Meydan Okuma Ustası"] and not B["Sezon Elması"], f"rozetler {B}")
chk(len(ch.badges([], {}, today)) == 6 and not any(b[3] for b in ch.badges([], {}, today)), "boş rozet")
for nm in ("Meydan Okuma Ustası", "Meydan Okuma Efsanesi", "Sezon Altını", "Sezon Elması"):
    chk(coach.is_major(nm), f"{nm} sertifikalı")
chk(not coach.is_major("İlk Meydan Okuma") and not coach.is_major("Sezon Gümüşü"), "küçük rozetler sertifikasız")

# ödül anahtarları
A = ch.award_items(Hh + old, Ss, today)
chk("w:" + mon.isoformat() in A, "hafta ödülü")
chk(any(k.startswith("s:2026-10:") for k in A) and all(k.startswith(("w:", "s:")) for k in A), "sezon ödülleri")
chk(all(v[3] == (int(k.rsplit(":", 1)[1]) >= 2) for k, v in A.items() if k.startswith("s:")), "Altın ve Elmas sertifikalı")

# kutlama: özelliğin ilk gelişinde eski kayıtlar toplu kutlanmaz, sonradan kazanılan kutlanır
store.save_settings(zm_daily={}, hz_log=[], hz_days=[], hz_plan={}, reviews={}, sim_days={}, zm_best={}, bd_seen=["b:İlk Adım"])
store.save_settings(ch_init=False)
s0 = store.settings()
today_real = store._today()
Hold = [ex(1, today_real - dt.timedelta(days=14))]
s0["reviews"] = {}
bad = [("🏁", "İlk Meydan Okuma", "x", True)]  # sahte rozet listesi
r = coach.new_awards([("🌱", "İlk Adım", "x", True)], Hold, s0, save=True)
chk(r == [] and store.settings().get("ch_init"), f"ilk geliş sessiz: {r}")
r2 = coach.new_awards([("🌱", "İlk Adım", "x", True), ("🧭", "Çok Yönlü", "y", True)], Hold, store.settings(), save=True)
chk([x[1] for x in r2] == ["Çok Yönlü"], f"sonradan kazanılan kutlanır: {r2}")
r3 = coach.new_awards([("🌱", "İlk Adım", "x", True), ("🧭", "Çok Yönlü", "y", True)], Hold, store.settings(), save=True)
chk(r3 == [], "ikinci kez kutlanmaz")

# aile sıralaması: iki profil
store.set_thread_profile("")
pa, _ = store.create_profile("Ayşe")
pb, _ = store.create_profile("Can")
pc, _ = store.create_profile("Deniz")
def put(pid, H, S):
    store.set_thread_profile(pid)
    store._save("history.json", H)
    store._save("settings.json", S)
    store.set_thread_profile("")
put(pa, [ex(1, today, pct=90, total=20)], {"reviews": {}})
put(pb, [ex(2, today, pct=50, total=10)], {"reviews": {}})
put(pc, [], {"reviews": {}})
rows = ch.board(me=pb, today=today)
chk([r["name"] for r in rows] == ["Ayşe", "Can", "Deniz"], f"sıra {[r['name'] for r in rows]}")
chk(rows[0]["rank"] == 1 and rows[1]["rank"] == 2 and rows[2]["rank"] is None, "sıra numaraları, puansız sırasız")
chk(rows[1]["me"] and not rows[0]["me"], "me işareti")
chk(rows[0]["week_pts"] == 18 * 10 + 40 + 15, f"Ayşe puanı {rows[0]['week_pts']}")
put(pb, [ex(2, today, pct=90, total=20)], {"reviews": {}})
rows = ch.board(me=pa, today=today)
chk(rows[0]["rank"] == 1 and rows[1]["rank"] == 1, "eşit puan eşit sıra")
chk(getattr(store._TL, "pid", "") in ("", None), "iş parçacığı profili geri alındı")
# misafirler listelenmez
g = store.new_guest()
chk(all(not r["pid"].startswith("guest_") for r in ch.board(today=today)), "misafir yok")

if errs:
    print("\n".join(errs))
    sys.exit(1)
print("meydan okuma testleri geçti")
