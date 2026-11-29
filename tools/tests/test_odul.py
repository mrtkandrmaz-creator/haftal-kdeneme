"""Rozet/sertifika: yeni rozetler, kilometre taşı sertifikası, kutlama (yalnızca bir kez) mantığı."""
import os as _os, sys, tempfile, time
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
_os.environ["DENEMEMATIK_DATA"] = tempfile.mkdtemp()
import build_pool as bp
ai, cur, store = bp.load_pkg(_os.path.join(_ROOT, "app.py"))
from core import coach

errs = []
def chk(c, m):
    if not c:
        errs.append(m)
now = time.time()
def ex(i, pct=70, total=10, mode="exam", per=None):
    return {"id": f"h{i}", "ts": now - (30 - i) * 60, "mode": mode, "pct": pct, "total": total, "correct": int(total * pct / 100), "title": f"Sınav {i}",
            "per": per or {"Fen": {"pct": pct, "correct": 1, "total": 1}}, "topics": {}}

# --- yeni rozet listesi
store.save_settings(zm_daily={}, hz_log=[], hz_days=[], hz_plan={}, reviews={}, sim_days={}, zm_best={}, bd_seen=None)
B = coach.new_badges([], store.settings())
titles = [b[1] for b in B]
chk(len(B) == 18 and len(set(titles)) == 18 and not any(b[3] for b in B), f"boşta rozet yok ({len(B)})")
H = [ex(i, pct=50 + i * 4, total=60, per={s: {"pct": 90, "correct": 1, "total": 1} for s in ("Fen", "Matematik", "Türkçe", "Sosyal Bilgiler", "Din Kültürü")}) for i in range(1, 20)]
B = {b[1]: b[3] for b in coach.new_badges(H, store.settings())}
chk(B["Yüz Soru"] and B["Beş Yüz Soru"] and B["Bin Soru Avcısı"], "soru sayısı rozetleri (1140 soru)")
chk(B["Kusursuz Üçlü"] and B["Çok Yönlü"] and B["Yükselen Yıldız"], "başarı rozetleri")
chk(not B["100 Gün Seri"] and not B["14 Gün Seri"], "seri rozeti yok")
store.save_settings(hz_log=[{"d": "2026-11-01", "wpm": 210, "comp": 85, "eff": 178}], zm_daily={"2026-11-01": {"q": 1200, "sec": 60}}, reviews={"2026-11-01": 12})
B = {b[1]: b[3] for b in coach.new_badges([], store.settings())}
chk(B["Dakikada 200"] and B["Etkin 150"] and B["Bin İşlem"] and B["Tekrar Çırağı"], "okuma/zihin/tekrar rozetleri")
store.save_settings(hz_log=[{"d": "2026-11-01", "wpm": 210, "comp": 70, "eff": 147}])
chk(not {b[1]: b[3] for b in coach.new_badges([], store.settings())}["Dakikada 200"], "anlama %80 altında 'Dakikada 200' yok")

# --- kilometre taşı
chk(coach.is_major("Tam Puan") and coach.is_major("Matematik Ustası") and coach.is_major("30 Gün Seri") and not coach.is_major("İlk Adım") and not coach.is_major("AGİS Ustası"), "kilometre taşı seçimi")

# --- kutlama mantığı
store.save_settings(bd_seen=None, zm_daily={}, hz_log=[], reviews={})
bd0 = [("🌱", "İlk Adım", "x", False), ("📚", "Düzenli Öğrenci", "y", False)]
chk(coach.new_awards(bd0, [], store.settings()) == [], "ilk çalıştırma sessiz")
chk(store.settings().get("bd_seen") == [], "ilk çalıştırma kayıt açar")
bd1 = [("🌱", "İlk Adım", "x", True), ("📚", "Düzenli Öğrenci", "y", False)]
n1 = coach.new_awards(bd1, [], store.settings())
chk(len(n1) == 1 and n1[0][1] == "İlk Adım" and n1[0][3] is False, f"yeni rozet bir kez: {n1}")
chk(coach.new_awards(bd1, [], store.settings()) == [], "aynı rozet ikinci kez kutlanmaz")
bd2 = [("💯", "Tam Puan", "z", True)] + bd1
n2 = coach.new_awards(bd2, [], store.settings())
chk(len(n2) == 1 and n2[0][1] == "Tam Puan" and n2[0][3] is True, "kilometre taşı = sertifika")
Hc = [ex(1, pct=92, total=10, mode="leaf")]
n3 = coach.new_awards(bd2, Hc, store.settings())
chk(len(n3) == 1 and n3[0][1] == "Başarı sertifikası" and n3[0][3], f"yaprak test sertifikası kutlanır: {n3}")
chk(coach.new_awards(bd2, Hc, store.settings()) == [], "sertifika tekrar kutlanmaz")
chk(coach.new_awards(bd2, [ex(2, pct=80, mode="leaf")], store.settings()) == [] and coach.new_awards(bd2, [ex(3, pct=95, total=5, mode="topic")], store.settings()) == [], "eşik altı sertifika yok")
# eski öğrenci: ilk kez açılışta mevcut kazanımlar toplu kutlanmaz
store.save_settings(bd_seen=None)
chk(coach.new_awards(bd2, Hc, store.settings()) == [] and len(store.settings()["bd_seen"]) == 3, "eski kazanımlar sessizce işaretlenir")
# PDF
from core import pdf_export
chk(bytes(pdf_export.award_pdf("Ali", "30 Gün Seri", "Art arda 30 gün çalış")[:4]) == b"%PDF", "kilometre taşı PDF")
if errs:
    print("\n".join(errs)); sys.exit(1)
print("rozet / sertifika / kutlama tamam")
