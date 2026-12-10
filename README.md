# Brick Bloom oyun sitesi

Düz HTML, GitHub Pages'te yayında; sunucuda derleme adımı yoktur.

## Neyi kim üretir

`araclar/olustur.py` şunları `veri/oyunlar.json`'dan üretir (elle düzenleme, betiği yeniden çalıştır):

- `index.html`: ana sayfa
- `<oyun>/index.html`: oyun sayfası (görseller, oynanış videosu, indirme düğmesi, QR)
- `<oyun>/i/<kaynak>/`: izlenebilir indirme yönlendirmeleri (App Store `ct=<oyun>-<kaynak>`)
- `<oyun>/medya/qr.svg`, `qr-baski.svg`: QR kodları
- `sitemap.xml`, `BAGLANTILAR.md` (paylaşılacak bağlantıların listesi)

```
pip install segno
python3 araclar/olustur.py
```

Elle yazılanlar ve betiğin dokunmadığı yerler: `<oyun>/privacy/`, `<oyun>/support/`, düello sayfaları `<oyun>/d/`, `.well-known/`, `app-ads.txt`, `style.css` (gizlilik/destek sayfalarının stili). Ana ve oyun sayfalarının stili `site.css`.

## Yeni oyun / oyun yayına girince

1. `veri/oyunlar.json`'a oyunu ekle; yayında değilse `appstore_id: null` (kartta "Çok yakında" görünür).
2. `<oyun>/medya/` içine `ikon.png` (256 px), `ekran-1.jpg`… ve varsa `oynanis.mp4` + `oynanis.jpg` (afiş karesi) koy. Videoyu sessiz, ~960 px, CRF 28 ile sıkıştır.
3. Yayına girince `appstore_id`'yi yaz, betiği çalıştır: yönlendirmeler ve QR kendiliğinden oluşur.

## Alan adına taşıma

`veri/oyunlar.json` içindeki `site` değerini yeni alan adıyla değiştir, betiği çalıştır, dosyaları yeni yere koy. Sayfa içi bağlantılar görelidir. Eski `brick-bloom.github.io/<oyun>/i/...` bağlantıları basılı QR'larda yaşamaya devam edeceği için bu depoyu yönlendirme olarak açık tut.

Gizlilik politikası yazarken metni o oyunun gerçek davranışına göre yaz; kopyalayıp yalnız adı değiştirme.
