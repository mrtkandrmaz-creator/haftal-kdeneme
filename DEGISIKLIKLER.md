# Denemematik — Son Dönem İyileştirmeler (5. sınıf odaklı)

Bu belge, son günlerde yapılan tüm iyileştirmeleri özetler. Matematik ve Fen Bilimleri ayrı başlıklar altında, genel (tüm dersler) iyileştirmeler en başta.

## Tüm dersler
- **Kazanım dağılımı dengelendi.** Sınavda tek bir kazanıma yığılma azaltıldı; seçilen ünitelerin kazanımları dengeli kapsanıyor. Din Kültürü'ndeki tekrarlar giderildi.
- **Sınav sayısı garantisi korundu.** Seçilen soru sayısı her zaman üretiliyor.
- **Tekrar önleme.** Ardışık sınavlarda aynı ya da benzer soru çıkmaması için kalıp/kök takibi var.
- **"Hatalı" işaretlenen soru bir daha gelmiyor.** Hatalı bildirilen sorular (ve bilgi bankası maddeleri) kalıcı olarak engelleniyor. Kenar çubuğunda bildirilen sorular listesi ve öz-denetim var.
- **Bilgi bankası (5. sınıf Fen, Sosyal, Türkçe, İngilizce, Din).** Her kazanım için ayrı bilgi–soru üreten kalıplar (tek doğru, doğru ifade, I–II–III öncüllü). Yaklaşık 270 ek bilgi eklendi.
- **Bilgi bankası doğrulaması.** Butonla ve gece çalışan `tools/verify_bank.py` ile bankadaki bilgiler yapay zekâyla taranıyor; şüpheli maddeler ayrılıyor.
- **Gece havuz üretimi.** GitHub Actions ile havuz, şablon ve banka doğrulaması otomatik çalışıyor.
- **Soru kökü çeşitliliği.** Tek kalıplı sorulara birden çok ifade biçimi eklendi (Matematik, Fen ve Sosyal Bilgiler'in dar kalıpları). Anlam ve metindeki değerler değişmiyor.
- **Metin–görsel–şık uyumu** kuralı korunuyor: metinde verilen her değer (açı, uzunluk, dinamometre vb.) görselde de yazılı.

## Matematik (5. sınıf)
- **Kazanım kodu eşlemesi (MAT.5.x).** Kalıpların kazanımlara eşlenmesi tamamlandı; eksik sanılan MAT.5.4.3 kalıplarının sadece eşlenmemiş olduğu düzeltildi.
- **Yeni istatistik kalıpları.** Tablo/sütun grafiği yorumu, çetele, veriye dayalı karar ve benzeri temalar; yorum cümlelerinin dil bilgisi düzeltildi.
- **Tek kalıplı kazanımlara yeni kalıplar:**
  - MAT.5.2.1: dağılma/değişme/ters işlem ve eşitliğin korunumu
  - MAT.5.2.2: gerçek yaşam problemlerinde işlem önceliği
  - MAT.5.4.4: şekilli dikdörtgen problemleri (çit, halı, alan–çevre)
  - MAT.5.1.4: şişelerle kesir karşılaştırma
- **Mevcut kalıplara yeni soru türleri:**
  - Doğru–ışın–doğru parçası: özellik cümleleriyle ve "değildir" biçimiyle soru
  - Çevre/alan sayma: alan verilen dikdörtgen sayısı, en büyük/en küçük alan
  - Kartlarla sayı: en küçük ve ikinci en büyük
  - Tahmin: toplama tahmini
  - Yüzde hesabı: altı farklı senaryo
- **Soru kökü çeşitlemesi** yaklaşık 45 kalıba (açı, EBOB–EKOK, örüntü, kesir sıralama, yüzde, çevre vb.) eklendi; "15'dir" gibi ek hatası giderildi.
- **Kalite kuralları.** Negatif şıklar reddediliyor; geometri sorularında şekil zorunlu; yinelenen şıklar reddediliyor.
- **Matematik havuzunun genişletilmesi (2026-11-22).** 5. sınıf Matematik'te 370 ailenin 268'i sabit soru kökü yüzünden yalnızca 1–6 soru üretiyordu (toplam 609). Bu ailelere 16 yansız açılış cümlesi eklendi (ör. "Aşağıdaki soruyu dikkatle okuyunuz."). Sınav kurulurken aynı kalıptan en çok 2 soru alındığı için havuz büyüdü ama sınavda benzer soru artmadı. Matematik 5. sınıf havuzu 2940 → yaklaşık 8000 soru; Çevre ve Alan (MAT.5.4.x) yaklaşık 40 → 260–330, MAT.5.5.2 27 → 220.
- **MAT.5.2.4 aritmetik işlem algoritmaları:** 5 yeni aile: basamaklı toplama ve çıkarmada silinen rakamlar (A, B; tek çözüm doğrulamalı, tablo görselli), çarpmada kısmi çarpımlar tablosu, bölme algoritması (bölünen = bölen × bölüm + kalan, en büyük kalan), çok adımlı işlemler. MAT.5.2.4: 30 → yaklaşık 120 soru.
- **Düzeltilen hata:** Matematik tablolu sorulara Fen'e özgü "Deney tablosuna göre" ifadesi karışıyordu; artık yalnızca fen derslerinde kullanılıyor. Konu denetiminde "algoritma" ünitesinde rakam/basamak sözcükleri konu dışı sayılmıyor.
- **Konu sızıntısı taraması (2026-11-21).** Her Matematik ünitesi için canlı üretimde hangi kalıpların çıktığı tarandı. Kazanım kodu seçildiğinde (MAT.5.x.y) artık başka kazanıma ait kalıplar anahtar sözcükle (basamak, işlem, problem) sızmıyor; ör. Cebirsel Düşünme'de dört işlem, Dört İşlem'de basamak değeri, Veri Toplama'da denklem/örüntü soruları geliyordu. Kodsuz 30 kadar kalıba kazanım kodu verildi (MAT.5.1.1, 5.1.2, 5.2.2). Tarama sonucu: kodlu sızıntı 0. Matematik 5. sınıf havuzu 2940 soru.
- **Altı basamaklı sayılar / MAT.5.1.1 (2026-11-21).** Bu konu seçilince başka konudan soru geliyordu: arı kanadı (dört işlem) problemi "basamak" sözcüğüyle içeri sızıyordu, kapatıldı. Mevcut basamak aileleri 6–8 basamağa dağılıyordu; artık ağırlıklı olarak altı basamaklı. 13 yeni görselli/şekilli aile eklendi: sayı doğrusunda okunuş, toplam/fark, iki sayı arası, en yakın yüz bine/on bine yuvarlama; sayı örüntüsü tablosu; tablodan sıralama (nüfus, stadyum, ziyaretçi); basamak tablosunda basamak değerleri toplamı/farkı; I–II–III öncüllü; okunuş–yazılış; çözümlemede boşluk; en küçük/en büyük altı basamaklı, bir önceki/sonraki sayı. Sayı doğrusu etiketleri 100 000 biçiminde (binlik boşluklu). MAT.5.1.1 havuzu 238 → 591 soru (Matematik 5. sınıf toplam 2963).
- **Maarif uyumu (2026-11-21).** Kitap/program karşılaştırmasında MAT.5.6 (olasılık) için hiç soru yoktu, MAT.5.2.x en fazla 7 soruyla zayıftı. İki yeni ünite eklendi ve 13 yeni soru ailesi yazıldı:
  - **Veriden Olasılığa (MAT.5.6.1-2):** olasılık çizgisi (imkânsız–kesin), çark, torba, tablo ve aralık soruları; iki yeni görsel (`prob`: renkli çark/torba/olasılık çizgisi, `orun`: birim kareli şekil örüntüsü). Metindeki sayılar görselde yazılı.
  - **İşlemlerle Cebirsel Düşünme (MAT.5.2.1-4):** şekil ve sayı örüntüleri (tablolu), terazi ile eşitliğin korunumu, kayıp sayı, değişme/birleşme/dağılma, parantezli işlem önceliği, para üstü ifadesi, algoritmalar.
  - Konu denetimi: şekil örüntüleri "birim kare" dediği için yanlışlıkla geometri sanılıyordu; cebir konusunda bu artık serbest.
  - Matematik 5. sınıf havuzu 1324 → 2009 soru; MAT.5.6.1: 45, MAT.5.6.2: 79, MAT.5.2.1–4: 49/32/32/16. run_checks 12/12.

## Fen Bilimleri (5. sınıf)
- **MEB 2018 programına geçiş (7 ünite):** Güneş, Dünya ve Ay · Canlılar Dünyası · Kuvvetin Ölçülmesi ve Sürtünme · Madde ve Değişim · Işığın Yayılması · İnsan ve Çevre · Elektrik Devre Elemanları.
- **Yeni ünite "Canlılar Dünyası"** (sınıflandırma, mikroskobik canlılar, şapkalı mantarlar, mikroskop gözlemi, bitki–hayvan gruplama).
- **Kapsam dışı konular çıkarıldı:** hücre, besin zinciri, Ay–Güneş tutulması (7. sınıf), afet soruları (Sosyal Bilgiler). (Destek ve hareket sistemi artık ayrı ünite, aşağıya bakınız.)
- **Yaklaşık 60 yeni bilgi** eklendi; her kazanım için daha fazla soru çeşidi.
- **Ünite sınıflayıcı düzeltmesi:** "doğrudur/ünite/bilgi" gibi genel sözcükler artık yanlış üniteye atamaya yol açmıyor.
- **Soru kökü çeşitlemesi:** Ay'ın evreleri, yay uzaması, ağırlık, sürtünme tablosu, geri dönüşüm vb. kalıplara yeni ifadeler.
- **Canlılar Dünyası görsel genişletmesi (2026-11-21).** MEB kitap görselleri birebir kopyalanmadı; özgün, ders kitabı tarzı çizimler eklendi: ayçiçeği, kaktüs, buğday, salyangoz, arı, örümcek, kaplumbağa, yılan; 6 yeni şekilli soru ailesi.
- **Tüm Fen ünitelerinde şekilli soru artışı.** Sabit soru kökleri yüzünden 100'e yakın şekilli aile havuzda 1–3 soruda kalıyordu; açılış cümleleriyle çeşitlendirildi. Ortak soru kökü listesindeki bozuk ifadeler ("…inceleyen bir öğrenci şu soruyu yanıtlayınız") düzeltildi; tablolu sorularda "Tabloya göre" gibi ifadeler kullanılıyor.
- **MEB soru tarzları eklendi:** gerekçeli doğru/yanlış ("Doğru; çünkü…"), ışığın doğrusal yayılması için borulu ağaç çizimi (3 aile), Ay evresi sıralama ve hafta hesabı, ısı iletimi tablosu (mumun erime süresi), ampul parlaklığı hipotezi ve değişken kontrolü tablosu.
- **Maarif uyumu (2026-11-21).** Güncel MEB (Maarif) programındaki "Canlıların Yapısına Yolculuk" ünitesine karşılık **"Destek ve Hareket Sistemi"** ünitesi eklendi (14 aile, yaklaşık 196 soru): iskelet çizimi (harfli kemik/eklem), kemik–eklem–kas tablosu, görevler, sağlık davranışları, öncüllü ve gerekçeli sorular. Ünite kartlarında her Fen ünitesinin Maarif adı da gösteriliyor (ör. Işığın Yayılması • Maarif: Işığın Dünyası).
- Fen 5. sınıf havuzu yaklaşık 3270 soru; run_checks 12/12.

## TÜBİTAK ve Olimpiyat (yeni, 2026-11-21)
- Ana sayfada **Araçlar** bölümüne ve kenar çubuğuna **"🏆 TÜBİTAK ve Olimpiyat"** kartı eklendi. Akış: kart → sınıf seçimi (4–8, LGS) → sınıfa uygun olimpiyat/yarışma listesi → ayrıntı sayfası.
- Liste TÜBİTAK'ın resmî sayfalarına göre: 5–8. sınıf için Ulusal Ortaokul Bilim Olimpiyatı (Matematik, Bilgisayar) ve 2204-B Ortaokul Araştırma Projeleri Yarışması; 8. sınıf ve LGS için ayrıca Ulusal Bilim Olimpiyatları (Fizik, Kimya, Biyoloji, Astronomi-Astrofizik, Coğrafya). 4. sınıfta başvuru olmadığı için hazırlık mesajı gösterilir.
- Ayrıntı sayfası: program/aşamalar, hazırlık konuları, resmî TÜBİTAK bağlantısı ve (proje dışındakiler için) Yeni Nesil Soru Bankası ile antrenman düğmesi. Gerçek olimpiyat soruları değildir.
- Sınırlar: tarih ve kurallar her yıl değişir (ekranda uyarı var); başvuru koşullarının bir kısmı 2018 duyurusundan alındı. Ortaokul 2204-B'de sınıf aralığı sayfada açık yazmadığı için "ortaokul öğrencileri" denildi.

- **TÜBİTAK müfredatı (2026-11-21).** Olimpiyat ayrıntı sayfasına "📚 Müfredat" bölümü eklendi: Matematik/Bilgisayar için 5. sınıftan seçilen sınıfa kadar her sınıfın Maarif ünite ve kazanımları (sekmeli); 8. sınıf Fizik/Kimya/Biyoloji/Astronomi için Fen Bilimleri üniteleri, ilgili olanlar 🎯 ile işaretli; Coğrafya için 7. sınıf Sosyal Bilgiler. TÜBİTAK'ın kendi resmî konu listesi doğrulanamadı; ekranda bu belirtiliyor.

## Zihinden Matematik (yeni, 2026-11-22)
- Sol panele ve ana sayfa **Araçlar** bölümüne **"🧮 Zihinden Matematik"** eklendi. Yapay zekâ gerekmez; sorular kodla üretilir, cevaplar kodla doğrulanır (45 000 üretilmiş sorunun cevabı bağımsız hesapla kontrol edildi, hata 0).
- Ekran: sınıf düzeyi (4–8), zorluk (Kolay/Orta/Zor), tür (10/20/30 soru ya da 60 saniye) ve sınıfa göre açılan 15 antrenman türü + Karma: Hızlı Toplama, Hızlı Çıkarma, Çarpım Tablosu, Kısa Yol Çarpma (×5, ×9, ×11, ×25, ×99), Bölme ve Kalan, Tamamlama, Eksik Sayıyı Bul, İşlem Önceliği, 10-100-1000 ile Çarpma/Bölme, Ondalık Toplama-Çıkarma, Yüzde Zihinden, Kesir Zihinden, Kare ve Küp, EBOB-EKOK, Üslü Sayı ve Karekök.
- Oyun akışı: cevabı yaz + Enter; her soruda doğru/yanlış ve süre; bitişte doğruluk, ortalama süre, yanlışlar için kısa yol ipucu, en yavaş çözülenler; tür başına kişisel rekor profilde saklanır (60 sn modunda en çok doğru, soru modunda %90+ doğrulukla en düşük sn/soru).
- **Günlük hedef ve seri (2026-11-22):** menünün başında günlük hedef paneli (3/5/10/15/20 dk, varsayılan 5), bugünkü süre ve soru sayısı, 🔥 seri (üst üste hedef tamamlanan gün; bugün henüz bitmediyse dünden sayılır), son 7 gün çizelgesi (🟩 hedef tamam, 🟨 çalıştın). Her tur bitince süre/soru/doğru profile eklenir (son 90 gün saklanır); sonuç ekranında hedefe kalan süre gösterilir.
- **Zihinden Matematik 2 (2026-11-22):** (1) **Otomatik zorluk:** üst üste 3 hızlı ve doğru cevapta seviye yükselir, 2 üst üste hatada düşer; bitişte ulaşılan seviye gösterilir. (2) **Zayıf Yönlerimi Çalış:** tür başına doğruluk ve hız profilde tutulur; en zorlanılan 3 tür için ayrı antrenman kartı ve "Türlere göre durumun" listesi. (3) **Kısa Yol Dersleri:** 14 teknik (yuvarla-telafi, ×5/×9/×11/×25/×99, dağılma, tamamlama, yüzde, kesir, 5 ile biten kare, bölmeyi parçalama, virgül kaydırma) adım adım ve örnekli; her dersin altında o türde 20 soruluk antrenman düğmesi. Ders örneklerinin hepsi hesapla doğrulandı.
- Sınır: Enter ile gönderimde kutuya otomatik odak tarayıcıya bağlıdır; çalışmazsa kutuya tıklamak gerekir. Sayaç canlı akmaz, her cevaptan sonra güncellenir (Streamlit sınırı).

## Kararlılık ve profil silme (2026-11-21)
- **Profil silme:** Giriş ekranında profil seçilince ve kenar çubuğunda (giriş yapılmış profil için) "🗑️ Bu profili sil" bölümü eklendi. PIN varsa PIN, ayrıca profil adını yazarak onay istenir. Profilin yerel verisi ve GitHub yedeği (data/profiles/<id>) silinir; yeniden başlatmada geri gelmez. Misafir profil etkilenmez.
- **Takılma nedenleri ve düzeltmeler:**
  - Günlük banka denetimi tüm denetim boyunca banka kilidini tutuyordu; sınav hazırlayan ana iş parçacığı bu sürede bekliyordu. Denetim kilit dışında yapılıyor, kilit yalnızca silme anında kısa alınıyor; arayüze yer bırakmak için küçük bekleme var.
  - Dosya kaydı aynı geçici dosyayı kullanıyordu; aynı anda iki yazıcı olunca "dosya yok" hatası ("Beklenmeyen sorun") çıkabiliyordu. Her yazıcıya ayrı geçici dosya + kısa kilit.
  - Yeniden başlatma sonrası ilk açılışta GitHub yedeği tek tek (sıralı) indiriliyordu; artık paralel, profiles.json önce, toplam 40 sn sınırlı.
  - MEB müfredat otomatik çekimi (PDF indirme/ayrıştırma) arka planda sunucuyu yavaşlatıyordu; varsayılan KAPALI. Gerekirse secrets'a `meb_live_auto = true` ya da ortam değişkeni `MEB_LIVE_AUTO=1` ile açılır. 5. sınıf ve Matematik zaten yerleşik Maarif listesini kullanıyor.
  - Sınav ekranındayken arka plan banka denetimi ve günlük doldurma başlatılmıyor.
- Not: gerçek Streamlit bu ortamda çalıştırılamadığı için yük altında canlı ölçüm yapılmadı; nedenler kod incelemesi ve eşzamanlılık testiyle bulundu.

## TÜBİTAK ve Olimpiyat — Olimpiyat tarzı antrenman (2026-11-22)
- Matematik ve Bilgisayar olimpiyatı sayfalarına **"🧩 Olimpiyat tarzı antrenman (10 soru)"** düğmesi eklendi (4. sınıf ekranında da var).
- 17 kodla üretilen soru türü: sayı/şekil örüntüsü, yalancı–doğrucu mantığı (tek çözümlü), rakam bulmacaları, kare sayma, tokalaşma, gün döngüsü, çarpma ilkesi, yaş, ortalama, sihirli kare (tablolu), kibrit örüntüsü, sayfa numarası, güvercin yuvası, kalan problemi, boy sıralaması, makine (tersten işlem), ikilik sistem.
- Her sorunun cevabı hesapla bulunur; testlerde bağımsız olarak yeniden doğrulandı (0 hata). 5 şık, tekil; sınıfa göre tür/zorluk seçilir.
- Soru sonrası açıklama, sonuçta tür bazlı skor, yanlışların çözümü ve en iyi skor kaydı var.
- Sorular özgündür; gerçek Kanguru/olimpiyat soruları değildir.

## Diğer derslerde havuz genişletmesi (2026-11-22)
- Matematik'teki gibi diğer 5. sınıf dersleri de dar ayarla (aile başına az soru) üretilmişti. Havuz, aile başına 30 soru ve ünite sınırı kaldırılarak yeniden üretildi: Fen 3272 → 5324, Sosyal Bilgiler 871 → 1747, Türkçe 900 → 2643, Din Kültürü 750 → 1660, İngilizce 933 → 1197.
- Kontroller: tüm sorularda doğru cevap şıklar arasında, şıklar tekil, aynı soru metni yok; run_checks 12/12. Sınav kurulurken aynı kalıptan en çok 2 soru alındığı için sınavda benzerlik artmaz.
- Sınır: Matematik'ten farklı olarak bu derslerde birçok ailenin içeriği sabit (aile başına 1–6 farklı soru). Soru kökü başına açılış cümlesi eklemek aynı soruyu farklı görünüme sokacağı için yapılmadı; daha fazla çeşit için yeni içerik (bilgi/kazanım) eklemek gerekir.

## Takılma izleme (2026-11-22)
- Adres sonuna `?admin=1` eklenince kenar çubuğunda **"⏱️ Yavaş adımlar (bu oturum)"** bölümü görünür: adım başına kaç kez çalıştığı, ortalama ve en uzun süre; son hatalar.
- Ölçülen adımlar: sınav üretimi (`generate_mc`, `generate_oyss`), dosya kaydı/okuma (`_save`, `_load`), GitHub yedeğini ilk indirme (`gh_pull_once`), sayfa çizimi (0,5 sn'den uzunsa) ve sayfa çökmeleri. 0,15 sn altı işlemler kaydedilmez (kayıt şişmez).
- Kayıtlar bellekte tutulur (son 400); sunucu yeniden başlayınca sıfırlanır. Normal kullanıcıya görünmez, belirgin bir yük getirmez.
- Kullanım: takılma olduğunda `?admin=1` ile açıp sürenin hangi adımda biriktiğine bakın; sonucu bana iletirseniz nedeni hedefleyerek çözerim.

## Diğer derslerin Maarif karşılaştırması (2026-11-22)
- **Din Kültürü ve Sosyal Bilgiler:** resmî Maarif programıyla (tymm.meb.gov.tr) karşılaştırıldı; ünite adları, sayıları ve kazanımlar uyumlu, eksik bulunmadı.
- **İngilizce ve Türkçe:** tema/ünite düzeyinde uyumlu; kazanım kodu düzeyinde tam liste resmî sayfalardan alınamadığı için kesin doğrulanamadı.
- **Fen Bilimleri'nde eksik bulundu:** Maarif "Canlıların Yapısına Yolculuk" ünitesi hücreyi de kapsıyor (FB.5.3.1 bitki–hayvan hücresi, FB.5.3.2 hücre–doku–organ–sistem–organizma); uygulamada yalnızca Destek ve Hareket vardı.
- **Yeni ünite "Hücre ve Yapı Düzeyleri"** (Maarif adı: Canlıların Yapısına Yolculuk): özgün hücre çizimi (bitki/hayvan, harfli yapılar), 7 soru ailesi (yapı adı, görev, bitki mi hayvan mı, bitki–hayvan yapı tablosu, yapı düzeyi tablosu, öncüllü, gerekçeli doğru/yanlış); ünite havuzu 136 soru (96'sı şekilli). Fen 5. sınıf havuzu 5455 soru.
- **Hücre ünitesi genişletmesi (2026-11-22):** 136 → 371 soru (229'u şekilli/tablolu), 16 aile. Yeni türler: harften yapı bulma, hayvan hücresinde bulunmayan yapı, bitki hücresi modeli (malzeme–yapı tablosu), organ–sistem tablosu ve organdan sisteme/sistemden organa, doku–görev, yapı–görev eşleştirme (doğru/yanlış), ikinci öncüllü set, ikinci gerekçeli doğru/yanlış seti. Yapı adı/görev sorularına koful eklendi. Her soruda metindeki harf/değerler çizim veya tabloda yazılı; cevap hiçbir yerde açıkça görünmüyor. Soru girişleri 24 farklı cümleyle çeşitlendi (aynı soru farklı görünmesin diye içerik de değişiyor: farklı yapı, harf, malzeme, organ).
- **Yeni ek ünite "Hücre Organelleri (Ek)" (2026-11-22):** mitokondri, endoplazmik retikulum, Golgi aygıtı, lizozom, ribozom, çekirdek, kloroplast, koful, hücre duvarı. Müfredatın dışında/ileri düzey olduğu için ayrı ve "(Ek)" işaretli ünite; öğretmen isterse seçer. Yeni özgün çizim: organelleri harfli hayvan ve bitki hücresi. 13 aile, 335 soru (yaklaşık 215'i şekilli/tablolu): organel adı, harften organel bulma, görev, hayvan hücresinde bulunmayan organel, bitki mi hayvan mı, fabrika benzetmesi (iki yönlü tablo), yapı–görev eşleştirme, mitokondri sayısı tablosundan enerji ihtiyacı, bitki–hayvan yapı tablosu, protein yolu (ribozom → ER → Golgi), öncüllü, gerekçeli doğru/yanlış.
- **Canlılar Dünyası genişletmesi (mantarlar ve mikroskobik canlılar):** 3 yeni çizim türü (mikroskop görüş alanında bakteri çeşitleri — kok/basil/spiral, tomurcuklanan maya hücreleri, ekmek üzerinde küf: hif ve spor kesesi) ve 12 yeni aile: bakteri biçimini adlandırma, çizimde sayma (metindeki sayı çizimle uyumlu), en çok bulunan biçim, maya sayma/tanıma, küf kısımları, mikroskop büyütme hesabı (tablolu: oküler × objektif), objektife göre görüntü, canlı–özellik tablosu, hijyen kuralları (öncüllü), gerekçeli doğru/yanlış.
- Test sırasında rastgele kırılan `_ff6_yanki` (6. sınıf yankı) ailesinin şık havuzu genişletildi.
- Fen 5. sınıf havuzu 6246 soru.
- Koful bilinçli olarak "yalnızca bitkide var" sorularında kullanılmadı (hayvan hücresinde de küçük kofullar olabilir).

## Bilinen sınırlar
- Gerçek Streamlit ve yapay zekâ bağlantısı bu ortamda denenmedi.
- Bilgi bankasındaki maddeleri ben yazdım; bir öğretmen gözden geçirmeli (özellikle Din Kültürü dua/sure anlamları ve yeni Fen gerekçeli ifadeleri).
- Fen kazanım cümleleri MEB PDF'inin özetinden yazıldı; birebir alıntı değil. Maarif ilk dönem kazanım metinlerinin tamamına ulaşılamadı; Destek ve Hareket ünitesi ikinci dönem sınav dağılımındaki kazanımlara göre kuruldu.
- Matematik Maarif karşılaştırması kazanım kodlarına (MAT.5.x) göre yapıldı; ders kitabının kendi soruları birebir alınmadı, aynı tarzda özgün sorular üretildi.
- Altıncı sınıf ve üzeri için Fen 2018 dönüşümü yapılmadı.

## Profil senkron düzeltmesi + Yaprak Test sayıları
- Silinen profil `deleted_profiles.json` ile işaretlenir; yedekten geri gelmez, dosyaları indirilmez.
- Profil oluşturma/silme anında GitHub'a yazılır (`gh_flush`), zamanlayıcıya ve çalışan eşitlemeye bağlı değil; eşzamanlı yedekler kilitle sıraya girer.
- Yaprak Test soru sayısı: 5 / 10 / 20 / 25 (varsayılan 10).

## Havuz üst sınırı (2026-11-22)
- Üretici varsayılanı ünite başına 80 → 3000, aile başına 14 → 30. Gece iş akışı (`yerel_havuz.yml`) 80 ile çalışıp havuzu küçültüyordu; 3000/30 yapıldı.
- Fen 6246 → 6305, Matematik 8143 → 8297 (1000 sınırına dayanan üniteler serbest kaldı). Toplam 21 849 soru; hatalı/yinelenen 0.
- Daha fazla soru için yeni kalıp/bilgi gerekir: kalan sınır ailelerin farklı soru kökü sayısı.

## Din Kültürü şekilli/tablolu soru artışı (2026-11-22)
- 13 yeni şekilli aile: Allah'ın güzel isimleri (durum cümlesi, anlam, farklı grup), Kur'an (sure ayet sayıları tablosu, kavramlar: ayet/sure/cüz/mushaf, sure açıklamaları), Namaz (vakitten sonraki namaz, duruş tarifi, farz rekât tablosu), Peygamberler (kıssa ters soru, ilahî kitaplar), Cami (bölümler + şadırvan, cami–il).
- Havuz kurucusunda şekilli sorular için yineleme anahtarı değişti: açılış cümlesi ve harf/rakam farkı soruyu "farklı" saymıyor, içerik (şekildeki sözcükler, sorulan öge, cevap) farklıysa farklı sayılıyor. Aile başına üst sınır 30 → 60 (deneme 250).
- Din havuzu 1660 → 2828; şekilli/tablolu soru 293 (%18) → 813 (%29). Hatalı/yinelenen 0; run_checks 12/12.
- Bazı ailelerde (ör. dört vakit, dört kavram) içerik gerçekten 4 farklı soruyla sınırlı; fazlası için yeni bilgi gerekir.

## 7/8. sınıf deneme havuzu ve LGS (2026-11-22)
- Havuz kurucusu 7 ve 8. sınıf için çalışıyor: pool/7/matematik.json (9 soru), pool/8/matematik.json (13 soru). Doğrulandı (cevap şıklarda, şıklar tekil, yineleme yok). Soru az: bu sınıflar için soru kalıbı çok az; havuzu büyütmek için önce kalıp yazılmalı.
- LGS hatası: LGS Hazırlık seçilince hazır havuz `pool/lgs/` klasöründe aranıyordu (yok), yani LGS'de hazır havuz hiç kullanılmıyordu. Artık LGS = 8. sınıf havuzu (`pool/8/`).

## İngilizce şekilli genişletme (2026-11-23)
- Neighbourhood/Nature/Universe üniteleri için 10 yeni şekilli aile: evler, eğlence yerleri, kroki (above/below), bina yüksekliği grafiği, hayvan türleri, habitatlar, hayvan hızı grafiği, mevsimler, gezegenler, kıtalar.
- Havuz kurucusunda yineleme anahtarı tüm şekilli sorulara genişletildi (açılış cümlesi, harf ve grafikte soruyla ilgisiz çubuklar soruyu farklı saymaz).
- İngilizce havuzu 1197 → 2583 soru (şekilli ~1590); hatalı/yinelenen 0; run_checks 12/12.

## Matematik 5 · MAT.5.1.1 Maarif karşılaştırması ve genişletme (2026-11-23)
- Resmî Maarif programı (tymm.meb.gov.tr) MAT.5.1.1: "Altı basamaklı sayıları okuma ve yazmayı çok basamaklı sayılara genelleyebilme". Kapsam: bölük kavramı ve okunuşla ilişkisi, en çok 12 basamaklı sayılar, ara basamakta/bölükte 0 bulunan sayıların (3 000 000, 3 241 123, 3 000 085) okunuş-yazılış karşılaştırması, basamak değeri ve büyüklük karşılaştırma, bağlamlar (nüfus, enerji, bütçe).
- Eksik bulunanlar: 9'dan fazla basamak yoktu (milyar bölüğü yok), bölük kavramına özel soru neredeyse yoktu, sıfır içeren bölük karşılaştırması ve genelleme önermeleri yoktu.
- 10 yeni aile: bölük tablosundan okunuş (8–12 basamak), okunuştan yazılış, bölük sayısı, işaretli rakamın bölüğü, 12 basamağa kadar basamak değeri, sıfırlı sayı kartları (tablo), en büyük/küçük sayı (tablo), bağlam tablosu (elektrik, ziyaretçi, bütçe), I–II–III önermeler, hesap makinesi (9 999 + 1). Basamak tablosu milyar bölüğüne kadar çiziliyor.
- MAT.5.1.1 havuzu 1178 → 2712; Matematik 5. sınıf toplam 17 794 (aile başına 60 sınırıyla yeniden kuruldu; dosya ≈14 MB). Hatalı/yinelenen 0; run_checks 12/12.
- Sınır: "sayı doğrusu" ve "yuvarlama" bu çıktıda resmî metinde açıkça yok; mevcut aileler zaten var, değiştirilmedi.
- (2026-11-23, devam) 8 yeni biçim daha: yanlış/doğru ifade seçimi, "kaç sıfır kullanılır", gizli rakam (?) tablosu, bölük tablosundan sayı oluşturma, bölüklü çözümleme (430 × 1 000 000 + …), iki öğrencinin okunuşunu karşılaştırma, n basamaklı en büyük/küçük sayı, üç sayıyı harfle sıralama. Sorular 4–5 farklı kök cümlesiyle çeşitlendi. MAT.5.1.1 havuzu 2963, Matematik 5 toplam 18 049; hatalı/yinelenen 0.

## Az soru üreten aileler (2026-11-23)
- Neden: havuz kurucusu yinelenen soruyu soru metninin ilk 70 karakterine bakarak eliyordu; kök cümlesi aynı olan ama içeriği (şekildeki sözcükler, öncüller, cevap) farklı sorular yok sayılıyordu. Ör. `_df_yn_r_allah` 252 farklı soru üretiyor, havuzda 1 vardı.
- Çözüm (tools/build_local_pool.py): şekilli sorularda şekil içeriğine, metinli/öncüllü sorularda öncül metnine ve cevaba bakan yineleme anahtarı; aynı kalıptan en çok 3 sınırı da öncül metnini hesaba katıyor.
- 5. sınıf havuzu yeniden kuruldu (hepsinde hatalı/yinelenen 0, run_checks 12/12): Fen 6305 → 15 234, Türkçe 2643 → 5327, Sosyal 1747 → 3702, İngilizce 1197 → 3055, Din 1660 → 2965, Matematik 18 049. Toplam ≈ 48 000 soru, pool klasörü ≈ 45 MB (Fen ve Matematik ≈ 15 MB'er; yüklenmesi 0,3 sn).
- Hâlâ az soru üretenler gerçekten içerik sınırlı: ör. dört terim/dört vakit/dört kavram kartı (4 farklı soru), tek bilgiye dayalı kalıplar. Bunlar için yeni bilgi/kalıp yazmak gerekir.

## İngilizce bilgi bankası genişletmesi (2026-11-23)
- Neighbourhood, Nature, Universe ünitelerine 48 yeni bilgi maddesi (kazanım başına 3: eğlence yerleri, ev türleri, karşılaştırma, ’s, there is/are; hayvan türleri, vahşi hayvanlar, yaşam alanları, can, must, üstünlük/karşılaştırma; gezegenler, kıtalar, iklim, mevsimler, tatil, be going to). Her madde tek doğru, doğru ifade ve öncüllü kalıplara dönüşüyor.
- Havuz 3055 → 3087; bu ünitelerde bilgi tabanlı aile sayısı 29→39, 13→23, 10→20. Artış küçük: bilgi tabanlı kalıplar her madde için yalnız birkaç soru üretiyor.
- Hata düzeltildi (yayına çıkmadı): ek maddeler bilgi–kazanım hizasını bozup bilgi tabanlı ailelerin tamamını devre dışı bırakıyordu; maddeler ek bilgi listesi (`_FACT_EXTRA`) üzerinden eklenerek giderildi.

## Temizlik (2026-11-24)
- Hiçbir yerden çağrılmayan 41 işlev/sabit (266 satır) kaldırıldı (ör. kullanılmayan şekil çizicileri, eski banka yardımcıları, `gh_delete_profile_async`). app.py 42 133 → 41 792 satır; run_checks 12/12.
- Depo kökündeki eski/yinelenen dosyalar kaldırıldı: `build_pool.py`, `build_templates.py`, `build_pool.yml` (gerçekleri `tools/` ve `.github/workflows/` içinde), `requirements`, `requirements.txt.txt` (gerçeği `requirements.txt`).
- Ölçüm: app.py yüklenmesi ≈0,8 sn; dosya boyutu takılmaların nedeni değil. Olası nedenler: GitHub eşitleme, 45 MB havuzun okunması, soru üretim döngüleri (`?admin=1` ile ölçülür).

## Havuz parçalama (2026-11-24)
- `pool/<sınıf>/<ders>.json` tek dosyası yerine `pool/<sınıf>/<ders>/<ünite>_<hash>.json` parçaları + `_index.json` (ünite→dosya, kazanım kodları).
- Çalışma zamanı (`_pool_load`) yalnızca seçilen ünite/tema parçalarını okur (Matematik: kz kodundan tema eşleşmesi indeksle yapılır); en çok 14 parça önbellekte. Eski tek dosya yoksa/klasör yoksa geri dönüş (fallback) çalışır.
- Ölçüm: Fen ilk çağrı 1,5 sn → 0,04 sn; tüm dersler yüklenince bellek ≈160 MB → yalnızca kullanılan parçalar. Eski/yeni aday kümeleri tüm ders/ünite için birebir aynı (fark 0).
- `tools/build_pool.py` `read_pool/write_pool` parça düzenini kullanır; `yerel_havuz.yml` değişmedi.

## Sosyal Bilgiler ve Türkçe bilgi bankası genişletmesi (2026-11-24)
- Sosyal Bilgiler: 6 üniteye 55 yeni bilgi maddesi (grup–rol, bayram/dil kültürü, imece; yön bilgisi, afet hazırlığı, komşu devletler; Göbeklitepe/Çatalhöyük/UNESCO, tekerlek, Frigler; oy verme yaşı, hak–sorumluluk, vergi, polis; bütçe açığı, madencilik, balıkçılık, ticaret; iletişim/ulaşım teknolojisi, güvenli internet, psikoloji).
- Türkçe: 6 üniteye 64 yeni madde (geleneksel oyunlar, hakem, zıt anlam, yansıma; Atatürk: ilk okul, Gazi unvanı, harf devrimi 1928, kadınlara seçme hakkı 1934; duygular ve beden dili; Hıdırellez, Nevruz, kilim, hat, keşkek, aşure, deyim/atasözü; dize/kıta, 5N1K; sağlıklı beslenme, ilk yardım).
- Her madde tek doğru, doğru ifade ve öncüllü kalıplara dönüşür (`_FACT_EXTRA` ile, bilgi–kazanım hizası korunarak).
- Havuz: Sosyal 3702 → 3761, Türkçe 5327 → 5377. Artış küçük: bilgi tabanlı kalıplar madde başına birkaç soru üretir; hatalı/yinelenen 0, run_checks 12/12.
- Bu maddeleri ben yazdım; bir öğretmen gözden geçirmeli (özellikle tarihler, Göbeklitepe yaşı ve uyku süresi).

## Konu sızıntısı temizliği — 5. sınıf tüm dersler (2026-11-25)
- **Matematik · MAT.5.1.1 (çok basamaklı sayıları okuma-yazma):** kapsam dışı 8 kalıp kendi kazanımına taşındı: yuvarlama (4 kalıp), tablodan toplam/fark (nüfus, 2 kalıp), sayı doğrusunda fark → MAT.5.1.2; azalan sayı örüntüsü → MAT.5.2.3. Altı/çok basamaklı sayı kazanımında artık yalnızca okunuş–yazılış, basamak/bölük, basamak değeri, çözümleme, karşılaştırma–sıralama, rakam kartları ve sayı doğrusunda konum soruları var (64 aile, 2615 soru).
- **Matematik · market ve arı kanadı problemleri:** fiyat tablosu sorusu (`_mf_market`) olasılık ve alan-çevre kazanımlarına, arı problemi alan-çevre kazanımına bağlıydı; kazanım kodları düzeltildi (MAT.5.6.2 ve 5.4.4 altında artık yok).
- **Türkçe:** "gelenek" anahtar sözcüğü "Geleneksel çocuk oyunları" ile eşleştiği için Oyun Dünyası ünitesine Geleneklerimiz maddeleri (Nevruz, kına gecesi, halk oyunları) karışıyordu; anahtar sözcük "gelenek ve görenek" yapıldı.
- **İngilizce:** genel okuma metni (`_en_read`) "Life in…" anahtarıyla World/Nature/Universe ünitelerine, mahalle haritası ve ev soruları okul/sınıf ünitelerine, sınıf "there is" sorusu Neighbourhood ünitesine giriyordu; anahtar sözcükler daraltıldı.
- Havuz yeniden kuruldu: Türkçe 5377 → 4960, İngilizce 3097 → 2554 (çıkanlar konu dışı sorulardı), Matematik 18 384; hatalı 0, run_checks 12/12. Fen, Sosyal ve Din'de ünite denetimi (`_unit_guard`) tüm havuzda ret vermedi.
- Bilinçli bırakılanlar: Türkçe'de belge/afiş okuma kalıpları (kermes, davetiye, tarife…) "Görselle iletilen anlam" ve "Bilgilendirici metin" kazanımlarına bağlı olduğu için birden çok ünitede kalıyor.

## Konu saflığı testi (2026-11-25)
- Yeni test `tools/tests/test_konu_saflik.py` (run_checks'te 13. test, ≈2 sn): (1) Matematik havuzundaki kazanım kodları kalıbın güncel eşlemesini aşamaz, MAT.5.1.1 altında yuvarlama/tablodan toplam/örüntü kalıpları ve olasılık–alan çevre altında market sorusu bulunamaz; (2) diğer derslerde soru, kalıbının anahtar sözcüklerinin eşleştiği ünite dışında çıkamaz, bilgi bankası kalıbı yalnızca kendi ünitesinde çıkar; (3) Fen/Sosyal/Din havuzunda `_unit_guard` ret vermez.
- Doğrulama: aynı test eski (düzeltmeden önceki) havuzda 1 062 sorun buluyor (Matematik kz 518, kapsam dışı 458, market 60, Türkçe banka 15, anahtar eşleşmeyen 11); yeni havuzda 0.
- Havuz yeniden kurulduktan sonra test geçmezse push edilmemeli; yeni kalıp eklerken kazanım kodunu `_MF_ITEMCODE`'a yazmayı unutmayın.

## Kalıp başına tek kazanım — Matematik 5 (2026-11-25)
- 84 kalıp 2–4 kazanıma birden bağlıydı (açı, çember/çokgen, doğru/ışın, çevre-alan, kesir, veri, olasılık, market…). Her biri içeriğine göre tek kazanıma bağlandı (`_M5_SINGLE`); bir kazanım seçilince artık yalnızca o kazanımın kalıpları gelir. Örnek: çevre → MAT.5.4.1, alan/birim kare → 5.4.2, alanı verilip çevre → 5.4.3, problem → 5.4.4; basit kesir işlemleri → 5.1.3, kesir karşılaştırma/sadeleştirme → 5.1.4; veri yorumu → 5.5.2.
- Test genişletildi: havuzdaki her Matematik sorusunun tam bir kazanım kodu olmalı (399 aile, 0 ihlal). Havuz yeniden kuruldu: 18 390 soru; run_checks 13/13.
- Dağılım (kazanım: soru): 5.1.1 2616 · 5.1.2 1970 · 5.1.3 3233 · 5.1.4 941 · 5.2.1 245 · 5.2.2 111 · 5.2.3 164 · 5.2.4 335 · 5.3.1 1385 · 5.3.2 216 · 5.3.3 1412 · 5.3.4 1561 · 5.3.5 303 · 5.3.6 440 · 5.3.7 120 · 5.4.1 169 · 5.4.2 249 · 5.4.3 253 · 5.4.4 375 · 5.5.1 1612 · 5.5.2 300 · 5.6.1 71 · 5.6.2 309. İnce kalan kazanımlar: 5.6.1, 5.2.2, 5.3.7, 5.2.3, 5.4.1 (yeni kalıp yazılacak alanlar).

## Kapsam raporu ve etiket denetimi (2026-11-25)
- Yeni araç `tools/kapsam_raporu.py [sınıf] [çıktı.md]`: ders/ünite/(Matematik kazanım)/alt konu bazında soru, kalıp ve şekilli oranı; ince alanları (⚠ az soru/kalıp, 🖼 görsel az) işaretler. 5. sınıf raporu proje belgelerinde: `claude/KAPSAM_RAPORU_5.md`.
- Rapor sırasında yeni sızıntılar bulundu ve kapatıldı: Türkçe Oyun Dünyası'na girmeye devam eden bayram/el sanatı/deyim kalıpları ("gelenek" anahtarı → "gelenek ve görenek"), İngilizce School Life'a başka ünitelerin diyalogları, İngilizce Personal/Family Life dışındaki ünitelere sızan etiketler, Fen Elektrik'e su tüketimi grafiği (İnsan ve Çevre konusu).
- Genel kural (`build_pool.topic_other_unit`): sorunun etiketi yalnızca başka bir ünitenin kazanımı ise o üniteye alınmaz. Havuz kurucusu ve `test_konu_saflik` aynı kuralı uygular (izin listesi: Simple Present→Personal/Family Life, Comparatives and superlatives→Neighbourhood).
- Havuz yeniden kuruldu (Fen 15 198, Türkçe 4 838, Sosyal 3 758, Din 2 966, İngilizce 2 567); run_checks 13/13.

## Matematik 5: ince kazanımlar için yeni görselli kalıplar (2026-11-25)
- Eklendi (16 kalıp, hepsi tablo/şekilli; cevaplar kodla hesaplanır): olasılık MAT.5.6.1 (`_mf5_pr_olasi_tab`, `_mf5_pr_kutu`, `_mf5_pr_kart`), günlük hayat işlem önceliği MAT.5.2.2 (`_mf5_cb_fis`, `_mf5_cb_para_ustu`, `_mf5_cb_ifade_tab`, `_mf5_cb_adim_tab`), örüntü MAT.5.2.3 (`_mf5_ort_tab`, `_mf5_ort_kural`), iki çemberin kesişimiyle üçgen MAT.5.3.7 (`_mf5_ck_tur/_cevre/_eksik/_esit`), çevre MAT.5.4.1 (`_mf5_cv_dik_tab`, `_mf5_cv_dik_sekil`, `_mf5_cv_eksik_kenar`).
- Metindeki tüm değerler (yarıçap, |AB|, çevre vb.) şekilde/tabloda da yazılıdır; dik üçgen çıkabilecek ölçüler "kenara göre tür" sorusundan elenir (çift doğru önlenir).
- Kalite kapısı dersleri: tablo en az 2 satır olmalı; cevap metni tabloda aynen geçmemeli (sızıntı); şıkların rakam dizisi birbirinden farklı olmalı.
- Havuz yeniden kuruldu: MAT.5.6.1 71→251, 5.2.2 111→303, 5.3.7 120→312, 5.4.1 169→325 soru. MAT.5.2.3 (92) hâlâ ince; ek örüntü kalıbı gerekir.
- run_checks 13/13 yeşil.

## MAT.5.2.3 ek örüntü kalıpları (2026-11-25)
- 5 yeni tablolu kalıp: kibrit/çubuk şekil örüntüsünde n. şekil, kaçıncı adımda X sayısı, eksik terim, azalan örüntü (depodaki su), iki kişinin birikimi hangi günde eşit. Cevaplar kodla hesaplanır.
- Neden havuza geç girdi: konu etiketi "Örüntüler" Veri Toplama ünitesinin etiketiydi, etiket denetimi soruları Cebirsel Düşünme'den eliyordu; etiket "Sayı ve şekil örüntüleri" yapıldı (eski `_mf5_ort_tab`/`_mf5_ort_kural` de bu yüzden az soru veriyordu).
- MAT.5.2.3: 92 → 452 soru, 3 → 10 kalıp, %92 şekilli. Matematik 5 havuzu 18 750; run_checks 13/13.

## Sosyal Bilgiler ve Türkçe tablolu soru artışı (2026-11-26)
- 7 yeni tablolu kalıp: Birlikte Yaşamak (grup–rol–görev eşleştirme, farklı kültürlere saygı davranışı), Yaşayan Demokrasimiz (kurum–görev eşleştirme, hak mı sorumluluk mu), Atatürk'ü Tanımak (olay–tarih eşleştirme), İletişim (iyi dinleyici davranışı), Oyun Dünyası (kurallı oyunda davranış). Şıklar yalnızca satır harfidir (K–N); cevap tabloda tek başına yazılmaz; yanlış/doğru satır kodla belirlenir, iki yönlü sorulur ("yanlıştır" / "doğrudur", "hak" / "sorumluluk").
- Havuz kurucusunda bu tabloların satır içeriği yineleme anahtarına girer (`_CONTENT_TITLES`); önceden aynı kökten en çok 3 soru alındığı için içeriği farklı sorular elenirdi.
- Türkçe İletişim ünitesi için anahtar sözcük "sosyal" (ünite adındaki noktalı i yüzünden "sosyal ilişkiler" eşleşmiyordu).
- Şekilli oran: Birlikte Yaşamak %14→%28, Yaşayan Demokrasimiz %22→%33, Atatürk'ü Tanımak %23→%29, Oyun Dünyası %28→%34, İletişim %25→%32. Sosyal 3 784, Türkçe 5 020 soru; run_checks 13/13.

## Din Kültürü tablolu soru artışı (2026-11-26)
- 6 yeni tablolu kalıp: namaz–kılınma zamanı, caminin bölümü–işlevi (mihrap, minber, kubbe, minare, şadırvan), Kur'an kavramları (sure, cüz, ayet, mushaf, hatim), peygamber–olay–öğüt eşleştirme (Nuh, Eyüp, Yunus, İbrahim, Süleyman); Kur'an'a saygı ve nimetlere şükür davranışları. Sosyal/Türkçe'deki eşleştirme/davranış yapısı: şıklar yalnızca satır harfi, doğru/yanlış satır kodla belirlenir, iki yönlü sorulur.
- Din 5. sınıf: 2 966 → 3 319 soru, 115 → 121 kalıp, şekilli oran %22 → %30 (Allah İnancı %34, Kur'an %31, Mimari %30, Namaz %25, Peygamber %32). run_checks 13/13.
- Not: eşleştirme içerikleri (özellikle peygamber kıssası öğütleri) bir Din Kültürü öğretmeni tarafından gözden geçirilmeli.

## Hatalı / konu dışı bildirim ve beğenilen soruya benzer üretim (2026-11-26)
- İnceleme: havuzdan gelen soruda kalıp (fam) bilgisi ekrana taşınmıyordu. "Hatalı" bildirimi yalnız aynı soru ve aynı soru biçimini engelliyor, kalıbın kendisini kapatmıyordu; "beğendim" benzer soruyu yalnızca yapay zekâ anahtarıyla (arka planda) üretiyordu, anahtar yoksa hiçbir şey olmuyordu.
- Düzeltme: havuz sorusu artık kalıp adını (`fam`) ve ünitesini (`_pu`) taşır.
  - Hatalı bildirim: soru + biçim engellenir ve kalıp "Devre dışı kalıplar"a düşer (kenar çubuğundaki yönetici listesinden yeniden açılır); havuz bu kalıbı çalışma anında atlar.
  - Yeni neden "Konu dışı (seçtiğim üniteye uymuyor)": kalıp bozuk sayılmaz; yalnız (kalıp, ünite) çifti ve o soru dışlanır (`offtopic.json`), kalıp başka ünitelerde çalışmaya devam eder.
  - Beğendim: kalıptan gelen sorular için yapay zekâsız, anında 8 benzer soru (aynı kalıp, farklı değerler) beğeni havuzuna eklenir; yapay zekâ anahtarı varsa eski arka plan üretimi de çalışır. Beğeni havuzunda kalıp soruları artık içerikle ayırt edilir (kökü aynı olan tablo soruları birbirini silmez).
- Sınır: gece havuz kurucusu konu dışı listesini henüz okumuyor; çalışma anı filtresi yeterli. run_checks 13/13.

## Toplu tutarlılık taraması — 5. sınıf (2026-11-26)
- Yeni araçlar: `tools/tutarlilik_taramasi.py` (yapı, güncel kalite kapıları, şekil–metin uyumu, metindeki sayıların şekilde bulunması, cevap sızıntısı, yinelenen soru) ve `tools/aritmetik_dogrulama.py` (açıklamalardaki her işlemi bağımsız hesaplar). Yeni test `test_havuz_aritmetik` (run_checks 14/14): işlem hatası ve yapı hatası varsa push edilmemeli.
- Sonuç (≈49 000 soru): yapı hatası 0 (4 tekil şık, cevap şıkta), yinelenen 0, cevap sızıntısı 0, güncel kapıları geçmeyen 0. Açıklamalardaki 5 863 işlem (Matematik 4 441, Fen 1 111, Sosyal 311) bağımsız hesapla doğrulandı: hata 0. Sayısal doğru şıkkın açıklamada bulunması: 98 uyarı, hepsi yanlış alarm (sayı yazıyla yazılmış ya da "0/1 noktada" gibi sözel açıklama).
- Matematik'te "metindeki sayı şekilde yok" 1 658 aday: incelenen kalıpların hepsi meşru (rakam kartı adedi, çubuk sayısı, "toplamı 90°" gibi tanım sabitleri, bölük biçimi "100 000"). Gri alan: `_mf_market` ve `_mf_yn_bilet`'te "kasaya verilen para" yalnız metinde; tablo ürün fiyatlarını içerir.

## Profil sorunu: silinenlerin geri gelmesi, yeni profilin görünmemesi, parolanın kaldırılması (2026-11-26)
- Neden: ana depoda (`main`) eski `data/profiles.json` ve `data/profiles/*` kopyaları duruyordu. Uygulama açılışta yalnızca yerelde olmayan dosyaları yedek dalından (`userdata`) indirdiği için depodaki eski liste güncel yedeği gölgeliyordu: silinen profiller geri geliyor, yeni profil kaybolup eski liste görünüyordu.
- Düzeltme (kod): `profiles.json` ve `deleted_profiles.json` artık her açılışta yedekten alınır (yerel kopyayı ezer); yerel silme işaretleri korunur. Ana depodan `data/profiles.json` ve `data/profiles/` kaldırıldı.
- Parola/PIN kaldırıldı: giriş, profil oluşturma ve silme ekranlarında PIN yok; eski kayıtlardaki PIN yok sayılır; her profil sayfa yenilemede otomatik girişlidir.
- Veri temizliği (`userdata` dalı): yalnız "Aden" profili bırakıldı (PIN'i silindi, geçmişi/verisi korundu); murat-kandirmaz, test, aden-2, aden-sifresiz, aden-kandirmaz profilleri ve dosyaları silindi, silinmiş olarak işaretlendi.

## Altı basamaklı sayılar ünitesi (MAT.5.1.1): yalnız 6 basamaklı + yeni görselli kalıplar (2026-11-26)
- Kural: MAT.5.1.1 havuzunda yalnızca altı basamaklı sayılar içeren sorular kalır (`build_pool.mat511_ok`, `qdig`): 7–12 basamaklı (milyon/milyar/bölük-12) kalıplar, 3–5 basamaklı sayılar ve günlük hayat bağlamlı kalıplar (nüfus/stadyum tablosu, bilet numarası, şifre/kilit, elektrik-bütçe bağlamı) bu üniteden çıktı. Kalıplar kodda duruyor, yalnızca bu üniteye girmiyor. Eski çok basamaklı kalıpların (`_mf_bd_*`, `_mf_abk_*`, `_mf_kr_*`, `_mf_say_*`) yalnız 6 basamaklı örnekleri tutulur. Test (`test_konu_saflik`) bu kuralı denetler.
- 14 yeni görselli kalıp (`_mf6n_*`, basamak tablosu, abaküs, rakam kartı, tablo): rakam 1–4 artırılırsa yeni sayı/artış; rakam 0 yapılırsa; iki basamağın rakamları yer değiştirirse; tablodan en büyük/en küçük/ikinci kart; okunuştan harfe eşleştirme; yanlış okunuşlu satırı bulma; çözümleme tablosunda eksik basamak değeri; "bu rakamın basamak değeri en büyük/küçük hangi kartta"; abaküste sayı, okunuş, n fazlası; dört abaküsten en büyük/küçük; abaküste çubuğun değeri; 6 rakam kartıyla en büyük/en küçük/çift/tek sayı (tüm dizilimler taranarak hesaplanır); bölük tablosundan sayı ve okunuş; binler/birler bölüğündeki rakamların toplamı.
- MAT.5.1.1: 2 613 → 1 963 soru, 64 → 38 aile, %92 şekilli/tablolu (hepsi 6 basamaklı). Matematik 5: 18 123 soru; run_checks 14/14.

## Sınav bazında benzerlik testi (tools/sinav_benzerlik.py)
- Her ders/ünite için ardışık sahte sınavlar (6×20) kurulur; sınav içi aynı soru/içerik, sınavlar arası tekrar, aynı kalıp yığılması, eksik adet, cevap harfi dağılımı ölçülür.
- Bulgu: sınav içi tekrar 0, eksik soru 0, cevap harfleri dengeli. Tek ünitede aynı kalıptan 9–12 soru gelebiliyordu.
- Düzeltme: havuz soruları `fam` ile tarz anahtarına girer; `pool_questions` kalıp başına sınırlı seçer ve yedek aday döndürür (`extra`); doldurma yedekleri artırıldı. Sonuç: arası tekrar 0'a indi, yığılma en çok 5–6'ya (Sosyal "Ortak Mirasımız" 4–5; _bks2 öncül/tek varyantları aynı ailenin üç adı sayılıyor).

### Yığılma + cevap harfi dengesi (devam)
- `_greedy_fill`: kalıp sınırı (2→3→4) son çare kademesine kadar korunur; sınırsız yalnız `allow_hist/allow_seen` kademesinde. Fen "Hücre Organelleri" 10→≤5, Matematik "Veriden Olasılığa" 13→≤5.
- Bulgu: Matematik havuzunda 138 kalıbın cevap harfi neredeyse sabit (örn. `_mf_bar_top` hep C) ve havuz geneli B %37, D %12. Sıralı sayısal şıklar hep ortaya düşüyordu.
- `_mf_opts`: yanlış adayı >3 ise doğru şıkkın sıradaki yeri rastgele seçilir.
- `_balance_letters` (yeni, `generate_mc` sonunda): sınav genelinde harf dağılımını dengeler; serbest şıklarda yer değiştirir, sıralı sayısal şıklarda yalnız ters çevirir (A↔D, B↔C). Matematik: A 339/B 493/C 422/D 306 (önce 320/566/461/213).
- Kalan: sıralı sayısal sorularda doğru şık yapısal olarak B/C'de; tam denge için üreticilerde çeldirici dizilimi çeşitlendirilmeli. Fen "Destek ve Hareket Sistemi" 14 kalıp (en çok 10 aynı kalıp) – yeni kalıp gerekir.

### Fen – Destek ve Hareket Sistemi: 6 yeni kalıp
- `_ff_dh_eklem_tur` (iskelet şeklinde eklem özelliği), `_ff_dh_kas_tab` (kasların zıt çalışması, tablo), `_ff_dh_hareket_bar` (haftalık egzersiz grafiği: en çok / fark), `_ff_dh_eslestir_yanlis` (yapı–görev tablosunda yanlış satır), `_ff_dh_ortak` (iki yapının ortak özelliği, iskelet şekli), `_ff_dh_olay_sekil` (günlük olay + iskelet şekli).
- Ünite 14 → 20 kalıp, 728 → 1040 soru. Sınav testinde aynı kalıptan en çok 10 → 7. run_checks 14/14.

### Cevap harfi dengesi – çeldirici dizilişi (`_norm_q`)
- Düz tamsayı şıklarda (sıralı) doğru şıkkın sırası artık rastgele (A–D); eksik çeldirici, doğrunun ±1/2/3×fark komşularından üretilir (aynı basamak sayısı, makul üst sınır). Tek doğru cevap korunur.
- Matematik havuzu: B %37→%30, D %12→%18; sabit harfli kalıp 138→60 (kalanlar ondalık/kesir/birimli şıklar). Sınav testi: A 387 / B 411 / C 388 / D 374.

### Görsel inceleme + Matematik 5.2.1 / 5.3.2 ek kalıplar
- Yeni `tools/gorsel_inceleme.py`: seçilen kalıplardan örnek üretip şekil/tabloyu çizen HTML inceleme sayfası. Fen DH, 5.1.1 basamak tabloları, olasılık, örüntü, çember-üçgen, terazi kalıpları gözle tarandı; çizim hatası yok.
- Bulgu/düzeltme: Fen yapı–görev kalıplarında kaslar/uyluk/diz aynı "bacak hareketi" görevini alabiliyordu (belirsiz) → `_dh_gvs4` ile en çok biri.
- MAT.5.2.1 (eşitliğin korunumu/işlem özellikleri): `_mf5_eq_koru_tab`, `_mf5_eq_ozellik_yanlis`, `_mf5_eq_ozellik_ad`, `_mf5_eq_eksik_sayi` (hepsi tablolu; çıkarmada negatif sayı çıkmaz). 245 → 438 soru.
- MAT.5.3.2 (pergel, cetvel, çember): `_mf5_in_pergel_tab`, `_mf5_in_cetvel_tab`, `_mf5_in_halka_tab`. 216 → 458 soru.

### Bildirimler gece üreticiye bağlandı + İngilizce School Life görselleri
- `report_bad` "Konu dışı": (kalıp, ünite) sayacı `offtopic_cnt.json`'a yazılır. `tools/build_local_pool.py` (`--bad-dir`): tüm profillerde toplam ≥2 bildirim alan (kalıp, ünite) çifti ve `bad_tpls.json`'da ≥2 bildirimli kalıp gece havuzuna girmez (1 bildirimde çalışma anındaki dışlama sürer). Sahte klasörle denendi: işaretli çift havuzdan çıktı.
- İngilizce "School Life": görselli oran %1 → %57 (495 sorunun 281'i). Yeni kalıplar: `_en_yn_club` (kulüp programı), `_en_yn_places` (okul yerleri/kat), `_en_yn_natday` (ulusal bayramlar), `_en_yn_countries` (ülke/dil), `_en_yn_sp_day` (Simple Present, günlük program), `_en_yn_signs` (tabelalar/emir kipi), `_en_club_bar` (kulüp grafiği).
- `tools/gorsel_inceleme.py`: `_en_` önekli kalıplar İngilizce olarak değerlendirilir (doc şekilleri artık çizilir). Gözle taramada taşan metin (19 Mayıs satırı) ve "Watch tv" yazımı bulunup düzeltildi.

### İngilizce Classroom Life + Family Life görselleri
- Classroom Life: `_en_cl_objects` (There is/are, sınıf envanteri), `_en_cl_subjects`, `_en_cl_week` (günler/dersler), `_en_cl_time` (saat söyleme), `_en_cl_bar` (sevilen dersler grafiği). Görselli oran %39 → %61 (441 soru).
- Family Life: `_en_fl_progress` (Present Progressive, fotoğraf), `_en_fl_pp_sp` (her gün/şimdi tablosu, PP vs SP), `_en_fl_hobby`, `_en_fl_chores_tab` (görev çizelgesi), `_en_fl_bar` (hobi grafiği). Görselli oran %32 → %51 (604 soru).
- Hata yakalandı: yeni `_EN_NUM` adı eski bir listeyi ezecekti (dosyada aynı ad vardı) → `_EN_NUMW`. Yeni kalıp adlarının benzersizliği tarandı.
- Kalan en düşük: Personal Life %47.

## LGS 2024–2026 soru tarzı incelemesi ve eklenenler (2026-11-27)
Kaynaklar: MEB LGS örnek soru kitapçıkları ve 2026 merkezi sınav raporu (meb.gov.tr), bilimsenligi.com 2026 LGS analizi ve MEB örnek soru analizi, DHA/Sabah/Cumhuriyet/Türkiye Gazetesi sınav yorumları. Resmî soru/zorluk dağılımı yayımlanmış olanlar sınırlı; çıkarımlar uzman yorumlarına dayanır.

**LGS'de öne çıkan tarzlar:** tablo/grafik/şema/harita okuma (daire↔sütun grafiği dönüşümü, sayı doğrusunda tahmin, kareli zeminde olasılık); deney düzeneği + hipotez ("hangi hipotezi destekler", değişken kontrolü); çok adımlı günlük bağlam problemleri (döşeme, paketleme, üretim); olumsuz kök (NOT / CANNOT / "söylenemez"); çok öncüllü mantık soruları; kaynak/metin tabanlı çıkarım; İngilizce'de diyalog tamamlama + tarif/grafik tarama.

**Havuz taraması (5. sınıf) – eksik çıkanlar:** İngilizce'de olumsuz kök 0 ve zorluk-4+ soru %1; Fen'de hipotez/kontrollü deney ~6 soru; Matematik'te çok adımlı tablolu problem az; zorluk-5 Sosyal/Türkçe/Din'de yok.

**Eklenen kalıplar (hepsi zorluk 4, tablolu/şekilli):**
- Fen: `_ff_hip_karsilastir` (hangi iki düzenek karşılaştırılmalı – tek değişken farklı), `_ff_hip_sonuc` (sonuçlar hangi hipotezi destekler); 4 senaryo (ampul parlaklığı, ısı iletimi, sürtünme, gölge boyu); sonuç yönleri fiziksel yöne uygun (ör. ampul sayısı arttıkça parlaklık azalır).
- İngilizce: `_en_neg_*` (6 tablo senaryosunda "Which sentence is NOT true according to the table?"), `_en_hop_club`, `_en_hop_room` (iki tabloyu birleştirerek iki adımlı okuma). İngilizce zorluk-4 oranı %1 → %13 (%2'ye yakın değil, 4. seviye hâlâ düşük).
- Matematik: `_mf5_cok_koli` (koli × kutu × kalem, tablodan iki sınıf toplamı), `_mf5_cok_bahce` (çevre × birim fiyat ya da iki alanın farkı).
- `tools/build_local_pool.py`: `…deney düzenekleri/deneyi` tabloları ve `NOT true` doc'ları içerik hash'iyle dedupe edilir (aynı kök, farklı içerik tek soruya düşmesin).
- Hata yakalandı: `Işığın Yayılması` ünitesi için anahtar sözcük Türkçe büyük I yüzünden eşleşmiyordu → "gölge oluşumu".
Kalan: zorluk-5 (çok aşamalı muhakeme) Sosyal/Türkçe/Din'de yok; harita ve infografik okuma kalıpları; daire↔sütun grafiği dönüşümü için seçenekte grafik çizimi gerekir (şu an şıklar yalnızca metin).

## Zorluk-5 kalıpları: Sosyal Bilgiler, Türkçe, Din Kültürü (2026-11-27)
- Önceden bu üç derste zorluk-5 (LGS Seçici) kalıbı yoktu. Mevcut 13 eşleştirme/davranış tablosunun zor sürümü eklendi (`*_5`, `_mk_swap5`, `_mk_behav5`): 5 satırlı tabloda iki satırın eşleştirmesi yanlış (hangi iki satır?) ya da 5 davranıştan tam ikisi ölçüte uyuyor (hangileri?). Şıklar harf çiftleri ("K ve M"), her satır tek tek değerlendirilmeden çözülemez.
- Havuz yeniden kuruldu: Sosyal 4238, Türkçe 5202, Din 3707; run_checks 14/14.
- Sınır: zorluk yalnızca çok aşamalı kontrolle artıyor; metin okuma/çıkarım tipi zorluk-5 (uzun paragraf, harita-infografik) hâlâ yok.
- (devam) Türkçe: `_tf_par_oncul` — paragraftan I-II-III yargı çıkarımı (yalnız biri parçaya uygun; zorluk 5). Sosyal Bilgiler: krokide 2 ve 3 adımlı rota (`_sf_ss_yol`, `_sf_ss_yol3`; zorluk 5, şıklar harf, metindeki yönler şekildeki pusulayla uyumlu). Havuz: Sosyal 4360, Türkçe 5260; run_checks 14/14.

## Kod temizliği (2026-11-28)
- Modül bazında (app.py içindeki MODULES metinleri) ölü kod taraması: kullanılmayan işlev, sabit, import, yinelenen tanım.
- Silinenler: kullanılmayan 3 işlev (`_pool_shard_name`, `_s6w`, `_pin_hash`), 65 adet `X if False else Y` ölü dalı (Y'ye indirildi), `and False` / `or True` kalıpları, boş `for … pass` döngüleri. app.py 43 953 → ~43 880 satır.
- Dikkat: ilk denemede ölü sanılan `_rot/_regular/_poly/_par_draw` (eski `_geo` takma adı `_geo_basic` kullanıyor), `_alan_sh/_od6` (altıncı sınıf kalıpları) ve `_mf_ca_halı` (Türkçe karakterli ad) geri konuldu; run_checks 14/14. Aynı adla yeniden tanımlanan eski sürümler (`_geo`, `_bio_icon`, `_mf6_*`) kayıt listelerinde kullanıldığı için bilerek silinmedi.

## İngilizce zorluk-4 genişletmesi (2026-11-28)
- Neighbourhood, World, Nature, Universe ve Personal Life ünitelerinde zorluk-4 soru yok denecek kadar azdı (World/Neighbourhood 0, Nature 10). 17 yeni tablolu kalıp: "NOT true" (`_en_neg_recreation/food/habitat/season/continent/clothes/body`), sayı karşılaştırmalı tablo (`_en_neg_height`: taller than, `_en_neg_speed`: faster than) ve iki tablolu okuma (`_en_hop_prices/clothes/habitat/places`). Çeldirici/yanlış cümle çiftleri tablodan türetilir; gerçek dünyada da doğru sayılabilecek eşleştirmeler (ör. kar yağışında atkı, parkta kitap okuma, ormanda ayı) bilerek elendi.
- İngilizce 5. sınıf: 3 667 → 4 303 soru; zorluk 4–5 payı %13 → %27; görselli oran: Personal Life %47 → %63, Nature %75 → %84, Neighbourhood %80 → %85. run_checks 14/14.
- Sınır: bu sorular çoktan seçmeli tablo okuma düzeyinde; LGS'nin diyalog tamamlama/uzun okuma tarzı henüz yok.

## Cevap harfi dengesi (2) — Matematik (2026-11-28)
- Sabit harfli kalıp (60 sorudan ≥%60 aynı harf): 46 → 12. Matematik havuzunda A 4966 / B 5233 / C 4520 / D 3965.
- Öncül kümeleri (Yalnız II, I ve III, I, II ve III, Hiçbiri) artık LGS'deki gibi sıralı (`_roman_order_key`); doğru şıkkın yeri içerikten geliyor (önce sıralanmamış ve hep A'ydı).
- Ondalık, birimli ve binlik boşluklu sayısal şıklarda (2,5 TL, 60°, 13 617 000) doğrunun sırası rastgele (`_parse_numopts`, `_rank_rand`); eksik çeldirici doğrunun karşı yanından üretilir, açı şıkları ≤180° kalır.
- Kalan 12 kalıp: çeldiricileri içeriği gereği sabit (ör. ondalık dönüşümü 0,4/4,0/40,0). run_checks 14/14.

## Bilgi bankası incelemesi (2026-11-28)
- Gece doğrulamasının reddettiği 74 madde tek tek incelendi: 73'ü doğru bilgi (yanlış alarm), 1'inde bozuk çeldirici vardı (Fen "Donma": "Süblimleşme yoğuşma" → "Yoğuşma").
- `pool/bank_checks.json`: 74 madde "bad" listesinden "ok" listesine alındı (953 ok / 0 bad). Bu maddeler artık soru üretiminde kullanılıyor.
- Fen, Sosyal, Türkçe, Din, İngilizce 5. sınıf havuzları yeniden kuruldu.
- Öğretmen incelemesi için `bilgi_bankasi_ogretmen_incelemesi.xlsx` (981 madde) hazırlandı.

## Otomatik gece bakımı (2026-11-28)
- `.github/workflows/gece_bakim.yml` her gün 04:00 (TR) `tools/bakim.py` çalıştırır: regresyon testleri, tutarlılık ve şekil taraması, ölü kod raporu, resmî MEB programlarının (mufredat.meb.gov.tr) yerleşik müfredatla kazanım kodu karşılaştırması. Sonuç `BAKIM_RAPORU.md` olarak depoya yazılır; test/tarama kalırsa iş akışı kırmızı olur (GitHub e-postası).
- Kod otomatik silinmez, müfredat otomatik değiştirilmez (yalnız raporlanır): yanlış alarmlı silme daha önce NameError üretmişti.
- Gece havuz yenileme (`yerel_havuz.yml`) ve bilgi bankası doğrulaması (`build_pool.yml`) zaten çalışıyor.

## Eksik soru tipleri ve gelişim raporu (2026-11-28)
**İngilizce (LGS tarzı, hepsi kodla üretilir, zorluk 3–4):**
- 12 çok turlu diyalog tamamlama ailesi (`_en_dia2_*`): tanışma, saat, yol sorma, içecek/fiyat, izin (can), kıyafet, şimdiki zaman, have got, be going to, yaşam alanı, karşılaştırma. Boşluğun cevabı **sonraki replikten** çıkarılır; yanlış şıklar bağlamla çelişir. Diyalog `passage` alanında, soru kökü senaryoya özgü.
- 7 karışık diyalog sıralama ailesi (`_en_ord_*`): dört cümle I–IV olarak karışık verilir, şıklar sıra dizileridir (ör. "III - I - II - IV"). Her zincirde tek anlamlı sıra vardır.
- 1 uzun okuma ailesi (`_en_read_not`): 6 cümlelik özgün metin, "Which one is NOT true?". Yanlış ifade metinle doğrudan çelişir (tek evcil hayvan, yalnızca bir gün vb.), belirsiz bırakılmadı.
- Neden havuzda az çıkıyordu: havuz kurucusu yineleme anahtarını sorunun ilk 70 karakterinden alıyor; diyalogu soru metnine koymak soruları "aynı" saydırıyordu. Çözüm: satırlar `passage`'a, soru kökü senaryoya özgü. (Kural: ortak açılışlı uzun metinli yeni aileler içeriği `passage`'a koymalı.)
- İngilizce 5. sınıf havuzu 4295 → 4962; zorluk 4–5 payı %29 → %33. Diyalog ağırlıklı ünite: School Life, Life in the World; Personal Life/Nature/Universe'de diyalog az (konu gereği).
**Gelişim raporu:**
- Rapor ekranı zaten çok kapsamlıydı (trend, ders karşılaştırma, ısı haritası, zayıf kazanım, hedef net, yanlış nedenleri, veli PDF'i, haftalık plan). Eksik olan kazanım düzeyinde ilerleme: yeni **Kazanım karnesi** (`coach.mastery`, Performans → Kazanım Analizi sekmesi): her kazanım için Ustalaştı / Gelişiyor / Zayıf / Yeni durumu, son 3 sınav başarısı ve ilk sınavlara göre değişim.
- Yeni test `tools/tests/test_gelisim.py` (run_checks 15/15).
- Sınır: Streamlit bu ortamda çalıştırılamadığı için ekran görünümü denenmedi (mantık testli, tablo mevcut `theme.html_table` ile çiziliyor). Planın "yaprak test" düğmesi hâlâ zayıf kazanımı önceden seçmiyor; yalnızca yaprak test sayfasını açıyor.

## Türkçe paragraf soruları genişletmesi (2026-11-28)
- Önceki durum: paragraf soruları yalnızca 31 paragraftan üretiliyordu ve yalnız Oyun Dünyası ile Sağlıklı Yaşıyorum'a gidiyordu; Atatürk'ü Tanımak, Duygularımı Tanıyorum, Geleneklerimiz, İletişim ve Sosyal İlişkiler üniteleri için paragraf sorusu yoktu.
- Eklenen: altı üniteye özgün, 4–5 cümlelik **34 paragraf** (`_TR_PAR2`: Atatürk 7, Duygular 7, Gelenekler 7, İletişim 6, Oyun 4, Sağlık 4). Her paragrafın ana fikri, konusu, parçadan çıkarılabilecek tek yargı ve parçayla çelişen yanlış yargıları var; yanlışlar parçayla doğrudan çelişir (belirsiz bırakılmadı).
- Ünite başına 5 kalıp (`_tf_p2_ana/konu/cikarim/oncul/akis_<ünite>`, toplam 30): ana fikir, konu, çıkarım, öncüllü çıkarım (zorluk 5) ve yeni **"anlatım akışını bozan cümle"** (numaralı cümlelerden biri başka alandan gelir; araya giren cümle yalnız tarih olayı ya da sağlık cümlesi olduğu için konu belirsizliği yok).
- Havuzda dikkat edilen hata: "Metnin yüzey anlamı" etiketi yalnız Oyun Dünyası'nın kazanımı olduğundan diğer ünitelerde akış sorusu reddediliyordu; etiket diğer ünitelerde "Çıkarım" yapıldı.
- Türkçe 5. sınıf havuzu 5258 → 6130. Sınav benzerlik testi (6×20): iç/arası tekrar 0, eksik soru 0, en çok aynı kalıp 5, cevap harfleri dengeli; run_checks 15/15.
- Sınır: ünite başına 4–7 paragraf var; öncüllü soru her paragraftan farklı yargı dizilimleri çıkardığı için benzer görünebilir. Daha fazla çeşit için yeni paragraf yazmak gerekir (`_TR_PAR2` listesine eklenir, başka kod gerekmez).
- Kararsız test düzeltildi: Fen `_ff_dh_isk_sirala` ailesi yetersiz yükseklik farkında %39 oranında soru üretmeyip `aile_taramasi` eşiğinde (80/120) arada kalıyordu; artık uygun 4 yapı bulunana kadar 60 kez dener (ardışık 2 koşuda 15/15).
- **Paragraf havuzu genişletildi (2026-11-28, devam):** `_TR_PAR2` 34 → **84 paragraf** (Atatürk 15, Duygular 15, Gelenekler 15, İletişim 15, Oyun 12, Sağlıklı 12). Yeni konular: Çanakkale, Büyük Taarruz/Zafer Bayramı, Soyadı Kanunu, kadınlara tanınan haklar, Orman Çiftliği, 10 Kasım; utangaçlık, merak, gurur, hayal kırıklığı, yalnızlık, pişmanlık; Nevruz, Hıdırellez, imece, ebru, keşkek, Ramazan, deyimler, Türk kahvesi; söz kesmeme, sırayla konuşma, yapıcı eleştiri, haberin doğruluğu, telefonda konuşma, grup çalışması; mendil kapmaca, beş taş, ip atlama, tombala, centilmenlik; su, diş bakımı, hareket, dengeli beslenme, güneşten korunma, ekran süresi, okul çantası. Yapısal denetim: şıklar tekil, parça 4–5 cümle, yanlış yargılar metinde geçmiyor.
- Türkçe 5. sınıf havuzu 6130 → 6482; ünite başına paragraf soruları 190–210; sınav benzerlik testinde tekrar 0, eksik soru 0. run_checks 15/15.
- Çalışma notu: kaynak dosya `/home/claude/app.py`; depodaki kopyaya yapılan düzeltmeler kaynağa da uygulanmalı (bir düzeltme bir kopyalamayla geri alındı, fark edilip yeniden uygulandı).
- Yeni paragraf eklemek için yalnızca `_TR_PAR2["<ünite>"]` listesine (paragraf, konu, ana fikir, 3 yanlış ana fikir, doğru çıkarım, 3 yanlış çıkarım) demeti eklenir; başka kod gerekmez.

## Hızlı Okuma Teknikleri (sol menü + ana sayfa kartı)
- Yeni modüller: `core/hizli` (saf mantık: metinler, puanlama, gelişim özeti, 14 günlük program) ve `ui/hizli` (sayfa). Rota: `hizli`; sol menüde "📖 Hızlı Okuma", ana sayfa araçlarında kart.
- **Ölç**: 9 özgün metin (3 düzey: 5. / 6-7. / 8-LGS), her metinde 4 anlama sorusu (ayrıntı, "söylenemez/verilmemiştir", çıkarım, ana fikir); doğru şık her zaman var, sırası karıştırılır. Okuma süresi sunucuda ölçülür, ekranda kronometre görünür. Çıktı: hız (kelime/dk), anlama %, **etkin hız = hız × anlama**. Gerçekçi olmayan hızlar (40–1200 dışı) kaydedilmez. Aynı düzeyde en uzun süredir okunmayan metin gelir.
- **Gelişimim ("neydik, ne olduk")**: ilk / son / en iyi ölçüm, değişim, trend (son 3 ölçüm vs önceki 3), çizgi grafikler, tablo. Kayıt `store.settings()` içinde `hz_log` (profil verisi).
- **Antrenman** (tarayıcıda çalışan JS araçları): Pacer/öbek okuma (vurgulu satır veya tek öbek flaş, hız ayarı, kademeli hızlanma, kendi metnini yapıştırma), Schulte tablosu, göz takibi, genişleyen satırlar. Günlük antrenman serisi `hz_days`.
- **Teknikler**: 8 ders kartı (kılavuzla okuma, iç ses, geri dönmeme, öbek okuma, ön okuma, soruyla okuma, ritim, göz sağlığı) + altın kurallar + sınıfa göre yaklaşık hız aralıkları (yön gösterici).
- **14 Gün**: ilk ölçüme göre kademeli (en fazla %30) pacer hedefi; 1-7-14. günler ölçüm; `hz_plan`.
- Test: `tools/tests/test_hizli.py` (içerik tutarlılığı, puanlama, özet, program). Arayüz Streamlit olmadan sahte Streamlit ile duman testinden geçti; JS araçları Chromium'da denendi (pacer kaydırma hatası bulunup düzeltildi). Gerçek Streamlit ekranında ayrıca bakılmalı.
- Öğretmen gözden geçirmeli: metinlerdeki olgular (Mimar Sinan, uyku süresi, mikroplastik) ve yaklaşık hız aralıkları.
- **Hızlı Okuma metinleri 9 → 24 (2026-11-29):** her düzeyde 8 metin (kelebek, mevsimler, dede bahçesi, bisiklet, penguen; Evliya Çelebi, kâğıt geri dönüşümü, çay, ses, okuma; yenilenebilir enerji, dijital ayak izi, antibiyotik, bilimsel yöntem, erteleme). Seçim "en uzun süredir okunmayan" olduğundan sekiz ölçüm boyunca aynı metin gelmez ve art arda tekrar olmaz; test bunu denetler. Yeni metin eklemek için `TEXTS` listesine kayıt yeterli. Metinler 108–190 kelime; hız kelime başına hesaplandığı için farklı uzunluklar karşılaştırmayı bozmaz. Öğretmen gözden geçirmeli (Evliya Çelebi, antibiyotik, kelebek "koza" ifadesi).
- **Hızlı Okuma metinleri 24 → 60 (2026-11-29):** her düzeyde 20 metin (düzey başına toplam 20 × 4 = 80 anlama sorusu). Aynı düzeyde 20 ölçüm boyunca metin tekrar etmez. Yeni konular: fil, ağaçlar, kış uykusu, gökkuşağı, el yıkama, ekmek, yunus, mıknatıs, 23 Nisan…; Göbeklitepe, peri bacaları, fotosentez, depreme hazırlık, Piri Reis, kuş göçü, mikroplar, mercan resifleri…; bütçe, yapay zekâ, buzullar, siber zorbalık, uzay çöpü, su ayak izi, çoklu görev, reklam okuryazarlığı, gönüllülük, dil, hareket ve beyin. Öğretmen gözden geçirmeli: tarih/olgu içeren metinler (Göbeklitepe yaşı, Piri Reis 1513, 23 Nisan 1920, Kapadokya jeolojisi).

## Günlük görev ekranı, ortak seri, haftalık özet, hata telafisi (2026-11-29)
- **📅 Bugün Ne Çalışayım?** (yeni sayfa `today`; sol menü + ana sayfa araçlarında ilk kart): `coach.daily_plan` her gün 15-25 dakikalık görev listesi kurar: Günlük Tekrar (vakti gelen soru), en zayıf 2 kazanım (yaprak test), hata telafisi, Zihinden Matematik hedefi, Hızlı Okuma (14 gün programı varsa bugünkü adım; yoksa haftalık ölçüm/antrenman). Biten görevler ✅ olur; ilerleme çubuğu, kalan süre ve seri gösterilir. Tamamlanma etkinlikten çıkarılır (yaprak/konu testi ≥5 soru, tekrar sayacı, Zihinden Matematik süresi, hz kayıtları, benzer soru çalışması).
- **Ortak seri:** `coach.streak()` artık sınav ve tekrarın yanı sıra Zihinden Matematik, Hızlı Okuma ve benzer soru çalışmasını da bir çalışma günü sayar (`other_days`). `streak(counts)` verilirse eski davranış korunur.
- **Yeni rozetler** (`coach.extra_badges`, Rozet sayfasında): 7 ve 30 gün seri, Hızlı Okuyucu, Okuma Gelişimi (%20), Tam Anlama, 14 Gün Okuma, Zihin Çırağı, Zihin Ustası, Tekrar Kahramanı, Hata Avcısı.
- **Veli/öğretmen haftalık özet:** Performans → Veli/Öğretmen Raporu'nda "Bu hafta bir bakışta" (çalışılan gün, sınav/soru, ort. başarı ve geçen haftaya göre değişim, seri, tekrar, Zihinden Matematik, okuma gelişimi). Haftalık PDF'e "Diğer çalışmalar" tablosu, okuma durumu ve çalışma sıklığı önerileri eklendi (`weekly_report_pdf(extra=...)`).
- **Yanlış sonrası benzer sorular:** Günlük Tekrar'da yanlış cevaptan ve Yanlış Arşivim'de her sorunun altında "🎯 Aynı tarzdan 3 benzer soru çöz": yapay zekâsız, aynı kalıptan farklı değerlerle (`ai.similar_questions`; kalıp yoksa aynı kazanımın havuz sorularından). Cevaplar kontrol edilir, açıklama gösterilir, 3/3'te arşivden çıkarma önerilir. Çalışma `sim_days` olarak sayılır (görev, seri, rozet).
- **Bulunan ve düzeltilen hata:** Günlük Tekrar ekranı `ai` adını içe aktarmadan kullanıyordu (`ui/study`); vakti gelen soru olduğunda sayfa hata verip çöküyordu. İçe aktarma eklendi. Ayrıca modül içi tanımsız ad taraması tüm modüllerde temiz.
- Hızlı Okuma günleri artık Türkiye saatine göre (`store._today`) kaydedilir; seri/görev hesabıyla tutarlı.
- Test: `tools/tests/test_gunluk.py` (17/17 run_checks). Arayüz sahte Streamlit ile duman testinden geçti (`today`, benzer soru formu, rozetler, haftalık özet); gerçek ekranda ayrıca bakılmalı. "Başla" düğmesi yaprak teste gider ama kazanımı önceden seçmez (kart açıklamasında hangi dersin/kazanımın seçileceği yazar).

## Rozet, sertifika ve kutlama (2026-11-29)
- **Rozetler 27 → 45:** soru sayısı (100 / 500 / 1000), Kusursuz Üçlü, Çok Yönlü, Yükselen Yıldız, seri kademeleri (3 / 14 / 100 gün), Hedef Avcısı, Kazanım Ustası (5) ve Kazanım Profesörü (20), Seviye 5 ve Efsane Seviye, Dakikada 200, Etkin 150, Bin İşlem, Tekrar Çırağı (`coach.new_badges`; önceki turdaki 10 araçlar arası rozetle birlikte).
- **Kilometre taşı sertifikaları:** Deneme Şampiyonu, Tam Puan, 30/100 Gün Seri, Okuma Gelişimi, 14 Gün Okuma, Zihin Ustası, Kazanım Profesörü, Efsane Seviye, Bin Soru Avcısı, Kusursuz Üçlü, Çok Yönlü ve tüm ders ustalıkları için Rozetlerim sayfasında PDF sertifika (`pdf_export.award_pdf`). Mevcut konu tarama / yaprak test (%85+, ≥8 soru) sertifikaları aynen duruyor; ad-soyad kutusu sayfanın üstüne alındı.
- **Kutlama:** yeni rozet ya da sertifika kazanılınca (sınav/oyun sırasında değil, sayfa çizildikten sonra) balonlar + sağ üstte bildirim + animasyonlu "🎉 Tebrikler!" penceresi (Rozetlerime git / Devam et). Her ödül yalnızca bir kez kutlanır (`bd_seen`, profil ayarı). İlk çalıştırmada mevcut kazanımlar sessizce işaretlenir; eski öğrenciye toplu kutlama çıkmaz. Tebrik penceresi `st.dialog` gerektirir; yoksa yeşil bir bildirim gösterilir.
- Test: `tools/tests/test_odul.py` (yeni rozetler, sertifika eşikleri, bir kez kutlama, PDF). Arayüz sahte Streamlit ile duman testinden geçti; gerçek ekranda ayrıca bakılmalı.

## Meydan okuma, sezon ve aile sıralaması (2026-11-29)
- **🏁 Meydan Okuma** (yeni sayfa `challenge`; sol menü ve ana sayfa araçları): `core/challenge` + `ui/challenge`. Hiçbir ek veri saklanmaz; her şey mevcut sınav geçmişi ve ayarlardan hesaplanır, bu yüzden geçmiş haftalar ve sezonlar da doğru görünür.
- **Haftalık meydan okuma:** her hafta (pazartesi-pazar, Türkiye saati) 3 hedef; 8 şablon sırayla döner (Düzenli Çalışan, Hata Avcısı, Çok Yönlü, Hız ve Zihin, Yüksek Hedef, Soru Makinesi, Tekrar Haftası, Okuma Haftası), ardışık haftalar aynı olmaz. Ölçütler: çalışılan gün, çözülen soru, test sayısı, %85 üstü test, tekrar, Zihinden Matematik, Hızlı Okuma, hata telafisi, farklı ders. Her hedefin yanında "Başla" düğmesi ilgili araca götürür. Üç hedef bitince +100 puan. Son 8 haftanın ✅/⬜ özeti.
- **Puan:** doğru 10, soru 2, tekrar 5, hata telafisi 10, Hızlı Okuma çalışması 20, Zihinden Matematik sorusu 1, çalışılan gün 15, haftalık bonus 100.
- **Aylık sezon:** her ay yeni sezon, puanlar sıfırdan. Basamaklar: 🥉 Bronz 500, 🥈 Gümüş 1500, 🥇 Altın 3000, 💎 Elmas 5000. Kalan gün, ilerleme çubuğu, geçmiş sezonlar ve Altın/Elmas sezonlar için PDF sertifika.
- **Aile sıralaması:** bu cihazdaki kayıtlı profillerin haftalık puanı (misafir hariç; yalnızca ad ve puan). Madalya, çalışılan gün, hedef sayısı, geçen haftaya göre fark ve "en çok gelişen"; eşit puan eşit sıra, puansızlar sırasız. Tek profil varsa ikinci profil açma önerisi gösterilir.
- **Yeni rozetler (+6, toplam 51):** İlk Meydan Okuma, Meydan Okuma Ustası (5 hafta), Meydan Okuma Efsanesi (12 hafta), Sezon Gümüşü / Altını / Elması. Ustası, Efsanesi, Altın ve Elmas sertifikalıdır. Hafta tamamlama ve sezon madalyası da kutlama penceresinde çıkar.
- **Kutlama güvenliği:** özellik ilk geldiğinde geçmiş haftalar/sezonlar toplu kutlanmasın diye `ch_init` ile sessizce "görüldü" işaretlenir (`coach.new_awards`).
- Bugün Ne Çalışayım? sayfasında haftalık meydan okuma ilerlemesi tek satır olarak görünür.
- Test: `tools/tests/test_meydan.py` (19/19 run_checks); tanımsız ad taraması temiz; arayüz sahte Streamlit ile duman testinden geçti, gerçek ekranda ayrıca bakılmalı.

## 5. sınıf soru sayıları ve eksik ünitelerin güçlendirilmesi (2026-11-30)
- Kapsam raporu yenilendi (`KAPSAM_RAPORU_5.md`). Ders toplamları (güncelleme öncesi): Matematik 18 674 · Fen 15 892 · Türkçe 6 481 · İngilizce 4 966 · Sosyal Bilgiler 4 358 · Din Kültürü 3 706. En ince üniteler: Sosyal "Teknoloji ve Sosyal Bilimler" 397 (şekilli %22), Sosyal "Ortak Mirasımız" 499, Din "Mimarimizde Dinî Motifler" 650.
- 7 yeni tablolu kalıp (her biri zor sürümüyle birlikte): Teknolojik ürün–alan–katkı, eski/yeni teknoloji eşleştirme, teknoloji kullanım davranışları, ortak miras ögesi–tür–açıklama, Anadolu'daki tarihî yerler, ortak mirası koruma davranışları (Sosyal); cami–yer–özellik (Din). Şıklar satır harfidir, cevap tabloda tek başına yazılmaz; doğru şık her zaman vardır.
- Havuz kurucusunda (`_CONTENT_TITLES`) bu tabloların satır içeriği yineleme anahtarına eklendi; aksi halde farklı içerikli sorular "aynı" sayılıp 3 ile sınırlanıyordu (ilk denemede +30 soru, düzeltmeden sonra +300).
- Sonuç: Ortak Mirasımız 499 → 860, Teknoloji ve Sosyal Bilimler 397 → 757, Mimarimizde Dinî Motifler 650 → 771. Sosyal 4 358 → 5 077, Din 3 706 → 3 827. run_checks 19/19; tutarlılık taramasında Sosyal/Din temiz.
- Öğretmen gözden geçirmeli: Selimiye/Süleymaniye/Eşrefoğlu/Divriği/Ayasofya açıklamaları, Göbeklitepe–Çatalhöyük–Alacahöyük–Efes–Nemrut–Truva eşleştirmeleri, ortak miras ögeleri (ebru, Nevruz, keşkek, Zeybek, Karagöz).

## Fen, İngilizce ve Sosyal Bilgiler için ek tablolu kalıplar (2026-11-30)
- **Fen Bilimleri (+11 kalıp, her biri zor sürümüyle):** hâl değişimi (olay–yön–ad), ısı yalıtımı örnekleri, büyüklük–birim–ölçü aracı, sürtünmeyi artıran uygulamalar, devre elemanı–rol–görev, elektrik tasarrufu, elektrik güvenliği, ışık kaynakları, atık–madde–geri dönüşüm, atık azaltma davranışları. Fen havuzu 15 892 → 17 106 (Kuvvet 1664 → 1919, İnsan ve Çevre 1289 → 1527, Elektrik 1619 → 1979, Işık 1827 → 1948, Madde ve Değişim 2562 → 2800).
- **İngilizce (+13 kalıp):** "Which sentence is NOT true?" tabloları (hayvan–yiyecek, hayvan–yetenek, hayvan–özellik, gezegenler, hava durumu, a/an/some, have got, okul kuralları, mustn't, sıklık zarfları, hayvan ağırlığı) ve iki tablolu okuma (evcil hayvan–yiyecek, şehir–hava). İngilizce 4 966 → 5 673; Life in Nature 405 → 669, Universe 440 → 583, World 481 → 603, School Life 890 → 1010, Personal Life 631 → 691.
- **Sosyal Bilgiler (+8 kalıp):** il–ekonomik faaliyet, ihtiyaç/istek, tasarruf, deprem anı davranışları, komşu devlet–konum–başkent, yardımlaşma, etkin vatandaş, demokrasi/cumhuriyet kavramları. Sosyal 5 077 → 6 038 (Evimiz Dünya 1047 → 1287, Yaşayan Demokrasimiz 878 → 1118, Hayatımızdaki Ekonomi 758 → 1116, Birlikte Yaşamak 779 → 900).
- **Yakalanan kural çatışması:** Ay/Güneş/Dünya konusunda tablo yasak (şekil kuralı `_TOPIC_RULES`); gök cismi/evre tablosu kalıbı bu yüzden %100 elendi, aile taraması ve bütünlük testi yakaladı, kalıp kaldırıldı. Bu konuya tablo değil `moon_*` şemaları gerekir.
- Yeni kalıplar `_mk_swap`/`_mk_behav` (Fen için `_FF_GENS` kaydı eklendi) ve `_mk_neg2`/`_mk_hop`/`_mk_cmp` ile üretilir; tablo başlıkları `_CONTENT_TITLES` listesine eklendi. Toplam 5. sınıf: Matematik 18 674 · Fen 17 106 · Türkçe 6 481 · Sosyal 6 038 · İngilizce 5 673 · Din 3 827. run_checks 19/19, tutarlılık taraması Fen/Sosyal/İngilizce temiz.
- Öğretmen gözden geçirmeli: komşu devlet başkentleri ve konumları, il–ürün eşleştirmeleri (Rize, Giresun, Malatya, Gaziantep, Antalya), deprem davranışları, İngilizce a/an/some ve sıklık zarfı tabloları.

## Fen: Hücre ve Hücre Organelleri güçlendirmesi (2026-11-30)
- 5 yeni tablolu eşleştirme (her biri zor sürümüyle): hücre yapısı–görev, yapı–bulunduğu hücre–görev, yapı düzeyi–tanım (hücre, doku, organ, sistem, organizma), sistem–organ–görev, organel–benzetme–görev. Hücre ve Yapı Düzeyleri 711 → 1191, Hücre Organelleri (Ek) 666 → 786. Fen toplamı 17 730.
- **Yakalanan hata (testle):** Üniteye ait kalıpların çoğu kazanım etiketi (`ITEM`) taşır, etiketsiz yeni kalıp `_item_scope` süzgecinde "etiketsiz = her kazanıma uyar" sayılır. Hücre ünitesinde mevcut etiketler ünite kazanım metniyle birebir eşleşmediği için süzgeç normalde boş kalıp yedek olarak tüm aileleri kullanıyordu; etiketsiz yeni aileler eklenince yalnızca onlar kaldı ve 12 soruluk sınav 7–8 soruya düştü (`kazanim_kapsami` testi). Çözüm: yeni ailelere mevcut hücre ailelerinin etiketi verildi (zor sürümler dahil).
- Kural: yeni kalıbı kazanım etiketi (`ITEM`) olan bir ünite için ekliyorsan aynı etiketi ver; ünite kapsam süzgecinin etkisini `kazanim_kapsami` testi ve bu notlar yakalar. Bilinen önceden var olan durum: Destek ve Hareket Sistemi'nde süzgeç 20 aileden 3'ünü tutuyor (yedek olarak tümünü kullanıyor; sınavı etkilemiyor).
- run_checks 19/19. Öğretmen gözden geçirmeli: sistem–organ–görev ve organel benzetmeleri.

## 2026-11-30 — Türkçe tablolu aileler
- Geleneklerimiz, İletişim ve Sosyal İlişkiler, Atatürk'ü Tanımak ve Duygularımı Tanıyorum için 14 yeni tablolu aile: halk oyunu–yöre, el sanatı–malzeme, yemek–yöre, deyim–anlam, atasözü–ders, misafirperverlik, bayram gelenekleri, empati, olumlu dil, komşuluk, aile içi iletişim, millî bayramlar, tören davranışları, öfke yönetimi.
- Türkçe havuzu 6481 → 6626 soru; şekilli/tablolu oran %39 → %40. 19/19 test geçti.
- Öğretmen kontrolü önerilir: yöre–halk oyunu, yöre–yemek eşleştirmeleri ve atasözü dersleri.

## Din Kültürü: Namaz, Peygamber Kıssaları, Allah İnancı davranış tabloları (2026-11-30)
- 4 yeni tablolu davranış kalıbı (her biri zor sürümüyle): abdest alırken davranışlar, namaza hazırlık/namazdaki davranışlar, peygamberlerden örnek alınan davranışlar, dua ederken davranışlar. Şıklar satır harfi; doğru şık her zaman var.
- Din havuzu 3 822 → 4 198. run_checks 19/19, tutarlılık taraması temiz.
- Öğretmen gözden geçirmeli: abdest ve namaz adabı maddeleri, peygamber örnekleri.

## İngilizce Family Life: ek tablolu kalıplar (2026-11-30)
- 6 yeni kalıp (zorluk 4): "NOT true" tabloları (şimdiki zaman işler, hobiler, günlük rutin/kalkış saati, temizlik günleri) ve iki tablolu okuma (hobi→yer, iş→oda). Doğru cümleler tablodan türetilir; yanlış cümle tabloyla çelişir.
- Family Life 807 → 1096 soru, 30 → 38 aile. İngilizce toplamı 5 956. run_checks 19/19.

## Fen: Destek ve Hareket kazanım süzgeci düzeltmesi (2026-11-30)
- Sorun: Bu ünitenin 16 kalıbı "Kemik, eklem ve kas yapıları" etiketini taşıyordu; müfredattaki kazanım metni ise "Destek ve hareket sistemi: kemik, eklem ve kas". Etiket eşleşmediği için kazanımlar seçilince `_item_scope` yalnızca 3 kalıbı (sağlık) tutuyordu; diğer 16 kalıp dışarıda kalıyordu.
- Düzeltme: kalıplar müfredattaki dört kazanıma ayrı ayrı bağlandı (`_DH_ITEM`). Tüm kazanımlar seçilince 19/19 kalıp tutuluyor (önce 3). "Kasların çalışması" tek başına seçilirse yalnız `_ff_dh_kas_tab` kalıyor; bu kazanım için ek kalıp yazılabilir.
- run_checks 19/19.
- Çalışma notu: havuz/test çalıştırmaları /tmp'de `dm_pkg_*` klasörleri bırakıyor (binlerce); disk dolmuştu. Temizlik: `find /tmp -maxdepth 1 -name 'dm_pkg_*' -print0 | xargs -0 rm -rf`.
- **Disk dolmasına karşı otomatik temizlik (2026-11-30):** `tools/build_pool.load_pkg` artık her çalıştırmanın geçici `dm_pkg_*` kopyasını süreç bitince siler (`atexit`) ve 1 saatten eski artıkları açılışta temizler. Test sonrası /tmp'de 0 klasör kalıyor (önceden her çalıştırma ~3 MB bırakıyordu, binlerce birikmişti).

## Yeni kalıp denetleyicisi (2026-11-30)
- `python tools/kalip_denetle.py <kalıp|önek_> [--sinif 5] [--n 200] [--html cikti.html]`: yeni yazılan kalıbı sınava/havuza girmeden önce denetler: kayıt/yinelenen ad, üretim başarısı, yapı ve kalite kapıları, cevap sızıntısı, hangi ünitelere yönlendiği ve konu denetiminden geçip geçmediği, kazanım etiketi (ITEM) ve ünite kapsam süzgecinin etkisi (tüm kazanımlar ve tek tek), havuz yineleme anahtarı (`_CONTENT_TITLES` eksik mi), cevap harfi dengesi, zor sürüm kaydı. `--html` ile tablo/şekilli örnekler gözle incelenir. Hata varsa çıkış kodu 1.
- İlk çalıştırmada bulunan hata: Türkçe `_tf_gn_*` kalıplarının "gelenek" anahtarı Oyun Dünyası ünitesine de uyuyordu ("Geleneksel çocuk oyunları"); anahtar "gelenek ve görenek" yapıldı. Fen `_ff_dh_kas_tab` tablo başlıkları `_CONTENT_TITLES`'a eklendi.
- Not: `_ff_dh_oncul` ve `_ff_dh_dogru` için denetleyici "yineleme anahtarı içeriği ayırt etmiyor" uyarısı veriyor (öncül/doğru ifade tipi; havuzda az soru kalıyor). Henüz ele alınmadı.
- Yeni kalıp yazarken: yazdıktan sonra çalıştır, sıfır hata/uyarı hedefle.

## Gece havuzunun sessiz küçülmesi: eksik içerik başlıkları + yineleme anahtarı (2026-12-01)
- **Bulgu:** Gece botu havuzu yenilerken Fen "Hücre ve Yapı Düzeyleri" 1191 → 747'ye düşürmüştü (tablolu kalıplar 60 → 6 soru). Neden: `tools/build_local_pool.py` içindeki `_CONTENT_TITLES` listesinde 30 tablo kalıbının başlığı yoktu (Sosyal 14, Fen 14, Din 1 ve Hücre kalıpları; eski bir kopya listeyi ezmişti). Başlık listede yoksa satır içeriği farklı sorular "aynı" sayılıp kalıp başına ~3 soruya iniyor.
- **Düzeltme:** 30 başlık eklendi. Yeni test `tools/tests/test_icerik_basliklari.py` (run_checks 20/20): her `_mk_swap`/`_mk_behav` başlığı listede olmalı; eksikse push edilmez.
- **Yineleme anahtarı (`_bkey`):** şekilsiz, metinsiz sorularda anahtar yalnızca soru kökünün ilk 70 karakteriydi. Öncüllü (I. II. III.) ve "doğru ifadeyi seç" (cevap tam cümle) sorularında artık öncüller / doğru ifade de anahtara giriyor. Fen `_ff_dh_oncul` 21 → 60, `_ff_dh_dogru` aynı şekilde genişledi.
- **Sonuç (5. sınıf):** Fen 18 271 · Sosyal 6 526 · Din 4 461 · Türkçe ve İngilizce yeniden kuruldu; Destek ve Hareket 1 042 → 1 107, Hücre ve Yapı 747 → 1 228. Tutarlılık taraması temiz (Fen'de güncel kapıdan geçmeyen 1 soru; ayrıca bakılacak: `_ff_yn2_yay`, üretimde %18 elenen bir kalıp).
- **Ders:** `tools/` altındaki dosyaları `/home/claude/tools` ve depo arasında kopyalarken eski sürüm yeni olanı ezebilir; kaynak dosyayı depoda düzenleyip diğer yöne kopyala.

## 2026-12-01 · Fen `_ff_yn2_yay` kapı notu
- `Yayın uzaması` tablo başlığı `_CONTENT_TITLES`'a eklendi.
- Taramadaki tek "kapı" kaydı incelendi: soru içeriği doğru (ör. 6 − 2 = 4 cm); `_norm_q` ikinci kez çalıştığında şık sıralama/karıştırma rastgeleliği yüzünden ~%3 oranında elenebiliyor (sızıntı, şekil uyumu ve ölçü aleti kapıları geçiyor). Çalışma anında elenmesi zararsız; hata değil, idempotentlik farkı.

## 2026-12-01 · MAT.5.4.2 (birim karelerden alan) ek kalıplar
- Yeni şekilli kalıplar (ızgara şekli, her değer şekilde yazılı): `_mf_gv_izg_fark` (iki dikdörtgenin alan farkı), `_mf_gv_izg_iki` (iki parçanın toplam alanı), `_mf_gv_izg_enbuyuk` (A/B/C'den en büyük alan), `_mf_gv_izg_kare2` (kare başına 2–5 cm²).
- Kazanım kodu `_MF_ITEMCODE`'a bağlandı; `kalip_denetle` dördü için 0 hata/0 uyarı; testler 20/20.
- MAT.5.4.2: 249 → 282 soru, 7 → 11 kalıp. Matematik havuzu 18756.
- Not (önceden var): `tutarlilik_taramasi` Matematik'te ~1730 "sayı-şekilde-yok" kaydı veriyor (`_mf_market`, `_mf_yn_bilet`, `_mf_poly_set`…); yeni kalıplar bunda yok.

## 2026-12-01 · MAT.5.4.3 (alan↔çevre) ek kalıplar
- Tablolu üç kalıp: `_mf_tab_alan_enkisa` (alanı sabit dikdörtgenlerden en kısa/uzun çevre), `_mf_tab_cevre_enbuyuk` (çevresi sabit dikdörtgenlerden en büyük alan), `_mf_tab_alan_hangisi` (alanı verilen dikdörtgeni tablodan bulma). Soruda geçen her değer (aranan alan/çevre) tablo başlığında da yazılı.
- `kalip_denetle`: üçü de 0 hata/0 uyarı; testler 20/20. MAT.5.4.3: 262 → 277 soru, 8 → 11 kalıp.

## 2026-12-01 · İngilizce ek bilgi maddeleri
- `_EFACTS_EXT3`: 5. sınıf İngilizce'ye 28 yeni madde (School places, Mustn’t, Can’t, National days, School rules, Question tags, Body parts, Appearance, Family members, Countable/uncountable). Etiketler `_EFACTS` konu adlarıyla aynı olduğundan kazanım sırasına otomatik bağlanır.
- `test_butunluk` iki yinelenen maddeyi yakaladı (School places, Body parts), çıkarıldı. İngilizce havuzu ~6223 → ~6260; tarama temiz, testler 20/20.
- Not: kapsam raporundaki "ince alt konu" satırları (question words, modals, plurals, vocabulary, weather…) belirli kalıpların kendi `topic` etiketlerinden gelir; bu maddeler genel bilgi kalıplarını besler, o satırları değiştirmez. O satırlar için ilgili kalıba içerik eklenmeli (sonraki iş).

## 2026-12-01 · İngilizce ince alt konu kalıpları genişletildi
- Neden ince kalıyordu: kalıplar 4–10 öğelik listelerden seçiyordu; şıklar değişse de soru kökü aynı kaldığı için havuzda 3–10 soruya iniyordu.
- Genişletilen listeler: `_en_weather` 4→15, `_en_wh` 6→18, `_en_modal` 7→20, `_en_plural` 10→22, `_en_tag` 8→22 (+soru eki havuzu), `_PLACE` 8→17, `_FAM` 6→13, `_ADJ` (karşılaştırma/üstünlük) 9→17.
- Havuz alt konu satırları: weather 4→15, question words 6→18, modals 7→20, plurals 10→22, question tags 8→19, places 8→17, family members 6→12, superlatives 10→18. İngilizce havuzu ~6360.
- Düzeltme: `_mf_cem_yaricap` kazanım koduyla eşlenmemişti (MAT.5.3.1 kardeşleriyle aynı yapıldı); gece havuzunda 5.3.5-7 ünitesine sızıp `test_konu_saflik`'ı düşürüyordu.
- Bilinen dalgalanma: `test_aile_taramasi` içindeki `_ff_yn2_ampul` (Fen) rastgele üretimde ara sıra ret eşiğini aşıyor; tekrar çalıştırınca geçiyor.

## 2026-12-01 · İngilizce: kalan ince konular
- `_en_much` (Countable/Uncountable) 8 → 26 öğe; `_CAT` (Vocabulary/odd one out) 8 → 16 grup (sebze, meslek, ulaşım, vücut, spor, oda, hava, mobilya).
- `_en_yn_natday`: 3 yeni soru türü (hangi ay, takvimde ilk/son, hangisinden sonra); tablodaki tarihlerden çıkarılır. 8 → 17 farklı soru.
- Yeni kalıp `_en_prep_tab` (Prepositions of place, "WHERE ARE THEY?" tablosu): tablodaki konum soruda yazılı değil, şıklar aynı yerin farklı edatları. `_CONTENT_TITLES`'a başlık eklendi. `_vy_wrap_en` sarmalayıcısı "picture" ibaresi eklediğinden (şekil tablo) bu kalıpta kullanılmadı.
- `tools/build_local_pool.py`: `topic == "Vocabulary"` için `_bkey` ve `_mask` cevap sözcüğünü de içerir (kök sabit olduğundan 3 soruya iniyordu; şimdi ünite başına 36–60).
- Sonuç: Vocabulary 3 → 36–60 (4 ünite), national days 8 → 17, countable/uncountable 8 → 26, prepositions of place 15 → 75. İngilizce havuzu ~6715. Testler 20/20.
- Not: `_en_odd` (Vocabulary) birden çok üniteye giriyor ve genel kelime gruplarını içeriyor (ünite-özel değil); ünite-özel kelime listesi istenirse kalıp bölünmeli.

## 2026-12-01 · "sayı-şekilde-yok" taraması netleştirildi
- İnceleme: Matematik'te ~1730 kaydın 42 ailedeki örnekleri tek tek okundu. Neredeyse tamamı yanlış alarm: sorulan değer (51. adım, 0,3'ü gösteren nokta), şekilde çizilen adet (8 kutu, 6 bölge), hikâyedeki öncül (130 TL'si olan Can) ve binlik ayraç parçaları ("1 000" → "000").
- `tools/tutarlilik_taramasi.py` iki kademeye ayrıldı: **`ölçü-şekilde-yok`** (birimli sayılar: cm, m, kg, g, L, N, °, derece… şekilde/tabloda/şıklarda yoksa; proje kuralının asıl hedefi) ve **`bilgi:sayı-şekilde-yok`** (yalnızca bilgi; `kalip_denetle` ve hata sayımı dışında). Bilinen istisnalar: 0/90/180/360° sabitleri, yay çiziminde her cisimde yazan "100 g", "1 kg = 10 N" bilgisi, "…asılırsa/eklenirse/ölçülecek" gibi varsayımsal sorulan değerler.
- Gerçek eksik bulundu ve düzeltildi: daire grafiklerde toplam yalnızca metindeydi → başlığa eklendi (`_ff_cv_pie`: "… · toplam 200 kg", `_mf_vt_pie_kac`: "… · toplam 200 öğrenci"). Fen ve Matematik havuzu yenilendi.
- Sonuç: `ölçü-şekilde-yok` Matematik 0, Fen 0. Kalan "kapı" kayıtları: Fen `_ff_yn2_yay` ve Matematik `_mf5_ort_azalan` (tablolu, ilk dört adımlı örüntü) için birer soru; `_norm_q` ikinci kez çalışınca şık karıştırma rastgeleliğiyle elenebiliyor, soru içeriği doğru.

## 2026-12-01 · Otomatik içerik doğrulama (öğretmen incelemesi gerektirmez)
İki katman:
1. **Çelişki dedektörü (yapay zekâsız, her tarama/gece bakımında):** `tutarlilik_taramasi.py` artık havuz içi çelişkileri arar — `çelişki-aynı-soru` (aynı soru + aynı şıklar + aynı şekil/metin, farklı doğru cevap) ve `çelişki-ifade` (aynı okuma metniyle aynı ifade bir soruda doğru, başka soruda yanlış). Şu an 5. sınıf havuzunda bulgu 0. Testi: `test_celiski.py`.
2. **Bağımsız model ile gece doğrulama (`tools/oto_dogrulama.py`):** `build_pool.yml` içinde `verify_bank`'ın ardından (mevcut GitHub secret anahtarlarıyla, ek kurulum yok) çalışır. Her kalıptan örnek sorular cevap gösterilmeden uygulamadaki çapraz model doğrulayıcıya (`ai.verify_questions`, şekil verisi JSON olarak verilir) çözdürülür; reddedilen soru farklı model/anahtarla ikinci kez denenir, iki geçişte de reddedilirse "kesin hatalı" sayılır.
   - Kesin hatalı soru–cevap çifti `pool/oto_dogrulama.json` → `bad` → havuz kurucusu (`build_local_pool.py`) `bad_keys` olarak okur; bir daha havuza girmez.
   - Kalıp en az 5 örnekte ve ≥%60 oranında hatalıysa ve **şekil çizmiyorsa** (metin/tablo) 14 gün karantinaya alınır (`skip_fam`); süre dolunca yeniden örneklenir. Şekilli kalıplarda doğrulayıcı görseli yorumlamada yanılabileceğinden yalnızca rapor yazılır.
   - Hata görülen kalıp ertesi gece yoğun örneklenir (karar 1–2 gecede); her kalıp ilk turda ~10 gecede bir kez denetlenir (günde 240 soru).
   - Rapor: `YEREL_DOGRULAMA_RAPORU.md` (denetlenen/doğrulanan/hatalı, karantinadaki kalıplar, hata oranı yüksek kalıplar ve örnek soru).
   - Anahtar yoksa sessizce atlar; adım `continue-on-error`. Mantık sahte doğrulayıcıyla `test_oto_dogrulama.py` ile sınandı (gerçek model çağrısı sandbox'ta yapılamadı; ilk gerçek çalışma GitHub'da gece olacak).

## Matematik/geometri: şekil ağırlıklı soru seçimi
- İstek: Matematikte, özellikle geometride sorular görsel ağırlıklı olsun.
- `pool_questions` (app.py): geometri ünitelerinde (Tema 3/4, MAT.x.3/4) şekilsiz sorular sınavda en fazla ~%12 (`_GEO_TEXT_SHARE`) yer alır; şekilli sorular yetmezse kota gevşer (2. tur). Şekil tercihi `kullanım sayısı` sıralamasından ÖNCE uygulanır (önceden az kullanılmış şekilsiz sorular öne geçiyordu). Şekilli kalıplara kalıp-başına üst sınır 2 kat gevşetildi.
- Ölçüm (5. sınıf havuzu, 60 sınav/ayar): şekilli oran Tema 3: %46-71 → %87-95; Tema 4: %49-71 → %75-93.
- Şekle bağlı kuralları (metindeki değerler şekilde) değiştirmedi; yalnız seçimi etkiler.
- Sıradaki olası iş: en büyük şekilsiz geometri kalıplarını (`_mf_dg_alet`, `_mf_aci_siniflama`, `_mf_cevre_say` vb.) şekilli hale getirmek.

## API sağlayıcı önceliği
- İstek: Gemini ve Groq sona kalsın, en son Gemini.
- `multi_pool_generate` sıralaması artık: ek sağlayıcılar (Cerebras, OpenRouter, Mistral, SambaNova, NVIDIA, GitHub) → Groq → en son Gemini. Her kademe içinde en hızlı model önce, hepsi soğumadaysa/başarısızsa bir sonraki kademeye düşer.
- Doğrulayıcı (`verify_questions`) ve üretim aynı havuzu kullandığından sıra her ikisi için de geçerli; üretici sağlayıcı doğrulayıcıdan hariç tutulmaya devam eder.

## Etiketsiz (yapay zekâ kaynaklı) Matematik kayıtları
- `tools/build_pool.write_pool`: Matematik kaydında `kz` boşsa `topic` içindeki tek kazanım kodu (MAT.x.y.z) `kz` olarak doldurulur; böylece kayıtlar ünite/kazanım süzgecine ve kapsam raporuna girer. Mevcut 5. sınıf havuzu bir kez dönüştürüldü (2 kayıt).
- Konu dışı çıkan 1 kayıt (MAT.5.1.1 altında gram→kg) havuzdan çıkarıldı ve `data/bad_keys.json`'a eklendi.
- 6. sınıf Matematik'te 402 etiketsiz kayıt var (bu çalışmanın kapsamı dışı).

## Yapay zekâ ile soru üretimi kapatıldı
- `build_pool.yml`: "Havuzu üret" (build_pool.py) ve "Matematik şablonlarını üret" (build_templates.py) adımları kaldırıldı. Havuz yalnız yerel kalıplardan (`yerel_havuz.yml`, 03:30) dolar.
- Gece 04:00 işinde kalanlar: bilgi bankası doğrulaması, yerel havuzun otomatik doğrulaması (bağımsız model), şekil-metin denetimi, kayıt.
- API anahtarları yalnız doğrulamada kullanılır (kota tasarrufu). Canlı uygulamadaki yapay zekâ yolu bu değişiklikten etkilenmez.

## Depo büyümesini azaltma
- Sorun: havuz her gece rastgele yeniden üretilip commit'leniyordu (~5 MB sıkıştırılmış, git'te sıkışmıyor); depo 10 günde ~200 MB oldu (~20 MB/gün).
- `yerel_havuz.yml`: zamanlama günlükten HAFTALIĞA (pazar 03:30 TR) çekildi. `app.py`/`build_local_pool.py` değişince çalışması korundu (kod–havuz tutarlılığı için) — sık push, sık havuz commit'i demektir.
- `tools/havuz_temizle.py` (yeni) + `build_pool.yml` adımı: doğrulamada kesin hatalı bulunan soru–cevap çiftleri havuzdan HEMEN silinir (haftalık yenilemeyi beklemez); yalnız değişen ünite parçaları yeniden yazılır.
- Bekleyen karar: geçmişi küçültme (force-push) — kullanıcı onayı gerekir.

## Gece işlerinin sessiz bozulmasını yakalama
- `tools/oto_dogrulama.py`: her çalışma `pool/oto_dogrulama.json` içine `gecmis` (son 30 gün: denetlenen/doğrulanan/hatalı/ulaşılamayan, anahtar var mı) yazar; anahtar yokken de kayıt düşer.
- `tools/gece_saglik.py` (yeni) + `tools/tests/test_gece_saglik.py`: adım sonuçlarını ve geçmişi değerlendirir, `GECE_SAGLIK.md` yazar. CİDDİ sayılanlar: doğrulama hiç/bugün çalışmadı, API anahtarı yok, ulaşılamayan > %50 (anahtar/kota bitti), oto-doğrulama adımı hata verdi. Bilgi bankası/şekil/temizleme adımı hatası uyarıdır.
- `build_pool.yml`: adımlara `id` eklendi; sağlık adımı `always()` çalışır, raporu kaydeder, sorun varsa en sonda iş akışını kırmızı bırakır (GitHub e-postası gelir). `continue-on-error` yüzünden önceden görünmeyen arızalar artık görünür.

## Bağımlılık sabitleme
- `requirements.txt`: ana sürüm üst sınırları (matplotlib<4, numpy<3, pandas<4, reportlab<6, requests<3, pypdf<7, altair<7, streamlit<2); groq/google-genai yalnız alt sınır (güncel ana sürümlerini doğrulayamadık).
- Dört iş akışı artık aynı `requirements.txt`'ten kurar (streamlit hariç; arayüz işi dahil eder) — tek kaynak. Her çalışmada kurulan gerçek sürümler iş özetine (`pip freeze`) yazılır.
- Yerel doğrulama ortamındaki sürümler (matplotlib 3.11, numpy 2.5, pandas 3.0, reportlab 5.0, pypdf 6.17) sınırlara uyar ve testler bu sürümlerle geçer.
- Sonraki adım: iş özetindeki sürümler görülünce groq/google-genai/altair/streamlit için tam sürüm sabitlenebilir.

## Oyun Köşesi (Araçlar'a 5 oyun)
- Yeni sayfa `oyun` (modül `ui/oyun`, `app.py`): Araçlar'da "🎮 Oyun Köşesi" kartı + yan menüde düğme. Oyun seçimi radyo düğmesiyle; yalnız seçilen oyun yüklenir.
- Oyunlar `games/` klasöründe bağımsız, çevrimdışı çalışan HTML/JS dosyalarıdır (sunucu yükü yok; rekorlar tarayıcıda saklanır; dış bağlantı yok): `sudoku.html`, `labirent.html`, `2048.html`, `hafiza.html`, `yilan.html` + ortak `_ortak.css/_ortak.js` (15 dk oyundan sonra mola uyarısı).
- **Sudoku:** 4×4, 6×6, 9×9 (kolay/orta/zor); her bulmaca BENZERSİZ çözümlü üretilir; not, ipucu, hata gösterme, zamanlayıcı, rekor.
- **Labirent Yutkun (Pac-Man tarzı):** özgün karakter (yeşil yutkun) ve düşmanlar (dikenli mikroplar); her seviyede rastgele labirent (hepsi bağlı, çıkmaz sokak yok); güç topu, can, seviye, hızlanma; ok tuşu/WASD/kaydırma/yön düğmeleri.
- **2048**, **Hafıza Kartları** (işlem↔sonuç, kesir↔ondalık, resim), **Yılan** (duvardan geçme seçeneği).
- Test: `tools/tests/test_oyunlar.py` (kablolama + dosyalar her ortamda; Playwright varsa tarayıcıda: sudoku benzersizliği, 2048 kuralları, hafıza eşleşme doğruluğu, yılan çarpışmaları, labirent bağlantısı/çarpışma/seviye geçişi).
- Streamlit sandbox'ta çalıştırılamadı; sayfa kablolaması sahte streamlit ile test edildi, ilk gerçek açılışı kullanıcı kontrol etmeli.

## Oyunlarda tam ekran
- `games/_ortak.js` + `_ortak.css`: her oyunun sağ üstünde "⛶" düğmesi. Tıklayınca (1) oyun penceresi (iframe) üst sayfada tüm ekranı kaplar — iPhone dahil her telefonda çalışır, kapsayıcıların dönüşüm/taşma ayarları geçici kaldırılıp çıkışta geri yüklenir; (2) tarayıcı destekliyorsa ayrıca gerçek tam ekran modu da denenir. "✕" veya Esc ile çıkılır; ekran döndürülünce yükseklik yeniden ayarlanır; çentik/güvenli alan boşlukları korunur.
- `tools/tests/test_oyunlar.py`: Streamlit'in iframe ayarlarını (srcdoc, sandbox, dönüşümlü üst kapsayıcı) taklit eden sayfada 5 oyunun tam ekranı: sayfayı kaplıyor mu, çıkınca eski boyuta dönüyor mu.
- Not: gerçek Streamlit sayfasında denenmedi (sandbox'ta Streamlit çalışmıyor).

## Oyunlarda tam ekran — Streamlit tarafına taşındı (düzeltme)
- Önceki sürüm (oyun penceresini üst sayfadan genişleten iframe hilesi) gerçek Streamlit sayfasında ekranı kaplamadı. Kaldırıldı.
- Yeni: Oyun Köşesi'nde "⛶ Tam ekran oyna" düğmesi. Tam ekran modunda (`oyun_tam`): Streamlit başlığı, yan menü ve kenar boşlukları CSS ile gizlenir, oyun penceresi `100dvh` yüksekliğe uzatılır (kaydırma açık), sağ üstte "✕" çıkış düğmesi bulunur. Seçili oyun (`oyun_cur`) tam ekrana geçince ve çıkınca korunur (Streamlit görünmeyen radyo durumunu sildiği için ayrıca saklanır). Not: modda oyun baştan başlar.
- Oyun içindeki "⛶" düğmesi yalnız oyun bağımsız açılınca (ör. yeni sekme) gerçek tarayıcı tam ekranı için görünür.
- Test: `test_oyunlar.py` sahte streamlit ile normal/tam ekran davranışını (CSS, çıkış düğmesi, seçici gizleme, seçilen oyunun korunması) doğrular. Gerçek Streamlit'te hâlâ denenemedi.

## Tam ekran düzeni (alttaki boşluk / üstte sıfır yanaşma)
- `games/_ortak.css/_ortak.js`: tam ekran modunda gövde esnek sütun: üstte çentik-duyarlı nefes payı (≥22 px), altta güvenli alan; içerik `space-evenly` ile dikeyde dağıtılır; yön düğmeleri büyütüldü. Tahtalar (`data-board`) boş yüksekliğe göre otomatik boyutlanır (taşmaz, ekran döndürülünce/yeniden boyutlanınca yenilenir); Hafıza kartları boş yüksekliği doldurur; sudokuda ipucu metni gizlenir.
- Streamlit tarafı: tam ekran CSS'ine `stBottom` de gizlenenlere eklendi.
- Test (`test_oyunlar.py`): 390×700 ekranda beş oyun için dikey taşma yok, üst boşluk ≥16 px, alt boşluk ≤70 px.

## Tam ekran: üst boşluk artırıldı
- Üst nefes payı 22 → 52 px (çentik varsa +44 px); Streamlit "✕" düğmesi başlıkla aynı hizaya (üstten ≥46 px) alındı. Test: üst boşluk ≥44 px.

## Üst boşluk artırıldı + yanlışlıkla basmaya karşı onay
- Tam ekran üst nefes payı 52 → 68 px (çentik +58 px), Streamlit "✕" düğmesi buna göre (≥62 px).
- `_ortak.js` `guardTap`: oyun sürerken "Yeniden başla" (labirent) / "Yeni oyun" (sudoku, 2048, hafıza) ilk dokunuşta turuncu "Emin misin? Tekrar dokun" olur; 3 sn içinde ikinci dokunuş işlemi yapar, aksi halde eski haline döner. Oyun başlamamış/bitmişse onay istenmez. Labirentte düğme çubuğu yön tuşlarından 26 px uzaklaştırıldı.
- Test: labirent ve 2048'de ilk dokunuş sıfırlamıyor, ikincisi sıfırlıyor; başlamamış oyunda onay yok.

## 6. oyun: Zıpzıp Macera (yan kaydırmalı platform oyunu)
- İstek: "Süper Mario da ekleyelim mi". Mario karakteri/görünümü/adı korunan bir çalışma olduğundan kullanılmadı; aynı türde ÖZGÜN bir oyun yazıldı: `games/platform.html` (tilki "Zıpzıp", yengeç düşmanlar, yıldızlar, "?" bloklar, çukurlar, bitiş bayrağı).
- Kontroller: ok tuşları/WASD + Boşluk/↑ (basılı tutunca yüksek zıplama), telefonda ◀ ▶ ve büyük ZIPLA düğmesi; kenarda kısa süre zıplama izni (coyote) ve erken basmayı hatırlama (buffer); can düşünce son güvenli yerden devam, kısa dokunulmazlık.
- Seviyeler tohumlu rastgele üretilir (aynı tohum = aynı seviye), seviye ilerledikçe uzar ve yengeçler hızlanır. Adil tasarım: yengeçler zemin parçasının kenarlarından ≥2 kare içeride dolaşır; platformlar parça uçlarından ≥3 kare uzak (çukurdan zıplarken kafa çarpıp zıplama kısalmasın). Bu iki düzeltme otomatik oyuncuyla bulundu: çukur ölümleri 24 seviyede 295 → 3'e indi, 24/24 seviye bitirilebilir.
- Oyun Köşesi'ne eklendi (`_GAMES` 6 oyun); tam ekran düzeni, "Yeniden başla" onayı ve mola uyarısı ortak koddan gelir.
- Test (`test_oyunlar.py`): tohum tekrarlanabilirliği, 16 seviyenin otomatik oyuncuyla bitirilmesi, "?" blok yıldız verir, yengeç üstten ölür/yandan can azaltır; tam ekran düzeni 6 oyunda.

## Oyun Köşesi kart menüsü
- Oyun Köşesi açılınca 6 oyun renkli KART olarak (2'şerli, telefonda da yan yana) görünür: büyük simge, ad, açıklama, "▶ Oyna". Karta basınca oyun açılır; oyun ekranında "⬅ Oyunlar" (menüye dönüş) ve "⛶ Tam ekran oyna" düğmeleri vardır. Eski yatay radyo düğmesi (telefonda taşıp oyunları gizliyordu) kaldırıldı; seçim artık `oyun_cur` oturum durumunda.
- Araçlar ana sayfasında "🎮 Oyun Köşesi" kartı 12. sıradan 2. sıraya (Bugün Ne Çalışayım? yanına) alındı.
- `_GAMES` kayıtları: (kimlik, simge, ad, açıklama, yükseklik, kart rengi).
- Test: sahte streamlit ile menüde 6 kart + Oyna düğmeleri + oyun penceresi yok; oyun görünümü; geçersiz kimlik menüye döner; tam ekran yalnız oyun seçiliyse.

## 4. sınıf kaldırıldı
- Sınıf kartı, `GRADE_LABELS`, müfredat verisi (`C["4"]`), MEB okuyucu programları, sınıf seçicileri (Zihinden Matematik, Hızlı Okuma, Yaprak Test), olimpiyat ve doldurma döngüsündeki 4. sınıf izleri silindi.
- `data/meb_curriculum.json` içinden `4|Sosyal Bilgiler` kaydı çıkarıldı. Havuzda 4. sınıf dizini yoktu.
- Geri almak için geçmiş commit'ler yeterli (git geçmişinde duruyor).

## Günlük Motivasyon
- Araçlar ve sol menüye "🌟 Günlük Motivasyon" eklendi: tarihe göre değişen mesaj, çalışma ipucu, üç minik görev, "Başka mesaj" düğmesi. Tamamen çevrimdışı.
- Ana sayfadaki sürüm satırı "2026-12-04 · motivasyon" oldu (yayının güncel olup olmadığını anlamak için).

## Fen: şekilsiz ölçüm soruları
- Fen havuzunda ölçülen değer içeren şekilsiz soru taraması: 18.260 sorudan yalnızca 6 gerçek ihlal (diğer 44 kayıt değer içeren kavram ifadesi). `_ff_spring` ve `_ff_isi` (ısı yönü) artık değerleri tabloda gösteriyor; şekilsiz `_ff_weight` üretimden çıkarıldı (şekilli karşılığı `_ff_yn2_dina_ay`).
- Havuzdan bu üç ailenin şekilsiz 12 kaydı silindi. Kapsam raporundaki Fen "ince alan"ların çoğu etiket yazımı farkından kaynaklanıyor; soru metnine göre kapsam yeterli (ısı iletimi 544, Ay evreleri 2.917, hâl değişimi 720 soru).

## İngilizce: şekilsiz tablo sorusu
- 5. sınıf İngilizce havuzunda "Look at the table/clock" diyen şekilsiz 10 kayıt vardı (`_en_adv` 8, `_en_time` 2). `_en_adv` artık değerleri tablo şeklinde gösteriyor; eski şekilsiz 10 kayıt havuzdan silindi.
- Kapsam raporundaki İngilizce "ince alan"lar etiket farkından kaynaklanıyor: soru metnine göre zayıf alan yok (6.696 soru, 
## İngilizce: şekilsiz tablo sorusu
- 5. sınıf İngilizce havuzunda "Look at the table/clock" diyen şekilsiz 10 kayıt vardı (`_en_adv` 8, `_en_time` 2). `_en_adv` artık değerleri tablo şeklinde gösteriyor; eski şekilsiz 10 kayıt havuzdan silindi.
- Kapsam raporundaki İngilizce "ince alan"lar etiket farkından kaynaklanıyor: soru metnine göre zayıf alan yok (6.696 soru, %62 şekilli; sıklık zarfı, soru ekleri, saat, ev türleri için kalıplar mevcut).

## Sosyal ve Din: senaryo soruları genişletildi
- Her senaryo ailesinde yalnızca 3-5 sabit soru vardı (tekrar riski, "ince alan"ların gerçek nedeni). Sosyal'de 6 aileye (grup, evimiz, miras, demo, eko, tekn) 4'er; Din'de 5 aileye (allah, namaz, kuran, kissa, cami) 3-4'er yeni senaryo eklendi. Hepsi tek doğru cevaplı, üç farklı yanlış şıklı ve açıklamalı.
- Eski `_sf_yn_butce` kayıtlarından "tabloda verilmiştir" diyen ama tablosu olmayan 3 tanesi havuzdan silindi.
- Not: yeni içerik MEB 5. sınıf düzeyinde ve yaygın bilgilerden seçildi; yine de öğretmen/okul kontrolünden geçmesi önerilir.

## Havuz parçaları sıkıştırıldı (.json.gz)
- Amaç: 6-8. sınıf havuzları eklenince depo boyutu kontrolden çıkmasın. Havuz çalışma klasörü 61 MB → 7,9 MB.
- `tools/build_pool.py`: parçalar `*.json.gz` yazılır (`_write_gz`, `mtime=0` → içerik aynıysa bayt bayt aynı dosya, git farkı oluşmaz); `read_pool` hem düz hem gz okur. `_index.json` ve tek dosyalı eski havuzlar düz kalır.
- `app.py`: `_pool_read` / `_pool_read_obj` önce düz dosyaya, yoksa `.gz` dosyasına bakar (geriye uyumlu).
- 73 parça dönüştürüldü; soru sayıları aynı (Matematik 18 772, Fen 18 318, Türkçe 8 785, Sosyal 6 550, İngilizce 6 722, Din 4 479); run_checks 25/25.

## 5. sınıf son temizlik
- `_en_time` varyantlarından şekilsiz "Look at the clock: …" biçimi kaldırıldı; Sosyal'de "haritada/fotoğraftaki" diyen ama görseli olmayan senaryo metinleri sadeleştirildi; bu aileleri ve 3 eski şekilsiz `_ff_yn2_dina_ay` kaydını içeren 8 kayıt havuzdan silindi.
- `_write_gz`: parçanın içeriği aynıysa dosya yeniden yazılmaz (zlib sürümü farkı gereksiz git farkı üretmesin).
- Açık kalan (bilinçli): Matematik'te ~800 soru (açı sınıflama, açı sayma, çevre problemleri…) değerleri yalnızca metinde veriyor; geometri metin payı %12 kotasıyla sınırlı. İstenirse bu aileler açı/şekil çizimiyle görselleştirilebilir.

## 5. sınıf Matematik: geometri soruları görselleştirildi
- Metinde değer veren ama şekli olmayan ~850 soru (37 kalıp: açı sınıflama/sayma/toplama/kalan/ölçer/üçgen, tümler-bütünler, çevre-alan problemleri, çember çap-yarıçap, çokgen çevresi…) için ortak `_GX` katmanı eklendi (`_gx_wrap`): kalıp çıktısındaki değerler okunup şekle (açı, dikdörtgen, çember ya da tablo) yazılır; metindeki her sayı şekilde de bulunur.
- `tools/tests/test_geo_gorsel.py`: her kalıp 60 çekimde en az %95 şekilli ve `check_figures` denetiminden temiz olmalı. run_checks 26/26.
- Hata düzeltmesi: `_mf_cember_cap` "yarıçapı r cm" derken şekil "Çap: r cm" yazıyordu; şekil artık yarıçapı gösterir (havuzdaki 60 kayıt düzeltildi). Çember çizicisi `radius` alanını yarıçap sayar, çap = 2 × yarıçap yazar (`_circle_ok` ile aynı kural).
- Kapsam dışı: `_mf_yn_cevre_roman` (I-II-III yargılı, metin uzun; geometri kapısı şekilli soruda kısa metin ister).
- Havuzdan bu kalıpların eski şekilsiz 855 kaydı silindi; haftalık yerel havuz derlemesi şekilli olarak yeniden üretir.

## 6. sınıf Matematik: Oran / Tam Sayılar 7. sınıfa taşındı
- Sorun: 6. sınıf havuzunda kazanım kodu (kz) olmayan 402 kayıt vardı. Bunlar "Tam sayılar" ve "Oran" soruları; Maarif programında bu konular 7. sınıfta (MAT.7.1.1, 7.1.5, 7.1.6), 6. sınıf ekranındaki temalarda yer almadığı için hiç seçilemiyordu.
- `app.py`: `_mf6_ts_*`, `_mf6_or_*`, `_mf_prop` ailelerinin sınıfı 7 oldu; kazanım kodları: tam sayı → MAT.7.1.1, oran → MAT.7.1.5, orantı (`_mf6_or_tarif`, `_mf6_or_karisim`, `_mf_prop`) → MAT.7.1.6.
- Havuz: 402 kayıt pool/6/matematik'ten pool/7/matematik'e taşındı (400 kayıt, 1. Tema: Sayılar ve Nicelikler (1)/(2)); 6. sınıf Matematik 1281 kayıt.
- Not: `konu_saflik` testi (5. sınıf `_mf_ca_tur`, MAT.5.4.x) bu işten önce de başarısızdı; ayrıca ele alınacak. run_checks 25/26.

## 5. sınıf: `konu_saflik` hatası giderildi
- `_mf_ca_tur` (parkın çevresinde tur atma) kazanım kodsuzdu ve havuzdaki 16 kaydı 4 kazanımla (MAT.5.4.1-4) etiketliydi. Kalıp MAT.5.4.4'e (çevre problemleri) bağlandı, kayıtların `kz` değeri düzeltildi. run_checks 26/26.

## 6. sınıf Matematik: kazanım kapsamı
- 6. sınıf havuzunda 5. sınıf kazanım kodlu (MAT.5.x) 101 ve kodsuz 2 kayıt vardı (5. sınıf kalıplarından sızmış, 6. sınıf ekranından seçilemiyordu); silindi. Havuz 1281 → 1178.
- MAT.6.4.1 (uzunluk/alan birimleri) ve MAT.6.4.4 (çevre–çap ilişkisi) için hiç soru yoktu. İki yeni kalıp: `_mf6_bu_uzunluk` (km→cm tablosu, dikdörtgenin m² → cm² alanı, 1 m² = 10 000 cm²), `_mf6_bu_cevrecap` (çap–çevre ölçüm tablosu, çap k katına çıkınca çevre). Her soruda değerler şekil/tabloda da var. Havuza 33 + 40 kayıt eklendi.
- Açık: MAT.6.3.2 (iki paralel, iki kesen) yalnız 5 kayıt; şekil çizicisi tek kesen destekliyor. 6. sınıfın diğer dersleri (Fen, Türkçe, Sosyal, İngilizce, Din) tek dosyalı eski havuzda; kazanım kodu yok, ünite adları ekranla eşleşiyor.

## 6. sınıf diğer dersler: havuz denetimi
- Fen, Türkçe, Sosyal, İngilizce, Din (4 667 kayıt) için otomatik denetim: cevap şıkta mı, tekrarlı şık/soru, "şekilde/tabloda" diyen ama şekli olmayan soru, metindeki değerler şekilde var mı, kalite kapısından (`_norm_q`) geçiyor mu.
- Bulgular: kalıbı şekilli olduğu halde şekilsiz kalmış eski kayıtlar (`_ff_yn_ay`, `_ff_yn2_dina_ay` "şekildeki değer" diyor ama dinamometre yok, `_ff_yn_ampul`) silindi (5. sınıftan 4, 6. sınıftan 3); kalite kapısından geçmeyen 1 Fen kaydı silindi.
- `_en6_ride_height`: çocuğun boyu (ör. 125 cm) şekilde yoktu; tablo başlığına "(Selin: 125 cm tall)" eklendi, 37 eski kayıt yenisiyle değiştirildi.
- Kalan işaretler yanlış alarm: "Konu: 6. sınıf Fen" öneki, "1 dakika/2 saniye" gibi süreler, "belirli şekilde" sözcüğü.
- Bilinçli bırakılan: `_tf_dk_kermes` "50 ₺ veren öğrenci" (ödenen para şekilde yok; para üstü sorusu için gerekli değil).

## 7. sınıf Matematik, 1. Tema (Sayılar ve Nicelikler)
- Yeni kalıplar (hepsi tablolu; metindeki değerler tabloda da var): `_mf7_rs_ondalik` (MAT.7.1.2, kesir→ondalık), `_mf7_rs_devirli` (7.1.2, hangisi devirli), `_mf7_rs_sirala` (7.1.3, negatifli en büyük/en küçük/2. sıra), `_mf7_rs_islem` (7.1.4, meyve miktarı toplam/fark, kesir+ondalık karışık), `_mf7_dorantili` (7.1.7, eksik değer / birim fiyat / adet).
- Havuz: pool/7/matematik 625 kayıt (7.1.1, 7.1.2, 7.1.3, 7.1.4, 7.1.5, 7.1.6, 7.1.7).
- Sıradaki temalar: 2. Tema cebirsel ifadeler/denklem (7.2.x), 3. Dönüşüm (7.3.x), 4. Geometrik nicelikler (prizma, daire, eşkenar dörtgen/yamuk), 5. Geometrik şekiller (kenarortay/açıortay/yükseklik), 6. İstatistik, 7. Olasılık.

## 7. sınıf Matematik, 2. Tema (İşlemlerle Cebirsel Düşünme ve Değişimler)
- Yeni kalıplar (tablolu): `_mf7_ce_cevre` (7.2.1, üçgenin çevresi cebirsel ifade), `_mf7_ce_carp` (7.2.1, rasyonel sayıyla çarpma), `_mf7_dn_problem` (7.2.2, denklem kurma), `_mf7_esitsizlik` (7.2.2, en büyük/küçük doğal sayı), `_mf7_ispat` (7.2.3, ardışık sayı toplamları), `_mf7_algo` (7.2.4, adımlı algoritma).
- Havuz pool/7/matematik: 895 kayıt. Not: tek satırlı tablo kalite kapısından geçmiyor; tablolar en az 2 satır.

## 7. sınıf Matematik, 3-7. Temalar
- 3. Dönüşüm: `_mf7_yan_eksen`, `_mf7_yan_uzak` (7.3.1 koordinatta yansıma), `_mf7_od_esit` (orta dikme), `_mf7_aci_ortay` (7.3.2).
- 4. Geometrik Nicelikler: prizma yüzey alanı, hacim, hacim birimleri, depo problemi (7.4.2-6); dairenin alanı (şekilli), daire dilimi, eşkenar dörtgen ve yamuk alanı (7.4.7-9).
- 5. Geometrik Şekiller: kenarortay, üçgende yükseklik, açıortay (7.5.1).
- 6. İstatistik: ortalama/medyan/mod/açıklık tablosu, sütun grafiği, daire grafiği, yeni veri eklenince ortalama (7.6.1-2).
- 7. Olasılık: tümleyen olay, eşit olasılıklı olaylar, ayrık olaylar (7.7.1-3).
- Havuz pool/7/matematik: 1856 kayıt; 7 temanın hepsi ekrandan soru veriyor. `tools/tests/test_mat7.py`: 33 kalıp şekilli, kalite kapısından geçer, metindeki değerler şekilde (tablo, grafik, daire).
- Sınırlar: 7.2 ve 7.3 dışında 7.4.1 (eş küplerle yapı görünümleri) yok (3B çizici yok); prizma ve yamuk/eşkenar dörtgen soruları tablo ile veriliyor, çizimli değil; koordinat düzlemi çizilmiyor (yansıma sorularında nokta koordinatları tabloda).

## 7. sınıf Fen Bilimleri
- Yeni 7. sınıfa özgü aileler (`_G7_ONLY`): hesaplı/tablolu 8 kalıp (`_ff7_is_guc`, `_ff7_kaldirac`, `_ff7_ohm`, `_ff7_direnc`, `_ff7_atom`, `_ff7_zincir`, `_ff7_yansima`, `_ff7_mitoz`) ve 14 konu için 35 bilgi sorusu (`_F7_FACT`; Güneş Sistemi, hücre bölünmeleri, iş-enerji, basit makineler, element-bileşik, karışımlar, atom, ışık, elektrik devreleri, fotosentez, besin zinciri, madde döngüleri).
- `tools/build_local_pool.py`: 7. sınıf Fen için yalnız 7. sınıfa özgü aileler kullanılır (5./6. sınıf kalıplarının düzey uyumsuzluğu önlenir); yalnız-6/yalnız-7 aileler başka sınıfa girmez. Havuz tablolu sorular için `build_local_pool` yerine, tablo değerlerini de denetleyen bir üretimle (aynı soru+şekil+cevap tekrarı elenerek) kuruldu.
- Havuz pool/7/fen_bilimleri: 354 soru, 7 ünitenin hepsi ekrandan soru veriyor.
- Açık: bilgi soruları yalnız 35 (konu başına 1-5); öğretmen/MEB kitabıyla doğrulanıp genişletilmeli. Ünite başına Fen soru sayısı ~20-100; Matematik 7 kadar zengin değil.

## 7. sınıf Sosyal Bilgiler
- 7. sınıfa özgü aileler (`_G7_ONLY`): tablolu hesaplı 4 kalıp (`_sf7_yogunluk` nüfus yoğunluğu, `_sf7_net_goc`, `_sf7_zaman` olaylar arası yıl/önce-sonra, `_sf7_butce`) ve 6 ünite için 34 bilgi sorusu (`_SF7_FACT`: iletişim, Malazgirt/Anadolu Selçuklu, Osmanlı'nın kuruluşu ve fetihler, nüfus-göç, ekonomi-tüketici, bilim insanları).
- `build_local_pool.py`: 7. sınıf Sosyal de yalnız 7. sınıfa özgü ailelerle kurulur. Havuz pool/7/sosyal_bilgiler: 197 soru, 6 ünitenin hepsi soru veriyor.
- Açık: bilgi soruları öğretmen/MEB kitabıyla doğrulanmalı; harita/kronoloji görselleri yok (yalnız tablo).

## 6. sınıf Matematik: zayıf kazanımlar güçlendirildi
- Havuzda az kalan kazanımlar yeniden üretildi (kalıp zaten vardı, havuz küçüktü): MAT.6.3.2 (paralel doğru + kesen, 5 → 80), 6.1.8 (10 → 80), 6.4.6 (18 → 80), 6.1.5 (23 → 80), 6.1.6 (26 → 80), 6.3.3 (28 → 80). Her kayıt kalite kapısından ve şekil–metin değer denetiminden geçti. 6. sınıf Matematik: 1621 kayıt; en az kazanım 25 soru (6.6.1, 6.1.1, 6.1.2: kalıp sayısı az/şekil denetimi sıkı).
- Fen/Türkçe/Sosyal/İngilizce/Din (6. sınıf): her ünitede 74–150 soru.

## 6. sınıf: soru sayıları artırıldı
- Önce 6. sınıf havuzu ünite başına en çok 150 soruyla sınırlıydı (5. sınıfta yüzlerce–binlerce). Havuzda zaten bulunan (onaylı) 6. sınıf ve ortak kalıplar, yeni değişkenlerle (şekil/tablo/grafik) yeniden çekildi; aynı soru+şekil+cevap tekrarı elendi, ünite konu denetimi (`_on_topic`, `topic_other_unit`) ve kalite kapısı uygulandı.
- Sonuç: Matematik 1621 → 4806, Fen 925 → 3683, Türkçe 1020 → 3060, Sosyal 900 → 3043, İngilizce 1128 → 3098, Din 690 → 2114. En küçük ünite 240 soru. Şekilli oran: Matematik %100, Fen %80, Sosyal %71, İngilizce %78.
- Temizlik: 55 tam tekrar, "tabloya yazıyor" diyen şekilsiz 1 Fen, 1 Sosyal kaydı silindi; kalan "değer-şekilde-yok" işaretleri sorunun kendi parametreleridir (ör. "2 saat çalışırsa").
- Not: bazı alt kalıplar sınırlı (Matematik'te Açılar ve Dörtgenler, Ondalık Gösterim ~360-400); yeni kalıp gerekir.

## 6. sınıf Matematik: ek kalıplar
- Az soru üreten kazanımlar için 5 yeni tablolu/şekilli kalıp: `_mf6_bu_birim2` (MAT.6.4.1, m–cm, km–m, dm²/m² → cm²), `_mf6_bu_cevre2` (6.4.4, çevre ÷ çap sabiti), `_mf6_ol_deney` (6.6.1, para/zar deneyi tablosu), `_mf6_bol_say` (6.1.2, bölünebilme), `_mf6_asal_say` (6.1.1, asal sayı). Her biri 120 soru, havuz 5406.
- `_mf6_bol_say`: bölen ("3 ile") tabloda yok, sorunun parametresidir; şekil-değer denetimi bu kalıp için bilerek atlandı.

## 6. sınıf Matematik: Açılar ve Dörtgenler, Ondalık Gösterim için yeni kalıplar
- Ondalık (MAT.6.1.5): `_mf6_od_basamak` (basamak değeri), `_mf6_od_kesir2` (ondalık ↔ 10'un kuvveti paydalı kesir), `_mf6_od_sirala`, `_mf6_od_cozumle` (tablolu).
- Açılar/dörtgenler: `_mf6_pl_olcu2` (6.3.1, paralel doğru + kesen, geniş açı aralığı), `_mf6_dg_aci2` (6.3.4, paralelkenar/eşkenar dörtgen açıları), `_mf6_ucgen_aci` (6.3.4, üçgen/ikizkenar üçgen açıları); şekilli.
- Havuz birim adı düzeltmesi: MAT.6.3.x kayıtlarından 387'si "Alan ve Çevre" adıyla kalmıştı, "Açılar ve Dörtgenler" yapıldı. Ünite başına: Ondalık 723, Açılar ve Dörtgenler 827. 6. sınıf Matematik havuzu 6128 soru.
- `_mf6_od_kesir2`: yalnız 2 kayıt (şekil-değer denetimi sıkı; 10'un kuvveti paydalar tabloda "Payda" satırıyla çakışıyor), geliştirilebilir.

## 6. sınıf: havuz 5. sınıf düzeyine çıkarıldı
- Ünite başına en çok 150 olan sınır kaldırıldı; 6. sınıfta zaten onaylı kalıplar yeni sayı/tablo/şekil değerleriyle çekildi (aynı soru+şekil+cevap tekrarı elendi, `_on_topic` ve ünite denetimi uygulandı).
- Toplam (5. sınıf karşılaştırması): Matematik 23 028 (5.: 19 778), Fen 19 915 (18 320), Türkçe 13 060 (8 784), Sosyal 12 034 (6 549), İngilizce 9 364 (6 723), Din 8 430 (4 480). En küçük ünite 740 soru. pool/6 = 2,4 MB (pool/5 = 4,9 MB).
- Örneklem denetimi (her dersten 1 500 rastgele soru): "şekil var ama metindeki değer şekilde yok" Matematik %13, Fen %3; kalanı sorunun kendi parametreleri (bölen "3 ile", "5 günlük ortalama", "2 saat çalışırsa"), ders bilgisi hataları değil. Sosyal "görsel diyor ama yok" uyarısı yanlış alarm (I/II/III önermelerinde "fotoğraf" sözcüğü).
- Uyarı: sayı çok arttı ama çeşitlilik aynı kalıplardan; metin kalıbı çeşidi 5. sınıfla benzer düzeyde yüksek tekrar içerir. Öğretmen kontrolü hâlâ yok.

## 5. sınıf: çeşitlilik artırıldı (yeni soru kalıpları)
- Ölçüm (ünite başına farklı metin kalıbı sayısı) en zayıf yerler: İngilizce 167–394, Sosyal 323–461, Din 368–570, Fen Hücre Organelleri/Destek ve Hareket/Hücre ve Yapı Düzeyleri, Matematik Veriden Olasılığa.
- Yeni `_p5_fam` motoru (kavram–açıklama bankası): her aile 4–5 farklı soru biçimi üretir (kavram→açıklama, açıklama→kavram, tabloda "?" doldurma, tabloda harfle eşleştirme, senaryo). Tablolarda "?" ya da harf cevabı olduğu için cevap görselde yazılı değildir.
- Fen: `_ff5_org_gorev`, `_ff5_dh_gorev`, `_ff5_yd_gorev`. Sosyal: 6 ünite için `_sf5_*_kavram/_kurum`. Din: `_df5_allah_isim/_namaz_terim/_kuran_kavram/_peygamber/_mimari`, tablolu hesaplı `_df5_rekat`, `_df5_sure`.
- İngilizce (8 ünite): `_en5_def_*` (tanım–sözcük), `_en5_dlg_*` (soru–cevap diyalogu), tablolu `_en5_prof` (kart tablosu, yaş hesapları), `_en5_menu` (fiyat), `_en5_tt` (ders programı sayma), `_en5_order` (cümle sırası).
- Matematik: olasılık `_mf5_pr_zar_say`, `_mf5_pr_para_tablo`, `_mf5_pr_torba_kars`, `_mf5_pr_kesir`; geometri `_mf5_tg_kesis`, `_mf5_tg_dogru_say`, `_mf5_tg_ifade`.
- Bu aileler `_G5_ONLY` kümesinde: yalnız 5. sınıf havuzuna girer (`build_local_pool.py` diğer sınıflardan eler). Havuza yaklaşık 2 400 yeni soru eklendi.
- İngilizce (2. aşama): 10 dilbilgisi boşluk doldurma ailesi `_en5_gap_*` (Simple Present, mustn't/imperatives, there is/are, question tag, Present Progressive, comparatives, possessive, much/many/have got, can/must, be going to) ve 8 okuma parçası ailesi `_en5_rd_*` (kısa metin + 3-4 soru türü; yerine göre isim/saat/gün/yer değişir).
- Life in Nature: hayvan bankası 6 → 18 hayvana, tanım bankası 6 → 14, diyalog bankası 6 → 12 çifte çıktı; tablolu `_en5_animal_tbl` (uçar/yüzer sayma) eklendi.
- Not: gizli-cevap kuralı (`leaks_answer`) nedeniyle cevabı tabloda aynen yazan "tablodan oku" soruları elendi; İngilizce tablo soruları sayı/hesap istiyor.

## 5. sınıf Türkçe: dil bilgisi / yazım ailesi eklendi
- Yeni aileler (yalnız 5. sınıf): `_tf5_deda`, `_tf5_ki`, `_tf5_mi` (yazım kuralları; her şıkta tek doğru cümle), `_tf5_buyuk` (büyük harf), `_tf5_noktalama` (soru/nokta/ünlem), `_tf5_alfabe` (alfabetik sıra, hesaplanan), `_tf5_hece` (tablolu hece sayma), `_tf5_kok` (kök bulma), `_tf5_essesli` (eş sesli sözcük).

## "Tüm üniteleri ideal soru sayısına getir" – 7. sınıf 5. sınıf düzeyine çıkarıldı
- Matematik 7: tüm `_mf7_*` ve 7'ye taşınan aileler CAP=400 ile yeniden üretildi → ünite başı 461–5 522 (toplam 17 646).
- Yeni 7. sınıf motorları: `_cls7` (sınıflandırma: örnek→sınıf, sınıf→örnek, tabloda harf) ve `_p7` (kavram–açıklama bankası; `_p5_fam` motoruyla). Aileler `_G7_ONLY` içinde; `build_local_pool.py` 7. sınıfta Fen/Sosyal/Türkçe/İngilizce/Din için yalnız `_G7_ONLY` ailelerini kullanır.
- Fen 7: 14 banka (7 ünite × 2) → 11 034 soru. Sosyal 7: 6 ünite bankası (+ eski olgu aileleri) → 8 363. Türkçe 7: fiilimsi, cümle türü, zarf, edat-bağlaç-ünlem, söz sanatı, erdem, Millî Mücadele, deyim/atasözü, bilimsel terim, edebî tür, yazım (de/da, ki, mı/mi, büyük harf), cümle ögeleri, tablo → 13 236. İngilizce 7: 8 tanım + 8 diyalog bankası + 4 boşluk doldurma → 8 234. Din 7: 7 banka → 7 700.
- 7. sınıf toplam: 2 407 → 66 213 soru (ünite başı en az 461 Mat 5. Tema, diğerlerinde ≥1 000).

## 8. sınıf: tüm dersler ideal soru sayısına getirildi
- 8. sınıf havuzu sıfırdan üretildi: Fen (11 ünite-konu bankası), İnkılap (8), Din (5), Türkçe (14), İngilizce (20 banka), Matematik (23 yeni `_mf8_*` ailesi; tablo/şekil destekli).
- `_G8_ONLY` ailelerı yalnız 8. sınıf havuzuna girer (`tools/build_local_pool.py`).
- Yaklaşık sayılar: Fen ≈9 900, İnkılap ≈7 200, Din ≈4 500, Türkçe ≈12 600, İngilizce ≈18 000, Matematik ≈10 000 (ünite başına 420–1 900).

## 6. sınıf Matematik: Oran ve Tam Sayılar üniteleri dolduruldu
- Havuzda 0 olan iki ünite için `_mf6b_oran`, `_mf6b_oranti`, `_mf6b_tam` aileleri (tablo/sayı doğrusu destekli) yazıldı; ünite başına 1000 soru.
- 5. sınıfta en az ünite ≈810; 6. sınıf Türkçe/Din/İngilizce'de en küçük üniteler 740–850 civarında.

## Fen: zayıf ünitelere ek banka
- 5. sınıf "Hücre Organelleri (Ek)" 819 → ≈1 700; 8. sınıf "Basit Makineler", "Enerji Dönüşümleri ve Çevre Bilimi", "Elektrik Yükleri ve Elektrik Enerjisi" 900 → ≈1 800 (yeni `_ff5_org_b`, `_ff8_makine2/enerji2/elek2`). Fen'de 1000'in altında ünite kalmadı.

## Telefona yüklenince uygulama adı
- Ana ekrana eklenince ad "Streamlit" görünüyordu. `_pwa_ad_ayarla()` sayfaya "Denemematik" adlı manifest (ad, kısa ad, simge, tam ekran) ve `apple-mobile-web-app-title` ekliyor. Mevcut kurulu uygulamayı silip yeniden eklemek gerekir.
- (2. düzeltme) Blob manifest/SVG simge telefonda işe yaramadı: gerçek `static/manifest.json`, PNG simgeler (192/512/180) ve `.streamlit/config.toml` (`enableStaticServing = true`) eklendi; `/app/static/...` adresinden sunulur.

## Din, Fen, Almanca
- Haftalık otomatik havuz yenilemesi (`yerel_havuz.yml`) kapatıldı (yalnız elle çalışır): her çalışışında 5. sınıf havuzunu aile başına 60 soruya indirip elle büyütülen üniteleri küçültüyordu.
- 5. sınıf Din: Allah İnancı, Kur'an-ı Kerim, Peygamber Kıssaları, Mimarimizde Dinî Motifler için ek bankalar (≈900'er soru); 5. sınıf Fen "Hücre Organelleri (Ek)" yeniden 1 700+.
- Almanca (A1) 5–8. sınıf: `_AF_GENS` ile 18 ünite için kelime (Almanca↔Türkçe) ve diyalog (soru↔cevap) aileleri; ünite başına ≈1 800 soru (5. sınıf 10 950, 6–8. sınıf 7 200'er).

## Dualingo (Araçlar → 🦉 Dualingo)
- Duolingo tarzı Almanca / İngilizce ders ekranı: açılışta dil kartı seçilir (kaydedilir, değiştirilebilir); seçilen dile göre 8 ünite (selamlaşma, aile, yiyecek, renk-sayı, hayvan, okul, günlük hayat, şehir), ünite başına 10 kelime + 4 cümle.
- Ders = 10 alıştırma: çoktan seçmeli (iki yön), dinle ve seç (tarayıcı konuşma sentezi 🔊), cümle kur (kelime kutucukları), yazarak cevapla. 5 can; yanlış alıştırma sona eklenir; ders sonu XP (+5 hatasız bonus), günlük seri, ünite başına en çok 3 yıldız; 2+ ünite bitince karışık tekrar.
- Modüller: `core/dil` (içerik + ders üretici), `ui/dil` (sayfalar `dil`, `dil_play`, `dil_done`); test: `tools/tests/test_dualingo.py`.
- Dualingo 2. aşama: eşleştirme alıştırması (soldan kelime, sağdan anlam; yanlış eşleşme can götürür; ders artık 3 çoktan seçmeli + 2 dinle + 2 cümle kur + 2 yaz + 1 eşleştirme) ve günlük XP hedefi (10/20/30/50; ana ekranda ilerleme çubuğu, hedef tutunca ders sonunda 🎯 mesajı).
- Dualingo dil seçim ekranı yeniden tasarlandı: büyük gradyan kartlar (Almanca: siyah-kırmızı-altın, İngilizce: lacivert-mavi-kırmızı), bayrak, ünite/kelime/cümle sayısı, "Başla" rozeti, özellik rozetleri; dokununca yükselme efekti, telefonda uyumlu.
- Dualingo ders yolu Duolingo tarzı yeniden tasarlandı: yeşil ünite başlığı, zikzak yolda yuvarlak 3B düğmeler (kilitli gri, sıradaki yeşil + 'BAŞLA' balonu ve nabız, bitmiş altın ⭐, 3 yıldız 👑), altında ünite adı ve yıldızlar; telefonda da zikzak bozulmaz.
- Dualingo eşleştirme: telefonda sütunlar alt alta düşüyordu; kelime (sol) ve anlam (sağ) artık her satırda yan yana, ekran dar olsa da bozulmaz.
- Dualingo: çoktan seçmeli/dinle şıkları 2'li (2×2), cümle kutucukları 3'lü sıralarla yan yana; telefonda alt alta düşmez.
- Dualingo ders ekranı Duolingo görünümüne yaklaştırıldı: ✕ + yeşil ilerleme çubuğu + ❤️ sayacı, beyaz 3B şık kartları (doğru yeşil, yanlış kırmızı, seçili mavi), büyük yeşil 'Kontrol et/Devam' düğmesi (yanlışta kırmızı), yeşil/kırmızı geri bildirim paneli, ders sonu XP-doğruluk-seri kartları.
- Dualingo: günlük XP hedefi kaldırıldı (kullanıcı isteği).
- Dualingo çeşitlilik: 8 → 14 ünite (yeni: Vücut, Giysiler, Hava ve Mevsimler, Meslekler, Gün ve Aylar, Ev ve Eşyalar); eski ünitelere +6 kelime +3 cümle (üniteler 12-16 kelime / 6-7 cümle); iki yeni alıştırma türü: boşluk doldur (cümleden kelime) ve doğru/yanlış; her ders 4 şablondan rastgele seçilir ve kelimeler her seferinde farklı karışır.
- Dualingo: 'Almanca isimlerde artikeli de yaz' uyarısı İngilizce derslerde de görünüyordu; yalnız Almanca derslerde gösteriliyor.
- Dualingo kelime odaklı genişleme: 14 → 24 ünite (+Sayılar, Sıfatlar, Duygular, Ulaşım, Meyve-Sebze, Eşyalar-Teknoloji, Doğa, Spor-Hobi, Alışveriş, Yerler-Yönler); her dilde 340 kelime, 132 cümle. Duolingo gibi: ders başında 'Yeni kelimeler' kartı (emoji + okunuş 🔊) ve resimli alıştırma 'Hangisi bu?' (emojiden kelimeyi seç; ~200 kelimenin emojisi var).

## Dualingo: çok renkli tema, yeni üniteler, mikrofonla telaffuz (2026-12-09)
- Renkler Duolingo gibi çok renkli: her 4 ünite bir bölüm (mor, mavi, yeşil, turuncu, pembe, turkuaz). Yol düğümleri, bölüm şeridi, "BAŞLA" balonu, ders ilerleme çubuğu ve Kontrol et/Devam düğmeleri bölümün rengini alır (ilk bölüm mor). Doğru cevap yeşil, yanlış kırmızı kalır.
- Her dilde 8 yeni ünite (Zaman, Restoran, Sağlık, Doğadaki Hayvanlar, Fiiller 2, Tanışma, Okul 2, Bayram): 32 ünite, 452 kelime, 164 cümle; yeni emojiler.
- Yeni alıştırma "Bunu sesli söyle": tarayıcı mikrofonu (SpeechRecognition) ile söylenen kelime hedefle karşılaştırılır; "Şimdi konuşamam" ile geçilebilir; desteklenmeyen tarayıcıda uyarı verir.
- Yeni alıştırma "Bu kelime nasıl okunur?" (Almanca; kural tabanlı yaklaşık Türkçe okunuş, ör. Schule → şule). Her derste 1 sesli söyleme, Almancada 1 okunuş sorusu.
- Test: tools/tests/test_dualingo.py (speak/pron kontrolleri) geçiyor.
- Dualingo her açılışta dil seçimini sorar (Almanca/İngilizce); seçilen dille devam edilir; ana ekranda 'Dili değiştir' düğmesi.
- Dualingo seviyeler: A1'den sonra A2 (16), B1 (16), B2 (12) ünite; her dilde 76 ünite, ~1000 kelime. Yolda seviye başlıkları, yanlış şıklar aynı seviyeden.
- Dualingo C1 seviyesi: her dilde +12 ünite (toplam 88 ünite, ~1190 kelime); seviyeler A1-B2-C1.
- Dualingo ders içi iyileştirmeler: cevaptan sonra kelimenin örnek cümlesi (kelimelerin ~%45'i için), doğru/yanlış ses efekti (Web Audio), cümle kurma/yazma sorularında yanlış kelimelerin kırmızı üstü çizili gösterimi.
- Dualingo seviye sonu sınavı: her seviyenin sonunda 20 soruluk sınav (en fazla 4 yanlış); geçince seviye rozeti + 30 XP, sonraki seviye açılır.
- Dualingo: ayrı 'Konuşma pratiği' (5 kelime + 5 cümle, mikrofonla, tamamlayınca 10 XP) ve 🏆 Başarılar bölümü (seri, XP, kelime, altın ünite, konuşma, hatasız ders, seviye rozetleri).
- Dualingo seviye belirleme testi: 20 soru (her seviyeden 4); bir seviyede 3/4 doğru yapılırsa geçilir; ilk geçilemeyen seviyeden başlanır, öncesi tamamlandı sayılır.
- Dualingo modern tasarım (canlı gradyan): gradyan üst başlık ve çipler, parlayan yol düğmeleri, yumuşak gölgeli kartlar/şıklar, gradyan ilerleme çubuğu ve düğmeler, gradyan geri bildirim ve bitiş kartları.
- Dualingo baykuş mascot: ana ekranda selamlama, derste başlangıç/yarı yol/doğru/yanlış mesajları, bitiş ve sınav ekranlarında konuşma balonu.
- Dualingo: yumuşak giriş animasyonları (soru, kart, geri bildirim), cam efektli baykuş balonu/can çipi ve altta yapışık cam işlem çubuğu (Kontrol et / Devam); 'hareketi azalt' ayarına saygı.
- Dualingo seri takvimi: ana ekranda son 7 günü gösteren ateş çizgisi (çalışılan günler 🔥, bugün halkalı); günler ders/sınav/konuşma tamamlanınca kaydedilir, eski seriler geriye doğru türetilir.
- Dualingo hata düzeltmesi: CSS birden fazla <style> bloğu birleşince Markdown ortada kesip CSS metnini ekranda gösteriyordu; tüm CSS tek satırlık tek <style> bloğuna çevrildi (_css yardımcısı).
- Dualingo rozetleri 12 → ~85: seri (6 kademe), XP (6), kelime (8), ünite yolculuğu (6), ders sayısı (6), altın ünite (5), hatasız ders (5), konuşma (4), her seviye için sınav/yol/altın/%100 rozetleri ve özel rozetler; kategori başlıklı gruplu liste.
- Dualingo seviye belirleme sağlamlaştırıldı: her seviyeden 6 soru (en fazla 30), geçmek için 5 doğru; bir seviye geçilemezse test erken biter ve sonraki seviyeler sorulmaz.
- MAT.5.3.7 (iki çemberin kesişimi): kazanım adı "…üçgenlerin kenar ve açılarına göre çıkarım yapabilme" olarak düzeltildi. Yeni çizici `cember_kesisim` (A,B merkezli çemberler, C/D kesişim, yarıçap/|AB| etiketleri, eşit kenar işaretleri, açı yayları ve "?"; ölçüler gerçek oranla). 19 yeni şekilli soru ailesi (_mf5_kes_*: kenara göre tür, çevre, eksik kenar, eş kenarlar, dörtgen çevresi, çizim adımları, koşul, açı bulma…). Ünite adı "İki Çemberin Kesişmesiyle Oluşan Üçgenlerin Kenar ve Açılarına Göre Yorumlanması (MAT.5.3.7)"; soru konu adları da buna göre: 3375 soru, hepsi şekilli. Genel üçgen kalıpları (çevre/tür/eksik/ikizkenar) MAT.5.3.6'ya alındı; yalnız 5.3.7 seçilince artık tek ünite sınırı yüzünden 15'te kalmıyor, tamamı istenen sayıda şekilli soru geliyor. Havuz kurucuya --only-unit ve --skip-fam eklendi; test: tools/tests/test_kesisim.py.
- MAT.5.3.7: eski "iki çemberin kesişimi ve üçgen" kalıpları (_mf_inter, _mf5_ck_*) canlı üretimden de çıkarıldı; yalnız yeni _mf5_kes_* aileleri kullanılır.
- Sınav akışı: Matematikte kazanım kodu (MAT.x.y.z) seçilince önce o kazanımın havuzu kullanılır; kazanım kodlu kalıplar anahtar sözcük eşleşmese de seçilir, başka kazanımın kalıbı/sorusu sızmaz. Havuz yetmezse yalnız aynı kazanımın canlı kalıplarıyla tamamlanır (konu dışı soru girmez). MAT.5.3.7 kalıplarına 'çemberin kesişmesiyle' anahtarı eklendi (eski anahtar yeni konu adıyla eşleşmediği için başka konudan soru doluyordu).
- MAT.5.3.7 MEB programına göre genişletildi (resmî kazanım: 'iki noktada kesişen çember çiftinin merkezleri ve kesişim noktalarından biri ile inşa edilen üçgenlerin kenar özelliklerine yönelik muhakeme'; alt basamaklar: varsayım, örneklerden tür belirleme, karşılaştırma, doğrulanabilir önerme, çember özellikleriyle gerekçelendirme). 7 yeni şekilli kalıp: gerekçe, genel önerme (her zaman doğru/yanlış), öğrenci çıkarımları, ABC–ABD üçgen karşılaştırması, kesişme aralığı (|r1−r2| < |AB| < r1+r2), eş çember dizisi (MEB 'Süsleme' etkinliği) eşkenar üçgen sayısı ve çevre toplamı. Yeni çizici cember_dizi. Havuz 3375 → 5230 soru (26 aile).
- Yerel havuz kurucusu: MAT.5.3.7 ünitesi gece yenilemesinde de yalnız kendi kalıplarıyla, ≥220/aile ve ≥6000 sınırıyla üretilir (varsayılan 60/aile gece komutu üniteyi küçültmesin).
- Yeni sınav türü: 🧩 Özel Deneme (Sınav türleri ekranında). İstediğin derslerden çoklu seçim, her dersten istediğin ünite/konu (ve isteğe bağlı kazanım) seçimi; 20/40/60/80 soru; ders arası dağılım eşit ya da konu sayısına göre; seçilmeyen derste tüm konular. Test: tools/tests/test_ozel_deneme.py.

## Zorluk düzeltmesi (sorular çok kolay geliyordu)
- `pool_questions`: zorluk indeksi 1 eksik hesaplanıyordu (Orta seçilince havuz d1–d3 getiriyordu); düzeltildi, ayrıca seçilen seviyeye en yakın sorular önce geliyor.
- Varsayılan zorluk "3. Orta" yerine "4. Güçlendirilmiş" oldu (kart seçicide).
- Havuzdan ortalama d (Orta seçimi): Mat 2,3→3,1; Fen 2,9→3,0; Türkçe 2,4→3,2; Sosyal 2,4→3,0; Din 2,4→3,0; İng 2,4→3,0.
- MAT.5.3.7 havuzu gece yenilemesinde 1964'e düşmüştü (20 şekilsiz); yeniden kuruldu: 5232 soru, hepsi şekilli.

## Doğrulayıcı kota/hız sınırı
- Gece doğrulaması günde ~50 çağrı yapıyor (günlük kotayı doldurması olası değil); 123/240 'ulaşılamadı' büyük olasılıkla dakikalık hız sınırı (arka arkaya çağrı, bekleme yok).
- `oto_dogrulama.run_pass`: gruplar arası 4 sn bekleme, ulaşılamayan grup 25/50 sn soğumayla 2 kez yeniden denenir, üst üste 4 grup ulaşılamazsa kalan denenmez (kota boşa gitmez). Banka doğrulamasından sonra 90 sn bekleme; iş süre sınırı 50 dk.
- Uyarı: Cerebras/OpenRouter/SambaNova anahtarları GitHub'da boş; eklenirse yük dağılır.

## API kullanımını azaltma
- Sınav sonrası arka plan yapay zekâ doldurmaları (`bank_topup_async`, `like_refill_async`) varsayılan KAPALI (`DENEMEMATIK_ARKA_AI=1` ile açılır). Sınav sorusu zaten havuz → şablon → banka sırasıyla gelir, yapay zekâ yalnız eksik kalan için.
- Anahtarsız ölçüm (40 soruluk, 3 rastgele ünite, "4. Güçlendirilmiş"): 5. sınıf Almanca hariç tüm dersler 40/40; 8. sınıf Fen 20, İnkılap 12–16, Almanca 6–8. sınıf 24 soru yalnız havuz+şablonla dolar.

## Özel Deneme: kazanım seçimi kart menüsü
- Seçili her ünitenin altında açılır menü/çoklu seçim yerine kazanım kartları (2 sütun, dokun-seç, seçili kartlar vurgulu) + "Hepsini seç" / "Seçimi kaldır (tümü gelir)" düğmeleri. Seçim yoksa ünitenin tamamı gelir (eski davranış).

## Özel Deneme: adım adım sayfalar
- 4 ayrı sayfa: 1) Dersler 2) Konular (seçili tüm dersler için, "Tüm konuları seç/Temizle") 3) Kazanımlar (yalnız seçili konular, kart menü, isteğe bağlı) 4) Soru sayısı + zorluk + özet + "Soruları Üret". Her sayfada Geri/İleri; ders seçilmeden ilerlenemez.

## 5. sınıf Fen: kütle–ağırlık şekilli sorular + sıra dağılımı
- Yeni çizimler `agirlik_kure` (Dünya üzerinde I/II/III konumları + yay; kutup/ekvator) ve `agirlik_dag` (dağ yamacında K-L-M-N, deniz seviyesi; metindeki değer şekilde de yazılı).
- Yeni aileler `_ff5_agr_kure` (uzama / dinamometre değeri / kütle ilişkisi) ve `_ff5_agr_dag` (dinamometre N, yay uzaması cm, kütle kg; doğrulayıcıyla tek doğru). Ünite "Kuvvetin Ölçülmesi ve Sürtünme"; havuza 120 şekilli soru eklendi.
- `_norm_q`/`coherent_shape`: bu şekiller kuvvet konusunda geçerli (önceden Fen'de 'geo' şekli sessizce düşüyordu).
- `spread_order`: sınav sonunda aynı kalıp/kök/şekil art arda gelmesin diye dersler blok kalarak sıra açılır (soru eklenmez/çıkarılmaz).
- Tekrar ölçümü (6 ders × 2 seed × 3 art arda sınav, 40 soru): birebir aynı soru 0; aynı sınavda 0–2 benzer, önceki sınavlarla 0–5 benzer (kök aynı, sayı farklı).

## Fen tekrar filtresi
- `_fen5_dupkey`: Fen sorularında (pasaj + soru + şekil verisi, sayılar maskelenmiş) imza; aynı sınavda imzası aynı olan soru yalnızca son çare kademesinde alınır (`take` ve `_greedy_fill`). Sayısı farklı kopyalar böylece engellenir; soru sayısı yine tamamlanır.

## Fen tekrar filtresi: geçmiş sınavlar
- `store.add_stems` Fen soruları için pasaj+soru+şekil imzasını (`§…`) da geçmişe yazar (Fen için 800 kayıt tutulur); `recent_stems` bu kayıtları olduğu gibi döndürür, böylece önceki sınavlarda çıkan sorunun yalnızca sayısı farklı kopyası da son çareye kalır. Yapay zekâ istemine `§` kayıtları girmez.
- Ölçüm (5. sınıf Fen, 4 art arda 40 soruluk sınav, 3 seçim): önceki sınavlarla benzer 0–2 (önce 3–5).

## Fen tekrar filtresi sıkılaştırıldı
- Havuz yeterli (Fen 5: ünite başına 858–2977 soru, 438–1177 ayrık soru kökü); asıl tekrar, aynı senaryonun (ör. "Eylül, aynı oyuncak arabayı rampadan…") soru cümlesi farklı kelimelerle yazılıp tablo sayıları değişerek gelmesiydi.
- `_fen5_dupkey` / `store.add_stems`: pasaj ≥40 karakterse imza yalnızca pasajdan alınır (soru cümlesi ve tablo sayıları yok sayılır); 'geo' şekilli sorularda pasaj+soru+şekil verisi.
- Ölçüm (5. sınıf Fen, her ünitenin tek kazanımı, 20 soru × 3 art arda sınav): 10 üniteden 9'unda önceki sınavla benzer 0; birinde 1. Kuvvet ünitesi tek kazanımda 2–4 idi, sonra 0.

## 📖 Konu Anlatımı (yeni mod) — ilk konu: 5. sınıf MAT.5.3.7 İki Çemberin Kesişmesi
- Sınav türleri ekranında yeni kart "📖 Konu Anlatımı". `ui/anlatim` modülü: anlatım listesi (`LESSONS`) → seçilen anlatım adım adım animasyonlu (SVG çizim animasyonu, Önceki/Oynat/Sonraki, ok tuşları, nokta göstergesi).
- 14 adım: çember çizimi → kesişim noktaları → üçgen → kenarların anlamı → karar ağacı → 4 durum → her durum (ölçüler şekilde) → kenar/açı ilişkisi → özet tablosu → 4 soruluk mini sınama. Metindeki her ölçü şekilde de yazılı.
- Altta "🎯 Bu konudan 10/20/30 soru çöz": yalnızca MAT.5.3.7 kazanımından (şekilli) soru üretir.
- Yeni anlatım eklemek için `LESSONS`'a kayıt + HTML eklemek yeterli. Streamlit'te `st.iframe` varsa o, yoksa `components.html` kullanılır.
- Test: `tools/tests/test_anlatim.py`.

## Konu Anlatımı: 5. sınıf Fen – Kuvvetin Ölçülmesi ve Sürtünme
- `ui/anlatim` içine ikinci ders eklendi: kuvvet (itme/çekme, etkileri), newton ve dinamometre (yay uzaması animasyonlu, değerler şekilde), kütle–ağırlık, Dünya/Ay, sürtünme (yüzeye göre 2/5/8 N), özet ve 4 soruluk şekilli mini sınama.
- Ortak motor `_ANL_BASE`; ders yalnızca `STEPS`/`QZ` verir (`fig()` ile şekil). "Bu konudan soru çöz" ünitenin 4 kazanımından üretir.
- Tarayıcıda (Playwright) ekran görüntüleriyle kontrol edildi; uygulama içi gerçek tarayıcıda görülmedi.

## Konu Anlatımı: sesli anlatım
- Her derste "🔊 Ses" düğmesi: tarayıcının Türkçe sesiyle başlık + alt yazılar okunur (API yok). "Oynat" açıkken konuşma bitince sonraki adıma geçilir. Sesli okumada "3 N" → "3 newton", "=" → "eşittir".
- Sahte konuşma motoruyla Playwright'ta denendi (13 adım, 45 cümle sırayla); gerçek hoparlör sesi ve ses kalitesi denenmedi.

## Konu Anlatımı: 5. sınıf Fen – Canlılar Dünyası
- Üçüncü ders: 4 canlı grubu (bitki, hayvan, mantar, mikroskobik canlı), bitki/hayvan gruplama, şapkalı mantar (zehirli yenmez), bakteri/amip/öglena/paramesyum çizimleri, mikroskop güvenliği, özet, 4 soruluk şekilli sınama. "Soru çöz" ünitenin 5 kazanımından üretir.
- Hata düzeltildi: motorda tablo satırları (özet vb.) görünmüyordu; artık sırayla beliriyor (Kuvvet dersindeki tablolar da düzeldi).
- Playwright ekran görüntüleriyle denendi; uygulama içi gerçek tarayıcıda görülmedi.
