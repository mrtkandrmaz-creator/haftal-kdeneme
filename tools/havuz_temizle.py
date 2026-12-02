"""Otomatik doğrulamada KESİN hatalı bulunan soru–cevap çiftlerini (pool/oto_dogrulama.json 'bad') havuzdan hemen siler.
Havuz haftalık yenilendiği için hatalı soru yeniden üretim beklemeden çıkar. Yalnız değişen ünite parçaları yeniden yazılır."""
import os, sys, tempfile
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_ROOT, "tools"))
os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
os.environ["DENEMEMATIK_POOL_DIR"] = os.path.join(_ROOT, "pool")
os.environ.pop("DENEMEMATIK_NO_POOL", None)
import build_pool as bp
import oto_dogrulama as od

SUBJECTS = ("Matematik", "Fen Bilimleri", "Türkçe", "Sosyal Bilgiler", "Din Kültürü ve Ahlak Bilgisi", "İngilizce")


def main(grades=("5. Sınıf",)):
    bad = {x for x in od.load_state().get("bad", []) if isinstance(x, str)}
    if not bad:
        print("temizlenecek hatalı soru yok")
        return 0
    ai, _cur, _st = bp.load_pkg(os.path.join(_ROOT, "app.py"))
    total = 0
    for g in grades:
        for sj in SUBJECTS:
            path, qs = bp.read_pool(ai, g, sj)
            keep = [q for q in qs if od.exact_key(q) not in bad]
            if qs and len(keep) != len(qs):
                bp.write_pool(path, keep)
                print(f"{g} {sj}: {len(qs) - len(keep)} hatalı soru silindi")
                total += len(qs) - len(keep)
    print("toplam silinen:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
