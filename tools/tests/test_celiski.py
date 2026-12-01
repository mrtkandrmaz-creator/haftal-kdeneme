"""Havuz içi çelişki dedektörü: aynı soru farklı cevap, aynı ifade hem doğru hem yanlış; temiz havuzda bulgu yok."""
import collections, os as _os, sys
_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
sys.path.insert(0, _os.path.join(_ROOT, "tools"))
import tutarlilik_taramasi as tt


def q(question, opts, ans, fam="f", passage=""):
    return {"question": question, "options": dict(zip("ABCD", opts)), "answer": ans, "fam": fam, "passage": passage}


S1, S2, S3, S4 = "Namaz her Müslümana farzdır elbette", "Oruç yalnızca Ramazan ayında tutulur sadece", "Zekât zengin kişilere verilir mutlaka", "Hac her yıl herkese zorunludur kesinlikle"
A1, A2, A3 = "Abdest almak namazın şartıdır ve temizliktir", "Kıble Kâbe yönüdür ve namazda dönülür", "Cuma namazı camide cemaatle kılınır"
temiz = [q("Aşağıdakilerden hangisi doğrudur?", [A1, S1, S2, S3], "A"), q("Aşağıdakilerden hangisi doğrudur?", [A2, S1, S2, S4], "A")]
b = collections.defaultdict(list); tt._celiski(temiz, b)
assert not b, dict(b)

# (1) aynı soru, aynı şıklar, farklı doğru cevap
c1 = [q("Hangisi doğrudur?", [A1, S1, S2, S3], "A"), q("Hangisi doğrudur?", [A1, S1, S2, S3], "B")]
b = collections.defaultdict(list); tt._celiski(c1, b)
assert len(b["çelişki-aynı-soru"]) == 1, dict(b)

# (2) aynı ifade bir soruda doğru cevap, başka soruda 'yanlış' sorusunun doğru olmayan şıkkı… (A1 doğru; sonra 'hangisi yanlıştır' sorusunda A1 yanlış ifade olarak cevap)
c2 = [q("Hangisi doğrudur?", [A1, S1, S2, S3], "A"), q("Hangisi yanlıştır?", [A1, A2, A3, S4], "A")]
b = collections.defaultdict(list); tt._celiski(c2, b)
assert len(b["çelişki-ifade"]) == 1, dict(b)

# (3) okuma metni farklıysa aynı cümle farklı doğruluk taşıyabilir: çelişki sayılmaz
c3 = [q("Metne göre hangisi doğrudur?", [A1, S1, S2, S3], "A", passage="Metin bir: abdest ..."), q("Metne göre hangisi yanlıştır?", [A1, A2, A3, S4], "A", passage="Metin iki: başka ...")]
b = collections.defaultdict(list); tt._celiski(c3, b)
assert not b, dict(b)
print("OK çelişki dedektörü")
