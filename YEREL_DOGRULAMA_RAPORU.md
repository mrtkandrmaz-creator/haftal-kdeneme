# Yerel havuz otomatik doğrulama raporu

_2026-12-15_ · bağımsız yapay zekâ ile çözdürme (iki geçiş)

- Bu çalışmada denetlenen: **240** soru · doğrulanan: **213** · kesin hatalı: **23** · doğrulayıcıya ulaşılamayan: 4
- Toplam doğrulanmış: 3088 soru · havuzdan çıkarılan kesin hatalı soru–cevap: 248
- Kalıp denetimi: 1515 kalıp izleniyor; karantinada: 7

## Karantinadaki kalıplar (otomatik, 14 gün sonra yeniden denenir)

- `_bkt0_2_onc` — 2026-12-07 tarihinden beri · hata 3/5
- `_bkt1_5_dogru` — 2026-12-09 tarihinden beri · hata 3/5
- `_df_tab_cami_bolum` — 2026-12-08 tarihinden beri · hata 3/5
- `_mf_ac_but_cift` — 2026-12-12 tarihinden beri · hata 3/5
- `_mf_ac_cift` — 2026-12-05 tarihinden beri · hata 5/5
- `_mf_yn_yuzde_roman` — 2026-12-06 tarihinden beri · hata 3/5
- `_tf_gn_halk_oyunu` — 2026-12-12 tarihinden beri · hata 3/5

## Hata oranı yüksek kalıplar (en az 1 kesin hatalı soru)

| Kalıp | Denetlenen | Hatalı | Oran | Şekilli | Örnek |
|---|---|---|---|---|---|
| `_mf_lset_isin` | 5 | 5 | %100 | evet (yalnız rapor) | Bir öğrenci konu tekrarı yapıyor.
Yandaki şekilde I., II. ve III. ile  → I |
| `_mf_lset_dogru` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki problemi çözünüz.
Şekilde I., II. ve III. ile gösterilen çiz → III |
| `_mf_kare` | 1 | 1 | %100 | evet (yalnız rapor) | Verilen şekilde çevresi verilen karenin bir kenarı kaç cm’dir? → 12 |
| `_mf_cember_ad` | 5 | 5 | %100 | evet (yalnız rapor) | Şekildeki O merkezli çemberde gösterilen BC doğru parçasına ne ad veri → Çap |
| `_mf_ac_cift` | 5 | 5 | %100 | hayır | Bir çalışma kâğıdında şu soru vardır.
Ölçüleri 27° ve 63° olan iki açı → Tümler açılardır |
| `_mf6s_bd_fark` | 2 | 2 | %100 | evet (yalnız rapor) | Şekle göre sorulanı bulunuz.
Şekilde altı basamaklı bir doğal sayı bas → 30 300 |
| `_ftr_yuz` | 5 | 5 | %100 | evet (yalnız rapor) | Şekle göre aşağıdaki soruyu cevaplayınız.
Arkadaşı sözünü tutmayınca M → T |
| `_ff_uz_gec_gece` | 5 | 5 | %100 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → R |
| `_ff_tb_atik` | 2 | 2 | %100 | hayır | Tabloda atık, maddesi ve geri dönüşümü ile ilgili dört satır verilmişt → K satırı |
| `_ff_md_tanecik_gaz` | 2 | 2 | %100 | evet (yalnız rapor) | Verilen şekilden yararlanarak soruyu çözünüz.
Şekilde bir maddenin kat → K |
| `_ff_lt_boru_say` | 2 | 2 | %100 | evet (yalnız rapor) | Verilen şekilde verilenleri dikkate alarak sorulanı bulunuz.
Şekilde d → 2 |
| `_ff_el_sembol_isim` | 5 | 5 | %100 | evet (yalnız rapor) | Şekilde bir devre elemanının sembolü K harfiyle gösterilmiştir.
Verile → Açık anahtar |
| `_ff_el_kart_hangi` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki görsele göre soruya cevap veriniz.
Şekilde dört elektrik dev → R |
| `_ff_cd_alan_cok` | 2 | 2 | %100 | evet (yalnız rapor) | Verilen şekilde bir mikroskoptan bakıldığında görülen görüntü verilmiş → Paramesyum |
| `_sf_ss_yol3` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre şu soruyu yanıtlayınız.
Bir maha → S |
| `_mf_vt_pikto_top` | 5 | 4 | %80 | evet (yalnız rapor) | Görselde verilen bilgilere göre soruya cevap veriniz.
Aşağıdaki şekil  → 250 |
| `_mf_od_esit_say` | 5 | 4 | %80 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki şekilde eş parçalar → 2 |
| `_ff_uz_yor_evre` | 5 | 4 | %80 | evet (yalnız rapor) | Şekilde Ay'ın Dünya çevresindeki sekiz konumu harflerle gösterilmiştir → Yeni Ay |
| `_ff_uz_gec_gunduz` | 5 | 4 | %80 | evet (yalnız rapor) | Şekle göre aşağıdaki soruyu cevaplayınız.
Şekilde Dünya'nın Güneş'ten  → S |
| `_ff_uz_gec_gece_yarisi` | 5 | 4 | %80 | evet (yalnız rapor) | Yandaki şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → L |
| `_ff_cv_say` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre soruya cevap veriniz.
Şekilde ev → 1 |
| `_ff_cd_mk_hareket` | 5 | 4 | %80 | evet (yalnız rapor) | Mikroskopla incelenen ve şekilde gösterilen K canlısı, hareketini şeki → Kamçı |
| `_fdn_cami` | 5 | 4 | %80 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak soruyu çözünüz.
Şekilde bir caminin → L |
| `_fdn_cami2` | 4 | 3 | %75 | evet (yalnız rapor) | Aşağıdaki görsele göre sorulanı bulunuz.
Şekilde bir caminin bölümleri → Kubbe |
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
| `_ff_uz_buy_en` | 5 | 3 | %60 | evet (yalnız rapor) | Görselde verilen bilgilere göre soruya cevap veriniz.
Şekilde Güneş, D → T |
| `_ff_lt_kart_say` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekildeki düzenekte lambadan çıkan ışık, kartlardaki deliklerd → 0 |
| `_ff_lt_kart_dur` | 5 | 3 | %60 | evet (yalnız rapor) | Aşağıdaki görselde verilen bilgiler doğrultusunda sorulanı bulunuz.
Şe → M |
| `_ff_kv_etki_cift` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde verilenleri dikkate alarak şu soruyu yanıtlayınız.
Şek → M ve T |
| `_ff_el_sembol_ad` | 5 | 3 | %60 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak sorulanı bulunuz.
Şekilde dört devr → K |
| `_fen_en_konum` | 5 | 3 | %60 | evet (yalnız rapor) | Look at the picture. Where is the ball? → It is in the box. |
| `_df_tab_cami_bolum` | 5 | 3 | %60 | hayır | Tabloda caminin bölümü ve işlevi ile ilgili dört satır verilmiştir.
Bu → M satırı |
| `_bkt1_5_dogru` | 5 | 3 | %60 | hayır | Atatürk'ü Tanımak konusunda verilen bilgilerden hangisi doğrudur? → Doğada çöp bırakmanın zararlar |
