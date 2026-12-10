#!/usr/bin/env python3
"""Ana sayfayı, oyun sayfalarını, izlenebilir indirme yönlendirmelerini, QR'ları ve sitemap'i üretir.

Kullanım:  pip install segno  &&  python3 araclar/olustur.py
Veri: veri/oyunlar.json. Alan adı değişince yalnız "site" değerini değiştirip yeniden çalıştır.
Gizlilik, destek ve düello (d/) sayfalarına dokunmaz.
"""
import html, json, os, shutil
from datetime import date
from urllib.parse import quote

import segno

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(os.path.join(KOK, "veri", "oyunlar.json"), encoding="utf-8"))
SITE = V["site"].rstrip("/")
PT = V["apple_provider_token"]
BUGUN = date.today().isoformat()
e = lambda s: html.escape(s or "", quote=True)


def yaz(yol, icerik):
    yol = os.path.join(KOK, yol)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        f.write(icerik)


def magaza_url(o, kaynak):
    # ct = kampanya; App Store Connect > Uygulama Analizi > Kaynaklar > Kampanyalar'da görünür.
    return f"https://apps.apple.com/app/apple-store/id{o['appstore_id']}?pt={PT}&ct={quote(o['slug'] + '-' + kaynak)}&mt=8"


def izli(o, kaynak):
    return f"{SITE}/{o['slug']}/i/{kaynak}/"


def medya(o):
    d = os.path.join(KOK, o["slug"], "medya")
    ekran = sorted(f for f in os.listdir(d) if f.startswith("ekran-"))
    video = os.path.exists(os.path.join(d, "oynanis.mp4"))
    return ekran, video


def canli(o):
    return bool(o.get("appstore_id"))


def bas(baslik, aciklama, yol, goruntu, kok="", ek=""):
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<link rel="canonical" href="{SITE}/{yol}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(V['studyo'])}">
<meta property="og:url" content="{SITE}/{yol}">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:image" content="{goruntu}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{kok}site.css">
{ek}</head>
"""


def ust(kok=""):
    return f"""<header class="ust"><div class="kap">
<a class="marka" href="{kok or './'}"><span class="logo" aria-hidden="true"></span>{e(V['studyo'])}</a>
<nav><a href="{kok}#oyunlar">Oyunlar <span lang="en">/ Games</span></a></nav>
</div></header>
"""


def alt(kok=""):
    return f"""<footer class="alt"><div class="kap">
<p>© {date.today().year} {e(V['studyo'])}. Bağımsız mobil oyunlar. <span lang="en">Independent mobile games.</span></p>
<p class="soluk">Her oyunun destek ve gizlilik sayfası kendi sayfasında. <span lang="en">Support and privacy links are on each game's page.</span></p>
</div></footer>
"""


def rozet(o):
    return '<span class="rozet canli">App Store\'da</span>' if canli(o) else '<span class="rozet yakinda">Çok yakında</span>'


def indir_dugmesi(o, kok, kaynak="site", buyuk=False):
    if not canli(o):
        return '<span class="dugme pasif">Çok yakında <span lang="en">· Coming soon</span></span>'
    return (f'<a class="dugme{" buyuk" if buyuk else ""}" href="{kok}{o["slug"]}/i/{kaynak}/">'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M5 21h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            f'App Store\'dan indir</a>')


def qr_kutu(o, kok):
    if not canli(o):
        return ""
    return (f'<figure class="qr"><img src="{kok}{o["slug"]}/medya/qr.svg" width="112" height="112" alt="{e(o["ad"])} indirme QR kodu">'
            f'<figcaption>Telefonunla tara<br><span lang="en">Scan to download</span></figcaption></figure>')


def kart(o):
    ekran, video = medya(o)
    s = o["slug"]
    resimler = "".join(
        f'<img src="{s}/medya/{f}" alt="{e(o["ad"])} ekran görüntüsü {i}" loading="lazy">' for i, f in enumerate(ekran[:4], 1))
    yatay = " yatay" if o.get("ekran_yatay") else ""
    oyn = f'<a class="ikincil" href="{s}/#oynanis">▶ Oynanışı izle</a>' if video else ""
    return f"""<article class="kart{' sonuk' if not canli(o) else ''}" style="--vurgu:{o['renk']}" id="{s}">
