# Brick Bloom oyun sitesi

Düz HTML, GitHub Pages'te yayında; sunucuda derleme adımı yoktur.

## Neyi kim üretir

Site her oyunun App Store'da desteklediği her dilde yayınlanır: Türkçe kökte (`/`), diğerleri `/<dil>/` altında (en, de, fr, es, it, pt, ja, ko, zh, ru, pl, nl, id, vi). Elle düzenleme; şu üç betiği sırayla çalıştır:

```
pip install segno pillow
python3 araclar/magaza_verisi.py    # App Store'dan diller, ad, tür, açıklama, puan, dile özel ekranlar -> veri/magaza/, <oyun>/medya/<dil>/
python3 araclar/paylasim_gorseli.py # her dil için 1200x630 paylaşım görseli (macOS yazı tipleri gerekir)
python3 araclar/olustur.py          # sayfalar, yönlendirmeler, QR, sitemap, BAGLANTILAR.md
# git push, yayına girmesini bekle, sonra:
python3 araclar/indexnow.py         # değişen sayfaları Bing/Yandex'e bildirir (IndexNow)
```

- **Günlük güncelleme:** `.github/workflows/gunluk-magaza.yml` her gün 07.17'de `magaza_verisi.py`'yi, veri değiştiyse `olustur.py`'yi çalıştırıp yayınlar. Üretilen sayfaları elle düzenleme, ilk değişiklikte silinir. Mağazada değişen ikon ve ekran görüntülerini de aynı iş yeniler; paylaşım görselleri ve videolar elle yenilenir.
- Oyun metinleri App Store'da yayındaki metinlerdir; değiştirmek için mağaza metnini güncelle, `magaza_verisi.py`'yi yeniden çalıştır.
- Arayüz yazıları (düğmeler, başlıklar) `veri/arayuz.json`'da, 15 dilde. Yeni dil = buraya bir blok + `magaza_verisi.py` içindeki `MAGAZA` eşlemesi.
- Oynanış videoları `<oyun>/medya/oynanis-<dil>.mp4`; o dil yoksa en → tr → `hepsi` sırasıyla düşer.
- Henüz yayında olmayan oyunların metni `veri/oyunlar.json`'da, yalnız tr/en.
- `<oyun>/i/<kaynak>/`: izlenebilir indirme yönlendirmeleri (App Store `ct=<oyun>-<kaynak>`); site düğmesi ve QR dile göre ayrı (`site-de`, `qr-ja`…).
- Sosyal hesaplar `veri/oyunlar.json` → `sosyal`.

Elle yazılanlar ve betiklerin dokunmadığı yerler: `<oyun>/privacy/`, `<oyun>/support/`, düello sayfaları `<oyun>/d/`, `.well-known/`, `app-ads.txt`, `404.html`. Ana ve oyun sayfalarının stili `site.css`, dil önerisi `site.js`.

## Günlük bulmacalar ("Bugün oyna")

`/casebound/daily/` (vaka) ve `/dugum/daily/` (Bulmivo Taç), 15 dilde. Sayfaları `olustur.py` kurar; oyun `gunluk.js` + `gunluk.css`, metinler `veri/gunluk.json` ve Casebound'un kendi çevirilerinden gelen `veri/gunluk-arayuz.json`. Bulmaca no = 22 Aralık 2026'dan bu yana geçen gün + 1; 364 bulmaca dolunca başa döner. Yerelde `?gun=12` ile istenen gün açılır.

Bulmacaları oyunların kendi motoru üretir (tek çözümlü). Yeniden üretmek için dotnet ve oyun depoları (`~/Projeler/murdoku`, `~/Projeler/bulmaca`) gerekir; yayındaki bulmacaların sırası değişmesin diye gerekmedikçe çalıştırma:

```
cd araclar/gunluk
dotnet run -c Release -- /tmp/vaka ~/Projeler/murdoku/Unity/Assets/Resources/Localization
python3 gorseller.py /tmp/vaka ~/Projeler/murdoku      # görseller + casebound/daily/veri/
dotnet run -c Release -- ../../dugum/daily/veri ~/Projeler/murdoku/Unity/Assets/Resources/Localization tac
```

İndirmeler `ct=<oyun>-gunluk` ile, oynayanlar Analytics'te `gunluk_basla`, `gunluk_bitti`, `gunluk_paylas` olaylarıyla görünür.

