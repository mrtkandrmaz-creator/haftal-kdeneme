"""Gece doğrulama işinin sağlık özeti: sessiz arızaları görünür kılar.
Ortam: ADIM_<ad>=success|failure|skipped|cancelled (iş akışı adımlarının sonuçları).
Çıktı: GECE_SAGLIK.md; ciddi sorun varsa çıkış kodu 1 (GitHub işi kırmızı gösterir ve e-posta gider)."""
import datetime, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
STATE = os.path.join(ROOT, "pool", "oto_dogrulama.json")
OUT = os.path.join(ROOT, "GECE_SAGLIK.md")
ADIMLAR = [("BANKA", "Bilgi bankası doğrulaması"), ("OTO", "Yerel havuz otomatik doğrulaması"),
           ("TEMIZLE", "Hatalı soruları havuzdan silme"), ("SEKIL", "Şekil-metin denetimi")]
UNV_ESIK = 0.5   # denetlenenlerin bu oranından fazlasına doğrulayıcı ulaşılamadıysa: anahtarlar/kota sorunu


def degerlendir(gecmis, adimlar, bugun):
    """-> (ciddi_sorunlar, uyarılar). Saf fonksiyon (test edilebilir)."""
    ciddi, uyari = [], []
    for k, ad in ADIMLAR:
        if adimlar.get(k) == "failure":
            (ciddi if k == "OTO" else uyari).append(f"{ad} adımı HATA verdi")
    son = gecmis[-1] if gecmis else None
    if not son:
        ciddi.append("Doğrulama geçmişi yok: otomatik doğrulama hiç çalışmamış")
    else:
        if son.get("t") != bugun:
            ciddi.append(f"Doğrulama bugün çalışmadı (son kayıt: {son.get('t')})")
        elif son.get("anahtar") is False:
            ciddi.append("API anahtarı bulunamadı: doğrulama atlandı (secret'ları kontrol edin)")
        elif son.get("n", 0) and son.get("unv", 0) / son["n"] > UNV_ESIK:
            ciddi.append(f"Doğrulayıcıya ulaşılamadı: {son['unv']}/{son['n']} soru doğrulanamadı (anahtarlar bitmiş / kota dolmuş olabilir)")
        elif son.get("n", 0) == 0:
            uyari.append("Bugün denetlenecek soru seçilmedi")
    return ciddi, uyari


def main():
    try:
        with open(STATE, encoding="utf-8") as f:
            gecmis = (json.load(f) or {}).get("gecmis", [])
    except Exception:
        gecmis = []
    adimlar = {k: os.environ.get("ADIM_" + k, "") for k, _ in ADIMLAR}
    bugun = datetime.date.today().isoformat()
    ciddi, uyari = degerlendir(gecmis, adimlar, bugun)
    L = ["# Gece doğrulama sağlık özeti", "", f"_{bugun}_ · durum: **{'SORUN VAR' if ciddi else 'sağlıklı'}**", ""]
    if ciddi or uyari:
        L += [f"- ❌ {x}" for x in ciddi] + [f"- ⚠️ {x}" for x in uyari] + [""]
    L += ["## Adımlar", "", "| Adım | Sonuç |", "|---|---|"] + [f"| {ad} | {adimlar.get(k) or '-'} |" for k, ad in ADIMLAR]
    L += ["", "## Son çalışmalar", "", "| Gün | Denetlenen | Doğrulanan | Kesin hatalı | Ulaşılamayan |", "|---|---|---|---|---|"]
    for x in reversed(gecmis[-14:]):
        L.append(f"| {x.get('t')} | {x.get('n', 0)} | {x.get('ok', 0)} | {x.get('bad', 0)} | {x.get('unv', 0)}{'' if x.get('anahtar', True) else ' (anahtar yok)'} |")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    for x in ciddi:
        print(f"::error::{x}")
    for x in uyari:
        print(f"::warning::{x}")
    print("\n".join(L))
    return 1 if ciddi else 0


if __name__ == "__main__":
    sys.exit(main())
