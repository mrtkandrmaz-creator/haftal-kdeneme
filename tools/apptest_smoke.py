#!/usr/bin/env python3
"""Streamlit AppTest duman testi: uygulama açılıyor mu, ana ekran hatasız çiziliyor mu?
Kullanım: python tools/apptest_smoke.py   (streamlit>=1.40 gerekir)"""
import os, sys, tempfile
os.environ.setdefault("DENEMEMATIK_DATA", tempfile.mkdtemp())
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from streamlit.testing.v1 import AppTest  # noqa: E402


def hatalar(at):
    out = [f"istisna: {e.value}" for e in at.exception]
    out += [f"hata kutusu: {e.value}" for e in at.error]
    return out


def main():
    at = AppTest.from_file(os.path.join(ROOT, "app.py"), default_timeout=180)
    at.run()
    bad = hatalar(at)
    n = len(at.main) + len(at.sidebar)
    print(f"1. açılış: {n} öğe, {len(bad)} hata")
    # etkileşim: ilk seçim kutusunu değiştirip yeniden çiz (ders/sınıf seçimi)
    for sb in list(at.sidebar.selectbox)[:2] + list(at.main.selectbox)[:2]:
        try:
            if len(sb.options) > 1:
                sb.select_index(1)
                at.run()
                bad += hatalar(at)
                print(f"2. '{sb.label}' değişti: {len(hatalar(at))} hata")
        except Exception as e:  # noqa
            print("   atlandı:", sb.label, e)
    if n == 0:
        bad.append("ekran boş çizildi")
    for b in dict.fromkeys(bad):
        print("   ✗", str(b)[:300])
    print("DUMAN TESTİ", "BAŞARISIZ" if bad else "GEÇTİ")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
