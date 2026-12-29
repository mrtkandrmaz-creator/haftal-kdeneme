# Yerel havuz otomatik doğrulama raporu

_2026-12-29_ · bağımsız yapay zekâ ile çözdürme (iki geçiş)

- Bu çalışmada denetlenen: **240** soru · doğrulanan: **222** · kesin hatalı: **18** · doğrulayıcıya ulaşılamayan: 0
- Toplam doğrulanmış: 6089 soru · havuzdan çıkarılan kesin hatalı soru–cevap: 452
- Kalıp denetimi: 1755 kalıp izleniyor; karantinada: 3

## Karantinadaki kalıplar (otomatik, 14 gün sonra yeniden denenir)

- `_bkt0_2_onc` — 2026-12-07 tarihinden beri · hata 3/5
- `_bkt1_5_dogru` — 2026-12-09 tarihinden beri · hata 3/5
- `_df_tab_cami_bolum` — 2026-12-08 tarihinden beri · hata 3/5
- `_df_yn_r_kuran` — 2026-12-18 tarihinden beri · hata 4/5
- `_mf_ac_but_cift` — 2026-12-12 tarihinden beri · hata 3/5
- `_mf_ac_cift` — 2026-12-05 tarihinden beri · hata 5/5
- `_mf_yn_aci_cift_roman` — 2026-12-19 tarihinden beri · hata 4/5
- `_mf_yn_yuzde_roman` — 2026-12-06 tarihinden beri · hata 3/5
- `_tf_at_bayram` — 2026-12-28 tarihinden beri · hata 4/6
- `_tf_gn_halk_oyunu` — 2026-12-12 tarihinden beri · hata 3/5

## Hata oranı yüksek kalıplar (en az 1 kesin hatalı soru)

