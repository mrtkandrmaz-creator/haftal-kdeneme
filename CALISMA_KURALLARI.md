# Çalışma kuralları (geliştirici notu)

1. **Tek kaynak: bu depo.** `app.py` ve `tools/` yalnızca burada düzenlenir. Başka bir klasördeki kopyaya yazılmaz, kopyalanıp geri getirilmez
   (iki kez eski kopya yeni düzeltmeyi ezdi: `_CONTENT_TITLES` 30 başlık kaybetti, bir düzeltme geri alındı).
2. **Push öncesi:** `python tools/run_checks.py` (hepsi geçmeli). Yeni soru kalıbı yazdıysan ayrıca
   `python tools/kalip_denetle.py <kalıp_adı|önek_>` (hata 0, uyarı 0 hedeflenir).
3. **Havuzu yeniden kurduysan** `python tools/tutarlilik_taramasi.py 5` ve `python tools/kapsam_raporu.py 5 KAPSAM_RAPORU_5.md`.
4. **Gece botu** `pool/` dosyalarını yeniden yazar. Rebase çakışmasında havuz dosyaları için kendi sürümünü al (`git checkout --theirs -- pool/...`), kod dosyalarında asla.
5. **Yeni tablo kalıbı (`_mk_swap` / `_mk_behav`)**: başlığı `tools/build_local_pool.py` içindeki `_CONTENT_TITLES` listesine ekle (`test_icerik_basliklari` zorlar);
   kazanım etiketli (`ITEM`) bir üniteye ekliyorsan aynı etiketi ver (zor sürüm `_5` dahil).
6. **Otomatik doğrulama:** gece `tools/oto_dogrulama.py` çalışır; `YEREL_DOGRULAMA_RAPORU.md` (karantinadaki kalıplar, hata oranı yüksek kalıplar) haftada bir bakılacak tek insan adımı; kalıp düzeltilince `pool/oto_dogrulama.json` içindeki `karantina` girdisini sil.
7. **Geçici dosyalar:** araçlar `/tmp/dm_pkg_*` bırakıyorsa `find /tmp -maxdepth 1 -name 'dm_pkg_*' -print0 | xargs -0 rm -rf` (artık otomatik temizleniyor).
