# Gece bakım raporu

_2026-12-05 08:52 UTC_

## Kontroller
- Regresyon testleri: **KALDI** (25/26 test geçti)
```
GEÇTİ  gunluk                     1.4 sn
GEÇTİ  hatali_kalip               1.2 sn
GEÇTİ  havuz_aritmetik            2.5 sn
GEÇTİ  hizli                      0.7 sn
GEÇTİ  icerik_basliklari          0.1 sn
GEÇTİ  kazanim_kapsami           27.2 sn
KALDI  konu_saflik                2.7 sn
   Traceback (most recent call last):
     File "/home/runner/work/haftal-kdeneme/haftal-kdeneme/tools/tests/test_konu_saflik.py", line 89, in <module>
       assert not problems, f"{len(problems)} sorun: {problems[:12]}"
              ^^^^^^^^^^^^
   AssertionError: 16 sorun: [('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4']), ('mat-tek-kazanim-degil', '_mf_ca_tur', ['MAT.5.4.1', 'MAT.5.4.2', 'MAT.5.4.3', 'MAT.5.4.4'])]
GEÇTİ  kural_tohum                1.1 sn
GEÇTİ  mat_aile_kapsam            1.3 sn
GEÇTİ  meydan                     0.7 sn
GEÇTİ  motivasyon                 0.1 sn
GEÇTİ  odul                       1.3 sn
GEÇTİ  olumsuz_kok                0.7 sn
GEÇTİ  olumsuz_soru               1.2 sn
GEÇTİ  oto_dogrulama              0.0 sn
GEÇTİ  oyunlar                    0.1 sn
GEÇTİ  sekil_cizim                1.4 sn
GEÇTİ  yeni_nesil                 2.6 sn

25/26 test geçti
```
- Tutarlılık taraması (5. sınıf havuzu): **temiz**
- Şekil–metin denetimi: **temiz**

## Kod bakımı
- Ölü kod adayı: **0** işlev (0 satır). Otomatik silinmez; aynı adlı eski tanımlar ve takma adlar yanlış alarm verebilir, silmeden önce testle doğrulayın.
- `if False` / `and False` / `or True` ölü dal sayısı: **2**
- app.py satır sayısı: 47668

## Müfredat
- MEB resmî programları çekildi: 13 kayıt, 2 hata
  - `5|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 18 kazanım kodu: DKAB.5.1.1, DKAB.5.1.2, DKAB.5.1.3, DKAB.5.1.4, DKAB.5.2.1, DKAB.5.2.2, DKAB.5.2.3, DKAB.5.2.4, DKAB.5.3.1, DKAB.5.3.2, DKAB.5.3.3, DKAB.5.3.4, DKAB.5.4.1, DKAB.5.4.2, DKAB.5.4.3
  - `5|Fen Bilimleri`: yerleşik listede olmayan 26 kazanım kodu: FB.5.1.1, FB.5.1.2, FB.5.1.3, FB.5.1.4, FB.5.2.1, FB.5.2.2, FB.5.2.3, FB.5.2.4, FB.5.3.2, FB.5.3.3, FB.5.3.4, FB.5.4.1, FB.5.4.2, FB.5.4.3, FB.5.5.1
  - `6|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 18 kazanım kodu: DKAB.6.1.1, DKAB.6.1.2, DKAB.6.1.3, DKAB.6.1.4, DKAB.6.2.1, DKAB.6.2.2, DKAB.6.2.3, DKAB.6.2.4, DKAB.6.3.1, DKAB.6.3.2, DKAB.6.3.3, DKAB.6.3.4, DKAB.6.3.5, DKAB.6.4.1, DKAB.6.4.2
  - `6|Fen Bilimleri`: yerleşik listede olmayan 36 kazanım kodu: FB.6.1.1, FB.6.1.2, FB.6.1.3, FB.6.1.4, FB.6.2.1, FB.6.2.2, FB.6.2.3, FB.6.3.1, FB.6.3.2, FB.6.3.3, FB.6.3.4, FB.6.3.5, FB.6.3.6, FB.6.3.7, FB.6.3.8
  - `7|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 17 kazanım kodu: DKAB.7.1.1, DKAB.7.1.2, DKAB.7.1.3, DKAB.7.1.4, DKAB.7.2.1, DKAB.7.2.2, DKAB.7.2.3, DKAB.7.2.4, DKAB.7.3.1, DKAB.7.3.2, DKAB.7.3.3, DKAB.7.3.4, DKAB.7.4.1, DKAB.7.4.2, DKAB.7.4.3
  - `7|Fen Bilimleri`: yerleşik listede olmayan 35 kazanım kodu: FB.7.1.1, FB.7.1.2, FB.7.1.3, FB.7.1.4, FB.7.1.5, FB.7.2.1, FB.7.2.2, FB.7.2.3, FB.7.3.1, FB.7.3.2, FB.7.3.3, FB.7.3.4, FB.7.3.5, FB.7.3.6, FB.7.3.7
  - `8|Din Kültürü ve Ahlak Bilgisi`: yerleşik listede olmayan 19 kazanım kodu: DKAB.8.1.1, DKAB.8.1.2, DKAB.8.1.3, DKAB.8.1.4, DKAB.8.2.1, DKAB.8.2.2, DKAB.8.2.3, DKAB.8.2.4, DKAB.8.3.1, DKAB.8.3.2, DKAB.8.3.3, DKAB.8.4.1, DKAB.8.4.2, DKAB.8.4.3, DKAB.8.4.4
  - `8|Fen Bilimleri`: yerleşik listede olmayan 43 kazanım kodu: FB.8.1.1, FB.8.1.2, FB.8.2.1, FB.8.2.2, FB.8.3.1, FB.8.3.2, FB.8.3.3, FB.8.3.4, FB.8.3.5, FB.8.3.6, FB.8.3.7, FB.8.3.8, FB.8.4.1, FB.8.4.2, FB.8.4.3
  - `8|T.C. İnkılap Tarihi ve Atatürkçülük`: yerleşik listede olmayan 16 kazanım kodu: TA.8.2.5, İTA.8.1.1, İTA.8.1.2, İTA.8.1.3, İTA.8.2.1, İTA.8.2.2, İTA.8.2.3, İTA.8.2.4, İTA.8.2.5, İTA.8.3.1, İTA.8.3.2, İTA.8.3.3, İTA.8.3.4, İTA.8.4.1, İTA.8.4.2
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)
  - indirme hatası: ReadTimeout: HTTPSConnectionPool(host='mufredat.meb.gov.tr', port=443): Read timed out. (read timeout=60)

## Sonuç
**BAŞARISIZ:** run_checks