## Yeni oyun / oyun yayına girince

1. `veri/oyunlar.json`'a oyunu ekle; yayında değilse `appstore_id: null` (kartta "Çok yakında" görünür; App Store incelemesine gönderilince `"inceleme_id": "<kimlik>"` ekle, oyun "Oyunlar" bölümüne geçer) ve `<oyun>/medya/` içine `ikon.png` (256 px) ile `ekran-1.jpg`… koy.
2. Varsa `oynanis-<dil>.mp4` + `.jpg` (afiş karesi) ekle. Videoyu sessiz, ~960 px, CRF 28 ile sıkıştır.
3. Yayına girince `appstore_id`'yi yaz ve üç betiği çalıştır: diller, ekranlar, yönlendirmeler ve QR kendiliğinden oluşur. `ekran-*.jpg`'ler artık `<oyun>/medya/<dil>/` altından gelir.

## Alan adına taşıma

`veri/oyunlar.json` içindeki `site` değerini yeni alan adıyla değiştir, betiği çalıştır, dosyaları yeni yere koy. Sayfa içi bağlantılar görelidir. Eski `brick-bloom.github.io/<oyun>/i/...` bağlantıları basılı QR'larda yaşamaya devam edeceği için bu depoyu yönlendirme olarak açık tut.

## Gizlilik, destek ve şartlar sayfaları

Görünümü `araclar/hukuk_tasarim.py` + `hukuk.css` + `hukuk.js` kurar. Metin `<section id="<dil>">` içinde durur; betik ona dokunmaz, çevresini kurar. `*_hukuk.py` betikleri bunu kendileri çağırır. Sayfayı elle ya da `kittogether_android.py` ile değiştirdiysen, veya yeni sayfa eklediysen (sekmeler için) `python3 araclar/hukuk_tasarim.py` çalıştır. Çapaları (`#en`, `#pt-BR`…) ve adresleri değiştirme: App Store, Google Play ve oyunlar bunlara bağlı.

Gizlilik politikası yazarken metni o oyunun gerçek davranışına göre yaz; kopyalayıp yalnız adı değiştirme.

## Tarayıcı demosu (Kaçak Aslan)

`/kacakaslan/demo/` ve `/<dil>/kacakaslan/demo/`. Oyunun kendi koşusu, WebGL derlemesi olarak (yaklaşık 28 MB, yalnız "Oyna"ya basınca iner).

- Metinler `veri/demo.json`, davranış `demo.js`, görünüm `demo.css`. Sayfaları ve ana sayfadaki kartı `araclar/olustur.py` üretir.
- Derleme dosyaları `kacakaslan/demo/oyun/`. Yenilemek için Aslan deposunda `tools/web-demo/README.md`.
- `?sessiz=1` sesi kapatır (denetim için).
- App Store bağlantısı `ct=kacakaslan-demo` ile ayrışır. Analytics olayları: `demo_yukle`, `demo_basladi`, `demo_bitti`, `demo_tekrar`, `demo_kalite`, `demo_hata`.

## Çerçeveli tarayıcı denemeleri

`/<oyun>/demo/` ve `/<dil>/<oyun>/demo/`; hepsinin listesi `/play/`. Oyunun web derlemesi çerçeve içinde çalışır, yalnız "Oyna"ya basınca iner. Şu an: Thunder Rods, Casebound, Bulmivo (`dugum`), Magnet Haul, Griddle Road, Kibble Ranch, Koko Factory (klasörü olan yayınlanır).

- Yeni deneme eklemek: derlemeyi `<oyun>/demo/oyun/` altına koy (kendi `index.html`'i `?dil=` ve `?sessiz=1` okur; üst sayfaya `{demo:"yukle"|"hazir"|"hata"}` yollar, `{duraklat:true|false}` alır), `olustur.py` içindeki `CERCEVELI` sözlüğüne satır ekle, metinleri `veri/deneme.json`'a yaz, `<oyun>/medya/demo-kare.webp` (208 px) ve `demo-afis.webp` koy.
- `DENEME_DIL`: denemede yazısı eksiksiz görünen diller. Ötekilerde deneme İngilizce açılır ve sayfa bunu söyler. Yeni derlemede Japonca, Korece ve Çinceyi gözle denetle: yazı tipi pakette yoksa yazılar hiç görünmez.
- Mağazadaki oyunlarda 5 dakika sonra uygulama önerilir; yayında olmayanlarda süre sınırı yoktur.
- Unity derlemelerini yenilerken yalnız `Build/`, `StreamingAssets/` ve `portal.js` kopyalanır; `index.html` siteye özeldir. Magnet Haul'unki oyunun deposuna dokunmadan `ajanlar/web-portal-yayinci/magnethaul-web-demo/derle.sh` ile derlenir (güncel HEAD'in kopyasından, ~10 dakika). Olay adları Kaçak Aslan demosuyla aynı, `oyun` alanı ayırır.