<div class="kart-bas">
<img class="ikon" src="{s}/medya/ikon.png" width="72" height="72" alt="">
<div><h3><a href="{s}/">{e(o['ad'])}</a></h3><p class="tur">{e(o['tur'])} <span lang="en">· {e(o['tur_en'])}</span></p>{rozet(o)}</div>
</div>
<p>{e(o['kisa'])}</p>
<p class="en" lang="en">{e(o['kisa_en'])}</p>
<div class="serit{yatay}">{resimler}</div>
<div class="kart-alt">
<div class="eylem">{indir_dugmesi(o, '')}{oyn}<a class="ikincil" href="{s}/">Ayrıntılar →</a></div>
{qr_kutu(o, '')}
</div>
</article>
"""


def ana_sayfa():
    canlilar = [o for o in V["oyunlar"] if canli(o)]
    yakinda = [o for o in V["oyunlar"] if not canli(o)]
    ikonlar = "".join(f'<a href="#{o["slug"]}"><img src="{o["slug"]}/medya/ikon.png" alt="{e(o["ad"])}" width="64" height="64"></a>' for o in V["oyunlar"])
    goruntu = f"{SITE}/kacakaslan/og.png"
    sayfa = bas(f"{V['studyo']} | Mobil oyunlar / Mobile games",
                "Brick Bloom'un iPhone ve iPad oyunları: Casebound, Bulmivo, Kaçak Aslan, Thunder Rods, Brickwright, Beşinci Sandalye ve yakında gelenler.",
                "", goruntu)
    sayfa += f"""<body>
{ust()}
<main>
<section class="kahraman"><div class="kap">
<p class="ust-yazi">Bağımsız mobil oyun stüdyosu</p>
<h1>Kısa molalar için<br>özenle yapılmış oyunlar.</h1>
<p class="giris">Dedektif bulmacalarından sonsuz koşuya, şehir kurmaktan hikâye oyunlarına. Hepsi iPhone ve iPad için, hepsi aynı küçük ekipten.</p>
<p class="giris en" lang="en">Small games, made with care: detective puzzles, endless runs, city building and story games for iPhone and iPad.</p>
<div class="ikon-dizi">{ikonlar}</div>
</div></section>

<section id="oyunlar" class="kap">
<h2>Oyunlar <span lang="en">/ Games</span></h2>
<div class="izgara">
{''.join(kart(o) for o in canlilar)}
</div>
</section>

<section id="yakinda" class="kap">
<h2>Çok yakında <span lang="en">/ Coming soon</span></h2>
<div class="izgara">
{''.join(kart(o) for o in yakinda)}
</div>
</section>
</main>
{alt()}
</body>
</html>
"""
    yaz("index.html", sayfa)


def oyun_sayfasi(o):
    s = o["slug"]
    ekran, video = medya(o)
    kok = "../"
    og = f"{SITE}/{s}/og.png" if os.path.exists(os.path.join(KOK, s, "og.png")) else f"{SITE}/{s}/medya/{ekran[0]}"
    ek = f'<meta name="theme-color" content="{o["renk"]}">\n<link rel="icon" href="medya/ikon.png">\n<link rel="apple-touch-icon" href="medya/ikon.png">\n'
    if canli(o):
        ek += f'<meta name="apple-itunes-app" content="app-id={o["appstore_id"]}">\n'
        ld = {
            "@context": "https://schema.org", "@type": ["MobileApplication", "VideoGame"],
            "name": o["ad"], "alternateName": o["ad_en"], "description": o["uzun_en"],
            "url": f"{SITE}/{s}/", "image": og, "operatingSystem": "iOS",
            "applicationCategory": "GameApplication", "genre": o["tur_en"],
            "sameAs": [f"https://apps.apple.com/app/id{o['appstore_id']}"],
            "installUrl": f"https://apps.apple.com/app/id{o['appstore_id']}",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE},
        }
        ek += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    sayfa = bas(f"{o['ad']} ({o['ad_en']}) | {o['tur']}, iPhone oyunu" if o["ad"] != o["ad_en"] else f"{o['ad']} | {o['tur']}, iPhone oyunu",
                o["kisa"] + " " + o["kisa_en"], f"{s}/", og, kok, ek)
    yatay = " yatay" if o.get("video_yatay") else ""
    vid = ""
    if video:
        vid = f"""<div class="video{yatay}" id="oynanis"><video src="medya/oynanis.mp4" poster="medya/oynanis.jpg" autoplay muted loop playsinline preload="metadata" controls aria-label="{e(o['ad'])} oynanış videosu"></video></div>"""
    else:
        vid = f'<div class="video" id="oynanis"><img src="medya/{ekran[0]}" alt="{e(o["ad"])} ekran görüntüsü"></div>'
    galeri_yatay = " yatay" if o.get("ekran_yatay") else ""
    galeri = "".join(f'<img src="medya/{f}" alt="{e(o["ad"])} ekran görüntüsü {i}" loading="lazy">' for i, f in enumerate(ekran, 1))
    durum = ("" if canli(o) else
             '<p class="not">Bu oyun şu an hazırlanıyor ve çok yakında App Store\'da. <span lang="en">This game is in the works and coming soon to the App Store.</span></p>')
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(kok)}
<main class="kap oyun">
<nav class="iz"><a href="../">Oyunlar</a> / {e(o['ad'])}</nav>
<section class="oyun-bas">
<div class="oyun-metin">
<div class="kart-bas"><img class="ikon" src="medya/ikon.png" width="96" height="96" alt=""><div><h1>{e(o['ad'])}</h1><p class="tur">{e(o['tur'])} <span lang="en">· {e(o['tur_en'])}</span></p></div></div>
{rozet(o)}
<p class="giris">{e(o['uzun'])}</p>
<p class="en" lang="en">{e(o['uzun_en'])}</p>
{durum}
<div class="kart-alt">{'<div class="eylem">' + indir_dugmesi(o, kok, buyuk=True) + '</div>'}{qr_kutu(o, kok)}</div>
</div>
{vid}
</section>
<section>
<h2>Ekran görüntüleri <span lang="en">/ Screenshots</span></h2>
<div class="galeri{galeri_yatay}">{galeri}</div>
</section>
<section class="baglantilar">
<a href="support/">Destek <span lang="en">/ Support</span></a>
<a href="privacy/">Gizlilik Politikası <span lang="en">/ Privacy Policy</span></a>
</section>
</main>
{alt(kok)}
</body>
</html>
"""
    yaz(f"{s}/index.html", sayfa)


