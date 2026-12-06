# Yerel havuz otomatik doğrulama raporu

_2026-12-06_ · bağımsız yapay zekâ ile çözdürme (iki geçiş)

- Bu çalışmada denetlenen: **240** soru · doğrulanan: **229** · kesin hatalı: **11** · doğrulayıcıya ulaşılamayan: 0
- Toplam doğrulanmış: 1115 soru · havuzdan çıkarılan kesin hatalı soru–cevap: 81
- Kalıp denetimi: 541 kalıp izleniyor; karantinada: 2

## Karantinadaki kalıplar (otomatik, 14 gün sonra yeniden denenir)

- `_mf_ac_cift` — 2026-12-05 tarihinden beri · hata 5/5
- `_mf_yn_yuzde_roman` — 2026-12-06 tarihinden beri · hata 3/5

## Hata oranı yüksek kalıplar (en az 1 kesin hatalı soru)

| Kalıp | Denetlenen | Hatalı | Oran | Şekilli | Örnek |
|---|---|---|---|---|---|
| `_mf_ond_buyuk` | 1 | 1 | %100 | hayır | Şu soruyu yanıtlayınız.
Aşağıdaki ondalık gösterimlerden hangisi en bü → 8,4 |
| `_mf_lset_isin` | 5 | 5 | %100 | evet (yalnız rapor) | Bir öğrenci konu tekrarı yapıyor.
Yandaki şekilde I., II. ve III. ile  → I |
| `_mf_lset_dogru` | 5 | 5 | %100 | evet (yalnız rapor) | Aşağıdaki problemi çözünüz.
Şekilde I., II. ve III. ile gösterilen çiz → III |
| `_mf_ac_cift` | 5 | 5 | %100 | hayır | Bir çalışma kâğıdında şu soru vardır.
Ölçüleri 27° ve 63° olan iki açı → Tümler açılardır |
| `_mf_od_esit_say` | 5 | 4 | %80 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Yandaki şekilde eş parçalar → 2 |
| `_ff_cv_say` | 5 | 4 | %80 | evet (yalnız rapor) | Öğretmenin tahtaya çizdiği şekle göre soruya cevap veriniz.
Şekilde ev → 1 |
| `_mf_yn_yuzde_roman` | 5 | 3 | %60 | hayır | Bir öğrenci konu tekrarı yapıyor.
Bu bilgilere göre aşağıdaki yargılar → II ve III |
| `_mf_od_kart_en` | 5 | 3 | %60 | evet (yalnız rapor) | Bir okul yazılısında şu soru yer almıştır.
Verilen şekilde farklı göst → L |
| `_ff_uz_gec_oglen` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde Dünya'nın Güneş'ten ışık alan ve almayan yarısı göster → K |
| `_ff_lt_kart_dur` | 5 | 3 | %60 | evet (yalnız rapor) | Aşağıdaki görselde verilen bilgiler doğrultusunda sorulanı bulunuz.
Şe → M |
| `_ff_kv_etki_cift` | 5 | 3 | %60 | evet (yalnız rapor) | Verilen şekilde verilenleri dikkate alarak şu soruyu yanıtlayınız.
Şek → M ve T |
| `_fen_en_konum` | 5 | 3 | %60 | evet (yalnız rapor) | Look at the picture. Where is the ball? → It is in the box. |
| `_mf_od_onluk` | 2 | 1 | %50 | evet (yalnız rapor) | Görselde 10 eş parçaya bölünmüş bir bütünün taralı kısmı verilmiştir.
 → 0,3 |
| `_bkt0_2_onc` | 2 | 1 | %50 | hayır | I. Uzun eşek, oyuncuların eğilen arkadaşlarının üzerinden atlayarak ge → I ve III |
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
| `_ff_el_kart_degisken` | 5 | 2 | %40 | evet (yalnız rapor) | Yandaki şekilde özdeş pil ve ampullerle kurulmuş dört devrenin şeması  → M ve R |
| `_fdn_vakit` | 5 | 2 | %40 | evet (yalnız rapor) | Verilen şekilden yararlanarak aşağıdaki soruyu cevaplayınız.
Şekilde g → Sabah |
| `_tf_p2_cikarim_sosyal` | 5 | 1 | %20 | hayır | Bu parçadan aşağıdakilerden hangisi çıkarılabilir? → Beyza’nın anlattığı haber yanl |
| `_tf_gn_el_sanati` | 5 | 1 | %20 | hayır | Tabloda el sanatı, malzemesi ve ürünü ile ilgili dört satır verilmişti → K satırı |
| `_tf_gn_bayram` | 5 | 1 | %20 | hayır | Tabloda dört davranış verilmiştir.
Aşağıdakilerden hangisi bayram gele → M satırı |
| `_mf_prob_zar` | 5 | 1 | %20 | hayır | Hilesiz bir zar atılıyor. Üst yüze gelen sayının 6’nın çarpanı olma ol → 2/3 |
| `_mf_ntri` | 5 | 1 | %20 | evet (yalnız rapor) | Şekildeki ABC üçgeni, kenarlarına paralel doğru parçalarıyla 9 eş küçü → 13 |
| `_mf_ks_topla` | 5 | 1 | %20 | evet (yalnız rapor) | Öğretmen, öğrencilerden aşağıdakini çözmelerini istiyor.
Şekilde aynı  → 6/8 |
| `_mf_aci_yarim` | 5 | 1 | %20 | hayır | Bir deneme sınavında şu soru sorulmuştur.
Ölçüsü bir doğru açının yarı → 90° |
| `_ff_shift` | 5 | 1 | %20 | hayır | Ay'ın yeni ay evresinden 3 hafta önce gözlemlenen evre aşağıdakilerden → İlk dördün |
| `_ff_dh_tab_sinif` | 5 | 1 | %20 | hayır | Tabloyu dikkatle inceleyerek soruyu çözünüz.
Tabloda destek ve hareket → P ve T |
| `_ff_cd_mik_gorev` | 5 | 1 | %20 | evet (yalnız rapor) | Yandaki şekilde bir mikroskobun bazı kısımları harflerle gösterilmişti → İncelenecek örneğin (lamın) üz |
| `_ff_cd_kart_say` | 5 | 1 | %20 | evet (yalnız rapor) | Yandaki şekilde harflerle gösterilen canlılardan kaç tanesi hayvan gru → 2 |
| `_fdn_poz` | 5 | 1 | %20 | evet (yalnız rapor) | Şekilde verilenleri dikkate alarak soruya cevap veriniz.
Şekilde namaz → N |
| `_df_yn_rekat_tablo` | 5 | 1 | %20 | hayır | Tabloya göre aşağıdaki yargılardan hangileri doğrudur? → Yalnız II |
| `_bks4_0_onc` | 5 | 1 | %20 | hayır | I. Buğday ekmek ve hayvancılık bankacılık faaliyetidir.
II. Oyun konso → II ve III |
| `_bks3_0_onc` | 5 | 1 | %20 | hayır | I. Etkin vatandaş sorun yaşadığında yasal yollarla haklarını arar.
II. → Yalnız I |
| `_bkf6_0_onc` | 5 | 1 | %20 | hayır | I. Gözlem sırasında cam malzemeler dikkatli kullanılmalıdır.
II. Çam b → I ve II |
| `_bkf3_2_onc` | 5 | 1 | %20 | hayır | I. Maddeler, parçalara ayrılamayan sürekli bir bütündür ve tanecik içe → Yalnız II |
| `_bke2_4_tek` | 5 | 1 | %20 | hayır | You are a student, ___? → aren’t you |
