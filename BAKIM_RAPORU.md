# Gece bakım raporu

_2026-12-20 05:57 UTC_

## Kontroller
- Regresyon testleri: **KALDI** (28/29 test geçti)
```
GEÇTİ  havuz_aritmetik            2.7 sn
GEÇTİ  hizli                      0.8 sn
GEÇTİ  icerik_basliklari          0.1 sn
GEÇTİ  kazanim_kapsami           25.3 sn
KALDI  kesisim                    0.0 sn
   Traceback (most recent call last):
     File "/home/runner/work/haftal-kdeneme/haftal-kdeneme/tools/tests/test_kesisim.py", line 13, in <module>
       assert all(q.get("shape") for q in qs)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   AssertionError
GEÇTİ  konu_saflik                2.8 sn
GEÇTİ  kural_tohum                1.2 sn
GEÇTİ  mat7                       8.2 sn
GEÇTİ  mat_aile_kapsam            1.4 sn
GEÇTİ  meydan                     0.8 sn
GEÇTİ  motivasyon                 0.1 sn
GEÇTİ  odul                       1.4 sn
GEÇTİ  olumsuz_kok                0.8 sn
GEÇTİ  olumsuz_soru               1.2 sn
GEÇTİ  oto_dogrulama              0.0 sn
GEÇTİ  oyunlar                    0.1 sn
GEÇTİ  sekil_cizim                1.4 sn
GEÇTİ  yeni_nesil                 2.5 sn

28/29 test geçti
```
- Tutarlılık taraması (5. sınıf havuzu): **temiz**
- Şekil–metin denetimi: **temiz**

## Kod bakımı
- Ölü kod adayı: **7** işlev (86 satır). Otomatik silinmez; aynı adlı eski tanımlar ve takma adlar yanlış alarm verebilir, silmeden önce testle doğrulayın.
  `core/ai_engine:_ck_tri`, `core/ai_engine:_mf5_ck_cevre`, `core/ai_engine:_mf5_ck_eksik`, `core/ai_engine:_mf5_ck_esit`, `core/ai_engine:_mf5_ck_tur`, `core/ai_engine:_tb`, `ui/dil:_clear_lang`
- `if False` / `and False` / `or True` ölü dal sayısı: **8**
- app.py satır sayısı: 53832

## Müfredat
- MEB resmî programları çekildi: 5 kayıt, 4 hata
  - `5|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 18 kazanım kodu: DKAB.5.1.1, DKAB.5.1.2, DKAB.5.1.3, DKAB.5.1.4, DKAB.5.2.1, DKAB.5.2.2, DKAB.5.2.3, DKAB.5.2.4, DKAB.5.3.1, DKAB.5.3.2, DKAB.5.3.3, DKAB.5.3.4, DKAB.5.4.1, DKAB.5.4.2, DKAB.5.4.3
  - `6|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 18 kazanım kodu: DKAB.6.1.1, DKAB.6.1.2, DKAB.6.1.3, DKAB.6.1.4, DKAB.6.2.1, DKAB.6.2.2, DKAB.6.2.3, DKAB.6.2.4, DKAB.6.3.1, DKAB.6.3.2, DKAB.6.3.3, DKAB.6.3.4, DKAB.6.3.5, DKAB.6.4.1, DKAB.6.4.2
  - `7|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 17 kazanım kodu: DKAB.7.1.1, DKAB.7.1.2, DKAB.7.1.3, DKAB.7.1.4, DKAB.7.2.1, DKAB.7.2.2, DKAB.7.2.3, DKAB.7.2.4, DKAB.7.3.1, DKAB.7.3.2, DKAB.7.3.3, DKAB.7.3.4, DKAB.7.4.1, DKAB.7.4.2, DKAB.7.4.3
  - `8|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 19 kazanım kodu: DKAB.8.1.1, DKAB.8.1.2, DKAB.8.1.3, DKAB.8.1.4, DKAB.8.2.1, DKAB.8.2.2, DKAB.8.2.3, DKAB.8.2.4, DKAB.8.3.1, DKAB.8.3.2, DKAB.8.3.3, DKAB.8.4.1, DKAB.8.4.2, DKAB.8.4.3, DKAB.8.4.4
  - `8|T.C. İnkılap Tarihi ve Atatürkçülük`: yerleşik listede olmayan 16 kazanım kodu: TA.8.2.5, İTA.8.1.1, İTA.8.1.2, İTA.8.1.3, İTA.8.2.1, İTA.8.2.2, İTA.8.2.3, İTA.8.2.4, İTA.8.2.5, İTA.8.3.1, İTA.8.3.2, İTA.8.3.3, İTA.8.3.4, İTA.8.4.1, İTA.8.4.2
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)

## Sonuç
**BAŞARISIZ:** run_checks