## Bulmaca arşivi ve seri

- `/dugum/daily/?tarih=2026-12-20` son 30 günden birini açar. Arşiv çözümleri seriyi değiştirmez, analytics'te `arsiv: true` taşır.
- İlerleme tarayıcıda durur: `gunluk-<tur>` (bugün), `gunluk-<tur>-a<no>` (arşiv), `gunluk-<tur>-seri`. Ana sayfadaki kart seriyi buradan gösterir (`site.js`).

## Rehberler, yenilikler, test

- **Rehberler** (`/guides/`): metinler `veri/rehber.json`, örnek çizimler `olustur.py` içindeki `rehber_sekli`. Örnek bulmacaların tek çözümü vardır; kareleri değiştirirsen metni ve çizimi birlikte değiştir. İndirme kaynağı `ct=<oyun>-rehber`. Oyun rehberleri (`brickwright-tips`, `thunder-rods-tips`, `kacak-aslan-tips`, `fifth-chair-tips`) oyunların kodundaki kurallara ve kendi çevirilerindeki terimlere dayanır; oyunda kural değişirse metni de güncelle. Gösterilen ekranlar `REHBER_EKRAN`.
- **Yenilikler** (`/news/`): sürüm notları her üretimde App Store verisinden `veri/surumler.json` içine birikir. Elle iş yok.
- **Test** (`/quiz/`): sorular `veri/ekler.json`, puanlar `olustur.py` içindeki `TEST_PUAN`, davranış `test.js`. Yeni oyun yayına girince `TEST_OYUN`, `TEST_PUAN` ve `neden` metnini güncelle. İndirme kaynağı `ct=<oyun>-test`. Olaylar: `test_basla`, `test_sonuc`, `test_paylas`.

## Günlük nonogram, meydan okuma, yazdırılabilir sayfalar, gömme