def yonlendirme(o, kaynak):
    hedef = magaza_url(o, kaynak)
    yaz(f"{o['slug']}/i/{kaynak}/index.html", f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(o['ad'])} · App Store</title>
<meta http-equiv="refresh" content="0; url={e(hedef)}">
<link rel="canonical" href="{SITE}/{o['slug']}/">
<script>location.replace({json.dumps(hedef)});</script>
<style>body{{font:17px -apple-system,system-ui,sans-serif;display:grid;place-items:center;min-height:90vh;margin:0;text-align:center}}a{{color:#b5472b}}</style>
</head><body><p>App Store'a yönlendiriliyorsun…<br><a href="{e(hedef)}">{e(o['ad'])} uygulamasını App Store'da aç</a></p></body></html>
""")


def qr(o):
    q = segno.make(izli(o, "qr"), error="m")
    q.save(os.path.join(KOK, o["slug"], "medya", "qr.svg"), scale=4, border=2, dark="#1d1a17", light="#ffffff")
    # Afiş/kartvizit için ayrı kaynak, böylece basılı QR'dan gelenler sitedekinden ayrı sayılır.
    segno.make(izli(o, "baski"), error="m").save(os.path.join(KOK, o["slug"], "medya", "qr-baski.svg"), scale=10, border=4)


def sitemap():
    satir = [f"  <url><loc>{SITE}/</loc><lastmod>{BUGUN}</lastmod></url>"]
    for o in V["oyunlar"]:
        satir.append(f"  <url><loc>{SITE}/{o['slug']}/</loc><lastmod>{BUGUN}</lastmod></url>")
        for alt_ in ("support", "privacy"):
            if os.path.exists(os.path.join(KOK, o["slug"], alt_, "index.html")):
                satir.append(f"  <url><loc>{SITE}/{o['slug']}/{alt_}/</loc></url>")
    yaz("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(satir) + "\n</urlset>\n")


def baglanti_listesi():
    m = ["# İzlenebilir indirme bağlantıları", "",
         "Bu dosya `araclar/olustur.py` ile üretilir; elle düzenleme.", "",
         "Her bağlantı App Store'a `ct=<oyun>-<kaynak>` kampanya etiketiyle gider. Sonuçlar:",
         "**App Store Connect → Uygulama Analizi → Edinme (Acquisition) → Kampanyalar**. "
         "Sayfa görüntüleme, indirme ve satın alma kampanya başına ayrı görünür (Apple yalnız yeterli sayıya ulaşınca gösterir).", "",
         "Yeni kaynak eklemek için `veri/oyunlar.json` içindeki `kaynaklar`'a satır ekleyip betiği yeniden çalıştır.", ""]
    for o in V["oyunlar"]:
        if not canli(o):
            m += [f"## {o['ad']}", "", "Henüz yayında değil; App Store kimliği eklenince bağlantılar üretilir.", ""]
            continue
        m += [f"## {o['ad']}", "", "| Kaynak | Bağlantı | Kampanya (ct) |", "|---|---|---|"]
        for k, ad in V["kaynaklar"].items():
            m.append(f"| {ad} | {izli(o, k)} | `{o['slug']}-{k}` |")
        m += ["", f"Basılı QR: `{o['slug']}/medya/qr-baski.svg` (`{o['slug']}-baski`)", ""]
    yaz("BAGLANTILAR.md", "\n".join(m))


def main():
    for o in V["oyunlar"]:
        i_dizin = os.path.join(KOK, o["slug"], "i")
        if os.path.isdir(i_dizin):
            shutil.rmtree(i_dizin)
        if canli(o):
            for k in V["kaynaklar"]:
                yonlendirme(o, k)
            qr(o)
        oyun_sayfasi(o)
    ana_sayfa()
    sitemap()
    baglanti_listesi()
    print("tamam:", len(V["oyunlar"]), "oyun,", len(V["kaynaklar"]), "kaynak")


if __name__ == "__main__":
    main()
