# Yerel havuz otomatik doğrulama raporu

_2026-12-10_ · bağımsız yapay zekâ ile çözdürme (iki geçiş)

- Bu çalışmada denetlenen: **240** soru · doğrulanan: **221** · kesin hatalı: **15** · doğrulayıcıya ulaşılamayan: 4
- Toplam doğrulanmış: 1993 soru · havuzdan çıkarılan kesin hatalı soru–cevap: 151
- Kalıp denetimi: 979 kalıp izleniyor; karantinada: 5

## Karantinadaki kalıplar (otomatik, 14 gün sonra yeniden denenir)

- `_bkt0_2_onc` — 2026-12-07 tarihinden beri · hata 3/5
- `_bkt1_5_dogru` — 2026-12-09 tarihinden beri · hata 3/5
- `_df_tab_cami_bolum` — 2026-12-08 tarihinden beri · hata 3/5
- `_mf_ac_cift` — 2026-12-05 tarihinden beri · hata 5/5
- `_mf_yn_yuzde_roman` — 2026-12-06 tarihinden beri · hata 3/5

## Hata oranı yüksek kalıplar (en az 1 kesin hatalı soru)

| Kalıp | Denetlenen | Hatalı | Oran | Şekilli | Örnek |
|---|---|---|---|---|---|
| `_mf_yn_koli` | 2 | 2 | %100 | hayır | Bir kitaptaki etkinlik inceleniyor.
Bir kırtasiyeci 42 kalemi, her bir → 6 |
| `_mf_ond_buyuk` | 1 | 1 | %100 | hayır | Şu soruyu yanıtlayınız.
Aşağıdaki ondalık gösterimlerden hangisi en bü → 8,4 |
| `_mf_lset_isin` | 5 | 5 | %100 | evet (yalnız rapor) | Bir öğrenci konu tekrarı yapıyor.
Yandaki şekilde I., II. ve III. ile  → I |
| `_mf_lset_dogru` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki problemi çözünüz.
Şekilde I., II. ve III. ile gösterilen çiz → III |
| `_mf_cember_ad` | 5 | 5 | %100 | evet (yalnız rapor) | Şekildeki O merkezli çemberde gösterilen BC doğru parçasına ne ad veri → Çap |
| `_mf_ac_cift` | 5 | 5 | %100 | hayır | Bir çalışma kâğıdında şu soru vardır.
Ölçüleri 27° ve 63° olan iki açı → Tümler açılardır |
| `_mf5_tg_kesis` | 1 | 1 | %100 | hayır | Bir düzlemde birbirine paralel olmayan ve aynı noktadan geçmeyen 4 doğ → 6 |
| `_ff_uz_gec_gece` | 2 | 2 | %100 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → R |
| `_ff_el_kart_hangi` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki görsele göre soruya cevap veriniz.
Şekilde dört elektrik dev → R |
| `_ff_cd_alan_say` | 2 | 2 | %100 | evet (yalnız rapor) | Şekilde bir mikroskoptan bakıldığında görülen görüntü verilmiştir.
Bun → 1 |
| `_mf_od_esit_say` | 5 | 4 | %80 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki şekilde eş parçalar → 2 |
| `_ff_uz_gec_gunduz` | 5 | 4 | %80 | evet (yalnız rapor) | Şekle göre aşağıdaki soruyu cevaplayınız.
Şekilde Dünya'nın Güneş'ten  → S |
| `_ff_cv_say` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre soruya cevap veriniz.
Şekilde ev → 1 |
| `_fdn_cami` | 5 | 4 | %80 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak soruyu çözünüz.
Şekilde bir caminin → L |
| `_ff_dh_isk_sirala` | 6 | 4 | %67 | evet (yalnız rapor) | Aşağıdaki görselde verilen bilgiler doğrultusunda sorulanı bulunuz.
Bi → M - R - P - K |
| `_mf_yn_yuzde_roman` | 5 | 3 | %60 | hayır | Bir öğrenci konu tekrarı yapıyor.
Bu bilgilere göre aşağıdaki yargılar → II ve III |
| `_mf_od_kart_en` | 5 | 3 | %60 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Verilen şekilde farklı göst → L |
| `_mf_ks_tamsayili` | 5 | 3 | %60 | evet (yalnız rapor) | Görselde eş parçalara bölünmüş özdeş bütünlerin taralı kısımları veril → 2 1/4 |
| `_ff_uz_gec_oglen` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → K |
| `_ff_uz_buy_en` | 5 | 3 | %60 | evet (yalnız rapor) | Görselde verilen bilgilere göre soruya cevap veriniz.
Şekilde Güneş, D → T |
| `_ff_lt_kart_dur` | 5 | 3 | %60 | evet (yalnız rapor) | Aşağıdaki görselde verilen bilgiler doğrultusunda sorulanı bulunuz.
Şe → M |
| `_ff_kv_etki_cift` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde verilenleri dikkate alarak şu soruyu yanıtlayınız.
Şek → M ve T |
| `_fen_en_konum` | 5 | 3 | %60 | evet (yalnız rapor) | Look at the picture. Where is the ball? → It is in the box. |
| `_df_tab_cami_bolum` | 5 | 3 | %60 | hayır | Tabloda caminin bölümü ve işlevi ile ilgili dört satır verilmiştir.
Bu → M satırı |
| `_bkt1_5_dogru` | 5 | 3 | %60 | hayır | Atatürk'ü Tanımak konusunda verilen bilgilerden hangisi doğrudur? → Doğada çöp bırakmanın zararlar |
| `_bkt0_2_onc` | 5 | 3 | %60 | hayır | I. Uzun eşek, oyuncuların eğilen arkadaşlarının üzerinden atlayarak ge → I ve III |
| `_mf_vt_pikto_top` | 2 | 1 | %50 | evet (yalnız rapor) | Görselde verilen bilgilere göre soruya cevap veriniz.
Aşağıdaki şekil  → 250 |
| `_ff_cd_sl_gorev` | 2 | 1 | %50 | evet (yalnız rapor) | Şekilde mikroskopta incelenmek üzere hazırlanan bir örnek gösterilmişt → İncelenecek örneğin üzerine ko |
| `_ff_cd_mk_ozellik2` | 2 | 1 | %50 | evet (yalnız rapor) | Verilen şekilde mikroskopla incelenen dört canlı harflerle gösterilmiş → S |
| `_ff_cd_kart_ayni` | 2 | 1 | %50 | evet (yalnız rapor) | Verilen şekilde harflerle gösterilen canlılar aynı gruptadır.
Buna gör → Meşe ağacı |
| `_ff_cd_alan_yok` | 2 | 1 | %50 | evet (yalnız rapor) | Verilen şekilde bir mikroskoptan bakıldığında görülen görüntü verilmiş → Amip |
| `_sf_bg_kultur_davranis` | 5 | 2 | %40 | hayır | Tabloda dört davranış verilmiştir.
Aşağıdaki davranışlardan hangisi fa → M satırı |
| `_mf_yuz_oran` | 5 | 2 | %40 | hayır | Bir matematik ödevinde şu soru yer alıyor.
Burak, 40 soruluk bir denem → %75 |
| `_mf_yn_tum_rampa` | 5 | 2 | %40 | evet (yalnız rapor) | Bir tekrar testinde şu soru sorulmuştur.
Duvar yere diktir. Bir merdiv → 65 |
| `_mf_bd_rakam` | 5 | 2 | %40 | evet (yalnız rapor) | Verilen şekilde bir doğal sayı basamak tablosunda gösterilmiştir.
K il → 6 |
| `_mf_abk_deger` | 5 | 2 | %40 | evet (yalnız rapor) | Görseldeki abaküste her çubuk bir basamağı göstermektedir.
Buna göre R → 60 |
| `_mf5_pr_tablo` | 5 | 2 | %40 | hayır | Tablodaki verilerden yararlanarak aşağıdaki soruyu çözünüz.
Tabloda ba → R |
| `_ff_yn2_kuf` | 5 | 2 | %40 | hayır | Tabloya göre nemli ve ılık ile kuru ve ılık için ölçülen değerler aras → 22 cm² |
| `_ff_uz_buy_ad` | 5 | 2 | %40 | evet (yalnız rapor) | Yandaki şekilde Güneş, Dünya ve Ay'ın büyüklükleri karşılaştırmalı ola → Ay |
| `_ff_kv_etki_say` | 5 | 2 | %40 | evet (yalnız rapor) | Çalışma kâğıdındaki şekle bakarak aşağıdaki soruyu çözünüz.
Şekilde ci → 2 |
