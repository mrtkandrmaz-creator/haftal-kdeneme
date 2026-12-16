# Gece bakım raporu

_2026-12-16 12:08 UTC_

## Kontroller
- Regresyon testleri: **KALDI** (28/29 test geçti)
```
GEÇTİ  havuz_aritmetik            2.6 sn
GEÇTİ  hizli                      0.8 sn
GEÇTİ  icerik_basliklari          0.1 sn
GEÇTİ  kazanim_kapsami           19.2 sn
KALDI  kesisim                    0.0 sn
   Traceback (most recent call last):
     File "/home/runner/work/haftal-kdeneme/haftal-kdeneme/tools/tests/test_kesisim.py", line 13, in <module>
       assert all(q.get("shape") for q in qs)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   AssertionError
GEÇTİ  konu_saflik                2.9 sn
GEÇTİ  kural_tohum                1.1 sn
GEÇTİ  mat7                       6.8 sn
GEÇTİ  mat_aile_kapsam            1.2 sn
GEÇTİ  meydan                     0.7 sn
GEÇTİ  motivasyon                 0.0 sn
GEÇTİ  odul                       1.2 sn
GEÇTİ  olumsuz_kok                0.7 sn
GEÇTİ  olumsuz_soru               1.0 sn
GEÇTİ  oto_dogrulama              0.0 sn
GEÇTİ  oyunlar                    0.0 sn
GEÇTİ  sekil_cizim                1.2 sn
GEÇTİ  yeni_nesil                 1.9 sn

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
- MEB resmî programları çekildi: 8 kayıt, 2 hata
  - `5|Sosyal Bilgiler`: yerleşik listede olmayan 19 kazanım kodu: SB.5.1.1, SB.5.1.2, SB.5.1.3, SB.5.2.1, SB.5.2.2, SB.5.2.3, SB.5.2.4, SB.5.3.1, SB.5.3.2, SB.5.3.3, SB.5.4.1, SB.5.4.2, SB.5.4.3, SB.5.4.4, SB.5.5.1
  - `6|Sosyal Bilgiler`: yerleşik listede olmayan 18 kazanım kodu: SB.6.1.1, SB.6.1.2, SB.6.1.3, SB.6.2.1, SB.6.2.2, SB.6.2.3, SB.6.3.1, SB.6.3.2, SB.6.3.3, SB.6.3.4, SB.6.4.1, SB.6.4.2, SB.6.4.3, SB.6.5.1, SB.6.5.2
  - `7|Sosyal Bilgiler`: yerleşik listede olmayan 17 kazanım kodu: SB.7.1.1, SB.7.1.2, SB.7.1.3, SB.7.2.1, SB.7.2.2, SB.7.3.1, SB.7.3.2, SB.7.3.3, SB.7.4.1, SB.7.4.2, SB.7.4.3, SB.7.4.4, SB.7.5.1, SB.7.5.2, SB.7.6.1
  - `8|T.C. İnkılap Tarihi ve Atatürkçülük`: yerleşik listede olmayan 16 kazanım kodu: TA.8.2.5, İTA.8.1.1, İTA.8.1.2, İTA.8.1.3, İTA.8.2.1, İTA.8.2.2, İTA.8.2.3, İTA.8.2.4, İTA.8.2.5, İTA.8.3.1, İTA.8.3.2, İTA.8.3.3, İTA.8.3.4, İTA.8.4.1, İTA.8.4.2
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)

## Sonuç
**BAŞARISIZ:** run_checks