| Kalıp | Denetlenen | Hatalı | Oran | Şekilli | Örnek |
|---|---|---|---|---|---|
| `_mf_lset_isin` | 5 | 5 | %100 | evet (yalnız rapor) | Bir öğrenci konu tekrarı yapıyor.
Yandaki şekilde I., II. ve III. ile  → I |
| `_mf_lset_dogru` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki problemi çözünüz.
Şekilde I., II. ve III. ile gösterilen çiz → III |
| `_mf_gv_uc_dogru` | 5 | 5 | %100 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki şekilde üç doğru O  → 80° |
| `_mf_cember_ad` | 5 | 5 | %100 | evet (yalnız rapor) | Şekildeki O merkezli çemberde gösterilen BC doğru parçasına ne ad veri → Çap |
| `_mf_ac_cift` | 5 | 5 | %100 | hayır | Bir çalışma kâğıdında şu soru vardır.
Ölçüleri 27° ve 63° olan iki açı → Tümler açılardır |
| `_ftr_yuz` | 5 | 5 | %100 | evet (yalnız rapor) | Şekle göre aşağıdaki soruyu cevaplayınız.
Arkadaşı sözünü tutmayınca M → T |
| `_ff_yn2_dina_ay` | 4 | 4 | %100 | hayır | Bu cisim Ay'a götürülüp dinamometreyle ölçülürse dinamometre kaç N gös → 10 N |
| `_ff_uz_gec_gece` | 5 | 5 | %100 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → R |
| `_ff_el_sembol_isim` | 5 | 5 | %100 | evet (yalnız rapor) | Şekilde bir devre elemanının sembolü K harfiyle gösterilmiştir.
Verile → Açık anahtar |
| `_ff_el_kart_hangi` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki görsele göre soruya cevap veriniz.
Şekilde dört elektrik dev → R |
| `_ff_cd_mk_ad` | 5 | 5 | %100 | evet (yalnız rapor) | Bir öğrenci mikroskopla incelediği canlıyı şekildeki gibi çizmiştir. R → Öglena |
| `_sf_yn_fis` | 5 | 4 | %80 | evet (yalnız rapor) | Fişe göre kasiyer kaç ₺ para üstü vermelidir? → 45 ₺ |
| `_sf_ss_yol3` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre şu soruyu yanıtlayınız.
Bir maha → S |
| `_mf_yn_aci_cift_roman` | 5 | 4 | %80 | hayır | Matematik dersinde şu soru çözülüyor.
Verilenlere göre aşağıdaki yargı → I ve II |
| `_mf_vt_pikto_top` | 5 | 4 | %80 | evet (yalnız rapor) | Görselde verilen bilgilere göre soruya cevap veriniz.
Aşağıdaki şekil  → 250 |
| `_mf_od_esit_say` | 5 | 4 | %80 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki şekilde eş parçalar → 2 |
| `_mf_ang_butunler` | 5 | 4 | %80 | evet (yalnız rapor) | Bir öğrenci konu tekrarı yapıyor.
Şekilde ölçüsü verilen AOB açısının  → 110 |
| `_ff_uz_yor_evre` | 5 | 4 | %80 | evet (yalnız rapor) | Şekilde Ay'ın Dünya çevresindeki sekiz konumu harflerle gösterilmiştir → Yeni Ay |
| `_ff_uz_gys_ad` | 5 | 4 | %80 | evet (yalnız rapor) | Verilen şekilde Güneş'in bölümleri harflerle gösterilmiştir.
Bu bilgil → Yüzey |
| `_ff_uz_gec_gunduz` | 5 | 4 | %80 | evet (yalnız rapor) | Şekle göre aşağıdaki soruyu cevaplayınız.
Şekilde Dünya'nın Güneş'ten  → S |
| `_ff_uz_gec_gece_yarisi` | 5 | 4 | %80 | evet (yalnız rapor) | Yandaki şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → L |
| `_ff_el_sembol_acikkapali` | 5 | 4 | %80 | evet (yalnız rapor) | Yandaki şekilde dört devre elemanının sembolü harflerle gösterilmiştir → S |
| `_ff_cv_say` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre soruya cevap veriniz.
Şekilde ev → 1 |
| `_ff_cd_mk_hareket` | 5 | 4 | %80 | evet (yalnız rapor) | Mikroskopla incelenen ve şekilde gösterilen K canlısı, hareketini şeki → Kamçı |
| `_fdn_cami` | 5 | 4 | %80 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak soruyu çözünüz.
Şekilde bir caminin → L |
| `_df_yn_r_kuran` | 5 | 4 | %80 | hayır | Buna göre aşağıdaki yargılardan hangileri doğrudur? → I ve III |
| `_fdn_cami2` | 4 | 3 | %75 | evet (yalnız rapor) | Aşağıdaki görsele göre sorulanı bulunuz.
Şekilde bir caminin bölümleri → Kubbe |
| `_tf_at_bayram` | 6 | 4 | %67 | hayır | Tabloda millî bayram, andığı olay ve tarihi ile ilgili dört satır veri → L satırı |
| `_mf_yv_hangisine` | 6 | 4 | %67 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki sayı doğrusunda uçl → 100 000 |
| `_ftr_yuz2` | 6 | 4 | %67 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak sorulanı bulunuz.
Şekilde T harfiyl → Kızgınlık |
| `_ff_uz_gec_sonra` | 6 | 4 | %67 | evet (yalnız rapor) | Şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı gösterilmiştir → Gündüz olur. |
| `_ff_kv_yay_uzama` | 6 | 4 | %67 | evet (yalnız rapor) | Şekilde aynı yaya özdeş 100 g'lık cisimler art arda asılmış ve yayın b → 8 cm |
| `_ff_dh_isk_sirala` | 6 | 4 | %67 | evet (yalnız rapor) | Aşağıdaki görselde verilen bilgiler doğrultusunda sorulanı bulunuz.
Bi → M - R - P - K |
| `_tf_gn_halk_oyunu` | 5 | 3 | %60 | hayır | Tabloda halk oyunu, özelliği ve yöresi ile ilgili dört satır verilmişt → L satırı |
| `_mf_yn_yuzde_roman` | 5 | 3 | %60 | hayır | Bir öğrenci konu tekrarı yapıyor.
Bu bilgilere göre aşağıdaki yargılar → II ve III |
| `_mf_tum_cift` | 5 | 3 | %60 | evet (yalnız rapor) | Bir kitaptaki etkinlik inceleniyor.
Şekilde ölçüsü verilen açı, aşağıd → 40° |
| `_mf_od_kart_en` | 5 | 3 | %60 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Verilen şekilde farklı göst → L |
| `_mf_ks_tamsayili` | 5 | 3 | %60 | evet (yalnız rapor) | Görselde eş parçalara bölünmüş özdeş bütünlerin taralı kısımları veril → 2 1/4 |
| `_mf_ac_but_cift` | 5 | 3 | %60 | hayır | Bir öğrenci konu tekrarı yapıyor.
Ölçüleri 81° ve 99° olan iki açı içi → Bütünler açılardır |
| `_ff_uz_gec_oglen` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → K |
