"""Günlük görev planı, ortak seri, araçlar arası rozetler, haftalık özet ve yanlış sonrası benzer soru üretimi."""
import os as _os, sys, tempfile, time, datetime as dt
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
def reset():
    store.save_settings(zm_daily={}, hz_log=[], hz_days=[], hz_plan={}, reviews={}, sim_days={}, zm_best={}, zm_goal=5)
    store.replace_wrong([])
today = store._today()
iso = today.isoformat()
day = lambda n: (today - dt.timedelta(days=n)).isoformat()
ids = lambda T: [t["id"] for t in T]
byid = lambda T: {t["id"]: t for t in T}

# --- ortak seri: sınav dışı araçlar da seriyi sürdürür
reset()
chk(coach.streak() == 0, "boş seri 0")
srv = dt.date.today()   # streak() sunucu gününü kullanır
store.save_settings(hz_days=[(srv - dt.timedelta(days=i)).isoformat() for i in range(3)])
chk(coach.streak() == 3, f"Hızlı Okuma günleri seriye sayılmalı ({coach.streak()})")
store.save_settings(hz_days=[], zm_daily={(srv - dt.timedelta(days=1)).isoformat(): {"q": 10, "sec": 120}, (srv - dt.timedelta(days=2)).isoformat(): {"q": 5, "sec": 60}})
chk(coach.streak() == 2, "Zihinden Matematik günleri (bugün çalışılmadı → dünden) seriye sayılmalı")
chk(coach.streak({}, set()) == 0, "counts verilirse yalnızca onlar sayılır")
chk(coach.longest_streak(["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-10", "2026-01-11"]) == 3 and coach.longest_streak([]) == 0 and coach.longest_streak(["x"]) == 0, "en uzun seri")

# --- günlük plan
reset()
T = byid(coach.daily_plan([], store.settings(), today))
chk({"first", "zihin", "hizli"} <= set(T) and "review" not in T and "sim" not in T, f"boş durum görevleri: {sorted(T)}")
chk(not any(t["done"] for t in T.values()), "boşta hiçbir görev bitmiş olmamalı")
chk(T["hizli"]["title"].startswith("Hızlı Okuma ölçümü"), "okuma ölçümü önerilmeli")
now = time.time()
def ex(mode="exam", total=10, topics=None):
    return {"ts": now, "mode": mode, "total": total, "pct": 50, "topics": topics or {}}
H = [ex(topics={"Fen": {"Güneş": [1, 5], "Ay": [4, 5], "Genel": [1, 1]}, "Matematik": {"Kesir": [2, 5]}})]
T = byid(coach.daily_plan(H, store.settings(), today))
chk("weak0" in T and "weak1" in T and T["weak0"]["title"] == "Fen: Güneş" and "first" not in T, f"zayıf kazanım görevleri: {sorted(T)}")
chk(not T["weak0"]["done"], "bugün yaprak test yok → bitmedi")
H2 = H + [ex("leaf", 10)]
T = byid(coach.daily_plan(H2, store.settings(), today))
chk(T["weak0"]["done"] and not T["weak1"]["done"], "bir yaprak test → ilk görev tamam, ikincisi değil")
H3 = H2 + [ex("topic", 8)]
T = byid(coach.daily_plan(H3, store.settings(), today))
chk(T["weak0"]["done"] and T["weak1"]["done"], "iki test → iki görev tamam")
H4 = H + [ex("leaf", 3)]
chk(not byid(coach.daily_plan(H4, store.settings(), today))["weak0"]["done"], "5 sorudan az test sayılmaz")
# zihinden matematik, okuma, tekrar, hata telafisi
store.save_settings(zm_daily={iso: {"sec": 301, "q": 12, "ok": 10}})
chk(byid(coach.daily_plan(H, store.settings(), today))["zihin"]["done"], "hedef dakika dolunca Zihinden Matematik tamam")
store.save_settings(zm_daily={iso: {"sec": 100, "q": 3, "ok": 3}})
chk(not byid(coach.daily_plan(H, store.settings(), today))["zihin"]["done"], "hedefin altında tamam değil")
store.save_settings(hz_log=[{"d": iso, "tid": "arilar", "wpm": 120, "comp": 75, "eff": 90}])
T = byid(coach.daily_plan(H, store.settings(), today))
chk(T["hizli"]["done"], "bugün ölçüm yapıldı → okuma görevi tamam")
store.save_settings(hz_log=[{"d": day(2), "tid": "arilar", "wpm": 120, "comp": 75, "eff": 90}])
T = byid(coach.daily_plan(H, store.settings(), today))
chk(T["hizli"]["title"] == "Hızlı Okuma antrenmanı" and not T["hizli"]["done"], "son 7 günde ölçüm var → antrenman")
store.save_settings(hz_days=[iso])
chk(byid(coach.daily_plan(H, store.settings(), today))["hizli"]["done"], "bugün antrenman işaretli → tamam")
store.save_settings(hz_log=[], hz_days=[], hz_plan={"start": iso, "base": 120, "done": []})
T = byid(coach.daily_plan(H, store.settings(), today))
chk("1. gün" in T["hizli"]["title"] and "ölçüm günü" in T["hizli"]["desc"] and not T["hizli"]["done"], "14 günlük program bugünkü gün")
store.save_settings(hz_plan={"start": iso, "base": 120, "done": [1]})
chk(byid(coach.daily_plan(H, store.settings(), today))["hizli"]["done"], "program günü işaretli → tamam")
mk = lambda k, due: {"key": k, "kind": "mc", "subject": "Fen", "topic": "x", "grade": "5", "grade_label": "5. Sınıf", "q": {"question": "?", "options": {"A": "1", "B": "2"}, "answer": "A"}, "due": due, "box": 0}
store.replace_wrong([mk("a", 1), mk("b", 1)])
T = byid(coach.daily_plan(H, store.settings(), today))
chk(T["review"]["title"].startswith("Günlük Tekrar (2") and not T["review"]["done"] and "sim" in T and not T["sim"]["done"], "tekrar + hata telafisi görevleri")
store.replace_wrong([mk("a", int(time.time()) + 86400)])
store.save_settings(reviews={iso: 4}, sim_days={iso: 3})
T = byid(coach.daily_plan(H, store.settings(), today))
chk(T["review"]["done"] and T["sim"]["done"], "tekrarlar bitti ve benzer soru çözüldü → tamam")
done, total, left = coach.plan_progress(coach.daily_plan(H, store.settings(), today))
chk(0 < done < total and left > 0 and total == len(coach.daily_plan(H, store.settings(), today)), "ilerleme sayıları")

