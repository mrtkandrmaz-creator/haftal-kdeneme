# Gece bakım raporu

_2026-12-07 09:33 UTC_

## Kontroller
- Regresyon testleri: **GEÇTİ** (27/27 test geçti)
- Tutarlılık taraması (5. sınıf havuzu): **temiz**
- Şekil–metin denetimi: **temiz**

## Kod bakımı
- Ölü kod adayı: **1** işlev (4 satır). Otomatik silinmez; aynı adlı eski tanımlar ve takma adlar yanlış alarm verebilir, silmeden önce testle doğrulayın.
  `core/ai_engine:_tb`
- `if False` / `and False` / `or True` ölü dal sayısı: **4**
- app.py satır sayısı: 49960

## Müfredat
- MEB resmî programları çekildi: 5 kayıt, 4 hata
  - `8|T.C. İnkılap Tarihi ve Atatürkçülük`: yerleşik listede olmayan 16 kazanım kodu: TA.8.2.5, İTA.8.1.1, İTA.8.1.2, İTA.8.1.3, İTA.8.2.1, İTA.8.2.2, İTA.8.2.3, İTA.8.2.4, İTA.8.2.5, İTA.8.3.1, İTA.8.3.2, İTA.8.3.3, İTA.8.3.4, İTA.8.4.1, İTA.8.4.2
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)

## Sonuç
Tüm kontroller geçti.