- **Günlük nonogram:** `/dugum/nonogram/`. 364 bulmaca `dugum/daily/veri/nono.json` içinde; `araclar/gunluk/Program.cs` `nono` kipi üretir (Bulmivo'nun motoru, tek çözümlü ve tahminsiz). Yayınlanmış bulmacaların sırası değişmez.
- **Meydan okuma:** `?tarih=YYYY-MM-DD&rakip=<saniye>-<ipucu>`. Sunucu yok; bağlantı 30 gün geçerli, sonra günün bulmacası açılır. Olaylar: `meydan_gonder`, `meydan_geldi`, `meydan_kazandi`, `meydan_bitti`; kaynak `utm_medium=meydan`.
- **Günlük Sudoku, Binairo, Köprüler:** `/dugum/sudoku/`, `/dugum/binairo/`, `/dugum/bridges/`. 364'er bulmaca `dugum/daily/veri/{sudoku,ikili,kopru}.json`; `araclar/gunluk/Program.cs` aynı adlı kiplerle üretir (`dotnet run -c Release -- ../../dugum/daily/veri <Localization klasörü> sudoku`), Bulmivo'nun motoru, tek çözümlü ve tahminsiz; hafta sonu daha zor. Kural ve çözüm taktikleri 15 dilde `veri/bulmacalar.json`. Yazdırılabilir paketlerinin verisi `veri/yazdir-izgara.json` (`Program.cs … yazdir-izgara`, çıktı klasörü `veri`); PDF için `TUR=sudoku,binairo,bridges`. Rehberleri `/guides/{sudoku,binairo,bridges}/`. Yayınlanmış sıra değişmez.
- **Alıştırma:** `/practice/` ve altındaki altı tür (vaka, Sudoku, nonogram, taç, Binairo, Köprüler); üç seviye × 60 bulmaca. Vakalar `casebound/practice/veri` (`Program.cs … alistirma-vaka`, sonra `gorseller.py <çıktı> <casebound deposu> casebound/practice/veri`); ötekiler `dugum/practice/veri/*.json`, `Program.cs … alistirma` üretir (çıktı klasörü `dugum/practice/veri`). Metinler `veri/alistirma.json`. Adres `?seviye=1-3&no=1-60`; ilerleme `alistirma-<tür>-<seviye>-<no>`. Yayınlanmış sıra değişmez. Olaylar `alistirma_basla`, `alistirma_bitti`; indirme kaynağı `alistirma`.
- **Haftanın büyük bulmacası:** `/weekly/`; pazar günü yenilenir, 1. hafta 20 Aralık 2026. 54 hafta, altı tür sırayla (`HAFTA_SIRA`, `Program.cs … haftalik` ile aynı). Veri `dugum/weekly/veri/<0-53>.json`; üretimden sonra `gorseller.py <çıktı> <casebound deposu> dugum/weekly/veri`. Yayınlanmış sıra değişmez. Kayıt `haftalik`, `haftalik-a<hafta>`; olaylar `haftalik_basla`, `haftalik_bitti`, `haftalik_kart`; indirme kaynağı `haftalik`. Yerelde `?gun=2` ikinci haftayı açar.
- **Benim sayfam:** `/my-page/` (`ben.js`), arama motorlarına kapalı; yalnız tarayıcıdaki kayıtları okur. 30 günden eski günlük kayıtlar silinirken sayısı `gunluk-ozet`'e eklenir.
- **Sudoku çözücü:** `/sudoku-solver/` (`cozucu.js`); tek aday, gizli tek, kilitli aday, açık ikili/üçlü, gizli ikili, X-Wing; yetmezse çözümden bir kare açtığını söyler. Olaylar `cozucu_adim`, `cozucu_hepsi`.
- **Nonogram yapıcı ve çözücü:** `/nonogram-maker/`, `/nonogram-solver/` (`nonogram.js`, metinler `veri/nonogram.json`). Çizilen resim yalnız adresin `#` sonrasında taşınır (`#10-<onaltılık>`), sunucuya gitmez; Analytics'e gönderilen adresten de `#` sonrası atılır. Bağlantıya serbest yazı eklenmez (sitemizin adresinde başkasının metni görünmesin). Biçim değişirse eski bağlantılar da açılmalı. Kayıtlar `nono-cizim`, `nono-gelen`, `nono-cozucu`; olaylar `nono_yap_paylas|basla|bitti|foto|png`, `nono_cozucu_adim|hepsi`; indirme kaynağı `nonogram`.
- **Mağaza durumu kendiliğinden ilerler:** `inceleme_id`'si olan oyun "App Store onayında" rozetiyle "Oyunlar"da durur; denemesi varsa ana düğme "Tarayıcıda dene" olur. `"play": "<paket adı>"` olan oyunda sayfa açılana kadar "Google Play'de yakında" yazar. Günlük iş (`magaza_verisi.py`) iki mağazaya her gün bakar; oyun açılınca `appstore_id` / `"play_yayinda": true` alanını kendisi yazar, indirme düğmeleri, QR'lar ve `/<oyun>/i/play/` yönlendirmesi o gün çıkar. Play açılınca Android'den gelen eski `/i/<kaynak>/` bağlantıları da Play'e gider.
- **Kareler, videolar, ikonlar güncel kalsın:** mağazadaki oyunun ikonu ve ekran görüntüleri değişince günlük iş kendisi yeniler. Henüz açılmamış oyunun karelerini ve bütün oyunların videolarını `connect_medya.py <oyun>` App Store Connect'teki son sürümden dil dil alır (`--bak` yalnız karşılaştırır); ardından `paylasim_gorseli.py <oyun>` ve `olustur.py`. Hiç gönderilmemiş oyunun kimliği `"connect_id"` alanında durur, gönderilince `"inceleme_id"` olur.
- **Alt bölüm:** `olustur.py` `alt()`; bilgisayarda beş, tablette üç, telefonda iki sütun. Gizlilik/destek sayfalarının altlığı ve üst menüsü `hukuk_tasarim.py` `altlik()` ile dil dil üretilir (`hukuk.js` okunan dilinkini gösterir). Sosyal simgeler `medya/simge.svg`. Bütün hukuk sayfalarının listesi `/legal/`.
- **Ana sayfa, telefon:** "Tarayıcında oyna", "Bugün oyna", "Mini oyunlar" ve "Çok yakında" yana kayan sıralardır (`site.css` sonu); alt alta dizilirse oyunlar 5.200 piksel aşağıda kalıyor (yana kayınca 2.100).
- **Öğretmen paketi:** `/teachers/`, PDF `pdf/classroom-<dil>.pdf` (`TUR=classroom pdf_uret …`), veri `veri/sinif.json` (`Program.cs … sinif`).
- **Çıkış takvimi:** yakındaki oyuna `veri/oyunlar.json`'da `"cikis": "2027-01-31"` yazılınca sayfasında tarih ve "Takvime ekle" bağlantısı (`<oyun>/medya/takvim-<dil>.ics`) görünür. Tarih yoksa hiçbir şey görünmez. Metinlerin hepsi `veri/bolumler.json`.
- **Yazdırılabilir:** `/print/` ve altındaki altı paket; veri `veri/yazdir.json`, günlük havuzdan ayrı bulmacalar. Yeni paket: `Program.cs … yazdir` → `araclar/gunluk/yazdir_hazirla.py` → `olustur.py` → `araclar/pdf_uret.swift` (Mac'te, yerel sunucu açıkken; `/pdf/*.pdf`). Metin ya da `yazdir.css` değişirse PDF'ler yeniden üretilir; günlük iş PDF üretmez. Olaylar: `pdf_indir`, `yazdir`; indirme kaynağı `yazdir`.
- **Gömme:** `/embed/` kod kutuları; çerçeveler `/embed/murder-mystery|crown|nonogram/` (noindex, ölçüm yok). Bu adresler başka sitelerde durur, **değiştirilmez**. Kaynak: `utm_source=embed`, indirme `embed`; kopyalama olayı `embed_kopya`.
- Metinler `veri/ekler.json` → `yeni`.
- **Tahta boyutu:** `gunluk.js` `oturt()` kareyi tam ekran pikseline yuvarlar ve tahtayı pencere yüksekliğine sığdırır; yeni tahtalar da bununla boyutlanır. Çizgiler tam piksel (1px/2px), `.5px` kullanılmaz.

## Keşfet sayfaları, ana ekran ve haber akışı

- `/games/` ve `/games/<tür>/`: türüne göre oyunlar; hangi oyunun hangi türde olduğu `olustur.py` içindeki `KONU`.
- `/videos/` ve `/<oyun>/video/`: oynanış videosu olan her oyun için ayrı izleme sayfası (`oynanis-*.mp4` eklenince kendiliğinden oluşur).
- `/wallpapers/`: görseller `araclar/duvar_kagidi.py` ile oyun depolarından üretilir (`medya/duvar/`, `veri/duvar.json`).
- `manifest.webmanifest` + `sw.js`: site ana ekrana eklenebilir, açılmış sayfalar internetsiz de açılır. `sw.js` davranışı değişirse içindeki `AD` sürümünü artır.
- `/<dil>/feed.xml`: sürüm yenilikleri (RSS). Bu sayfaların metinleri: `veri/kesfet.json`.

## Mini oyunlar, kart hazırlama, rozetler

- `/jigsaw/`, `/memory/`, `/cards/`, `/badges/`: `mini.js` + `mini.css`; metinler `veri/mini.json` (15 dil). Sunucu yok, ilerleme tarayıcıda durur (`localStorage`: `yapboz-*`, `hafiza-*`, `nisan`, `denenen`).
- Kare görseller `araclar/kare_gorsel.py` ile `medya/duvar/` çizimlerinden kesilir (`medya/kare/`, `veri/kare.json`). Yeni resim eklemek için `KESIM` listesinin sonuna satır ekle.
- Rozet eklemek: `veri/mini.json` içinde `nisan`, `olustur.py` içinde `NISAN`, kazanıldığı yerde `nisanVer("ad")`.
- Ölçüm olayları: `yapboz_bitti`, `hafiza_bitti`, `kart_hazir`, `rozet`, `yapboz_paylas`, `hafiza_paylas`.