# --- araçlar arası rozetler
reset()
B = {b[1]: b[3] for b in coach.extra_badges([], store.settings())}
chk(len(B) == 10 and not any(B.values()), "boşta rozet yok")
store.save_settings(hz_log=[{"d": day(8), "wpm": 100, "comp": 50, "eff": 50}, {"d": day(1), "wpm": 130, "comp": 100, "eff": 130}],
                    hz_plan={"start": day(20), "base": 100, "done": list(range(1, 15))}, sim_days={day(3): 6, day(2): 4},
                    reviews={day(i): 10 for i in range(5)}, zm_daily={day(i): {"q": 20, "sec": 60} for i in range(5)}, zm_best={str(i): "1" for i in range(5)})
B = {b[1]: b[3] for b in coach.extra_badges([], store.settings())}
chk(all(B[k] for k in ("Hızlı Okuyucu", "Okuma Gelişimi", "Tam Anlama", "14 Gün Okuma", "Zihin Çırağı", "Zihin Ustası", "Tekrar Kahramanı", "Hata Avcısı")), f"rozetler kazanılmalı {B}")
chk(not B["30 Gün Seri"], "30 gün seri yok")
store.save_settings(hz_days=[day(i) for i in range(8)])
chk({b[1]: b[3] for b in coach.extra_badges([], store.settings())}["7 Gün Seri"], "7 gün seri rozeti")

# --- haftalık özet
reset()
store.save_settings(zm_daily={iso: {"q": 20, "ok": 15, "sec": 600}, day(3): {"q": 10, "ok": 10, "sec": 120}, day(9): {"q": 99, "ok": 99, "sec": 9999}},
                    reviews={iso: 4, day(10): 50}, sim_days={day(1): 3})
H = [{"ts": now, "mode": "exam", "total": 20, "pct": 70}, {"ts": now - 10 * 86400, "mode": "exam", "total": 20, "pct": 50}, {"ts": now - 40 * 86400, "mode": "exam", "total": 20, "pct": 10}]
W = coach.week_summary(H, store.settings(), today)
chk(W["exams"] == 1 and W["questions"] == 20 and W["avg_pct"] == 70 and W["prev_pct"] == 50, f"sınav özeti {W}")
chk(W["zm_q"] == 30 and W["zm_min"] == 12 and round(W["zm_acc"]) == 83 and W["reviews"] == 4 and W["sim"] == 3, f"diğer araçlar {W}")
chk(W["active_days"] >= 3 and W["hz"] is None, "çalışılan gün / okuma yok")
store.save_settings(hz_log=[{"d": iso, "wpm": 120, "comp": 75, "eff": 90}])
chk(coach.week_summary(H, store.settings(), today)["hz"]["n_week"] == 1, "okuma ölçümü haftalık özette")
# PDF (reportlab kuruluysa)
try:
    from core import pdf_export
    b = pdf_export.weekly_report_pdf("Ali", "5. Sınıf", [dict(h, correct=5, wrong=3, empty=2, net=4.0, per={}, topics={}) for h in H], [], 0.0, "", extra=W)
    chk(bytes(b[:4]) == b"%PDF", "haftalık PDF üretilmeli")
except ImportError:
    pass

# --- benzer soru üretimi (yapay zekâsız)
fam = next(g[0].__name__ for g in ai._MF_GENS)
src = ai._norm_q(ai._fam_fn(fam)("Matematik"), "Matematik")
q = dict(src, fam=fam, subject="Matematik")
S = ai.similar_questions(q, "5. Sınıf", 3)
chk(len(S) == 3, f"3 benzer soru gelmeli ({len(S)})")
for x in S:
    chk(x["answer"] in x["options"] and x["question"] + str(x["options"]) != q["question"] + str(q["options"]), "benzer soru: doğru cevap şıkta, kaynaktan farklı")
chk(len({s["question"] + str(s["options"]) for s in S}) == len(S), "benzer sorular birbirinden farklı")
chk(ai.similar_questions({"question": "x", "subject": "", "options": {}}, "", 3) == [], "kalıpsız ve havuzsuz soruda boş liste")
if errs:
    print("\n".join(errs)); sys.exit(1)
print("günlük plan / seri / rozet / haftalık özet tamam")
