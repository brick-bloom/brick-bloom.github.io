#!/usr/bin/env python3
"""Siteyi her oyunun desteklediği her dilde üretir.

Sıra:  python3 araclar/magaza_verisi.py   (App Store'dan diller, metinler, puanlar, ekranlar)
       python3 araclar/paylasim_gorseli.py (1200x630 paylaşım görselleri)
       python3 araclar/olustur.py          (sayfalar, yönlendirmeler, QR, sitemap)
Gerekenler: pip install segno pillow

Türkçe kökte (/), diğer diller /<dil>/ altında. Alan adı değişince veri/oyunlar.json içindeki "site"ı değiştir.
Google Analytics kimliği veri/oyunlar.json "analytics" alanında; boşsa etiket eklenmez.
Kendi cihazını sayımdan çıkarmak için siteyi bir kez ?dahili=1 ile aç (geri almak: ?dahili=0); localhost her zaman dahili sayılır.
Gizlilik, destek ve düello (d/) sayfalarına dokunmaz (onların tasarımı: hukuk_tasarim.py).
"""
import hashlib, html, json, os, re, shutil
from datetime import date
from urllib.parse import quote

import segno
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
oku = lambda *p: json.load(open(os.path.join(KOK, *p), encoding="utf-8"))
V = oku("veri", "oyunlar.json")
T = oku("veri", "arayuz.json")
GT = oku("veri", "gunluk.json")          # günlük bulmaca sayfalarının metinleri, 15 dil
DT = oku("veri", "demo.json")            # Kaçak Aslan tarayıcı demosu
ET = oku("veri", "ekler.json")            # arşiv, rehber listesi, yenilikler, test ve Thunder Rods demosu metinleri
YZ = {**oku("veri", "yazdir.json"), **oku("veri", "yazdir-izgara.json")}         # yazdırılabilir bulmacalar (araclar/gunluk/yazdir_hazirla.py)
RT = oku("veri", "rehber.json")          # rehber yazıları
KT = oku("veri", "kesfet.json")         # duvar kâğıtları, videolar, türüne göre oyunlar, ana ekrana ekleme
BT = oku("veri", "bulmacalar.json")     # Sudoku, Binairo ve Köprüler: kurallar, taktikler
MT = oku("veri", "mini.json")            # yapboz, hafıza oyunu, kart hazırlama, rozetler
KARE = oku("veri", "kare.json")        # araclar/kare_gorsel.py üretir
DUVAR = oku("veri", "duvar.json")       # araclar/duvar_kagidi.py üretir
GO = oku("veri", "gunluk-arayuz.json")   # Casebound'un kendi arayüz çevirileri (araclar/gunluk üretir)
SITE = V["site"].rstrip("/")
PT = V["apple_provider_token"]
BUGUN = date.today().isoformat()
from hukuk_tasarim import EK as SARTLAR, sosyal_html  # dil: (içindekiler, kullanım şartları)
ONCEKI = {}  # üretimden önceki sayfalar: adres -> (içerik, sitemap'teki tarih); değişmeyen sayfanın tarihi korunur
DILLER = list(T)  # sıralama: arayuz.json'daki sıra
e = lambda s: html.escape(s or "", quote=True)
MAGAZA = {}
for o in V["oyunlar"]:
    yol = os.path.join(KOK, "veri", "magaza", o["slug"] + ".json")
    MAGAZA[o["slug"]] = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}


_BOYUT = {}
# Yayında olmayan oyunların dil dil metni (mağaza listesi taslağından): veri/yakinda/<slug>.json
YAKINDA = {}
for o in V["oyunlar"]:
    yol = os.path.join(KOK, "veri", "yakinda", o["slug"] + ".json")
    if os.path.exists(yol):
        YAKINDA[o["slug"]] = json.load(open(yol, encoding="utf-8"))
GA = V.get("analytics")
# AEA, İngiltere ve İsviçre'de onay verilene kadar çerezsiz ölçüm; reklam çerezleri hiçbir yerde yok.
_AEA = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IS","IE","IT","LV","LI","LT","LU","MT","NL","NO","PL","PT","RO","SK","SI","ES","SE","GB","CH"]


def olcum(dil=None):
    """Google Analytics etiketi. Ziyaretçi 'Hayır' dediyse analytics_storage kapalı kalır."""
    if not GA:
        return ""
    metin = json.dumps({k: T[dil][k] for k in ("olcum", "tamam", "hayir")}, ensure_ascii=False) if dil else "null"
    return f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
var _o=null;try{{_o=localStorage.getItem("olcum")}}catch(e){{}}
var _r={{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"}};
if(_o){{_r.analytics_storage=_o==="evet"?"granted":"denied";gtag("consent","default",_r)}}
else{{gtag("consent","default",Object.assign({{analytics_storage:"denied",region:{json.dumps(_AEA)}}},_r));gtag("consent","default",Object.assign({{analytics_storage:"granted"}},_r))}}
var _d=0;try{{var _q=location.search.match(/[?&]dahili=([01])/);if(_q)localStorage.setItem("dahili",_q[1]);_d=localStorage.getItem("dahili")==="1"}}catch(e){{}}
if(/^(localhost|127\\.0\\.0\\.1)$/.test(location.hostname))_d=1;
if(_d)gtag("set",{{traffic_type:"internal"}});
gtag("js",new Date());gtag("config","{GA}",{{page_location:location.href.split("#")[0]}});window.OLCUM={metin}</script>
"""


def resim(url, alt, ek=""):
    """width/height ile <img>: sayfa yüklenirken kayma olmaz."""
    if url not in _BOYUT:
        with Image.open(os.path.join(KOK, url.lstrip("/"))) as im:
            _BOYUT[url] = im.size
    g, y = _BOYUT[url]
    return f'<img src="{url}" alt="{e(alt)}" width="{g}" height="{y}" decoding="async"{ek}>'


def yaz(yol, icerik):
    yol = os.path.join(KOK, yol)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        f.write(icerik)


def kok(dil):
    return "/" if dil == "tr" else f"/{dil}/"


def sayfa_yolu(dil, slug=None):
    return kok(dil) + (f"{slug}/" if slug else "")


def canli(o):
    return bool(o.get("appstore_id"))


def inceleme(o):
    """App Store'a gönderilmiş, henüz açılmamış oyun: "Oyunlar" bölümünde durur. Açılınca magaza_verisi.py kimliği appstore_id'ye taşır."""
    return bool(o.get("inceleme_id")) and not canli(o)


def durum_yazisi(o, dil):
    return T[dil]["canli" if canli(o) else "incelemede" if inceleme(o) else "yakinda"]


def play_url(o, kaynak):
    ref = quote(f"utm_source=brick-bloom&utm_medium=site&utm_campaign={o['slug']}-{kaynak}", safe="")
    return f"https://play.google.com/store/apps/details?id={o['play']}&referrer={ref}"


def oyun_dilleri(o):
    """Bu oyunun sayfasının üretildiği diller."""
    if canli(o):
        return [d for d in DILLER if d in MAGAZA[o["slug"]]]
    y = YAKINDA.get(o["slug"])
    return [d for d in DILLER if d in y] if y else ["tr", "en"]


def kisa_ad(ad):
    for ayrac in (":", "：", " - ", " – "):
        if ayrac in ad:
            return ad.split(ayrac)[0].strip()
    return ad


def bilgi(o, dil):
    """Oyunun o dildeki metinleri. Dil yoksa İngilizceye düşer; 'dil' alanı gerçekte kullanılanı söyler."""
    m = MAGAZA[o["slug"]]
    if canli(o):
        d = dil if dil in m else ("en" if "en" in m else next(iter(m)))
        x = m[d]
        return {"dil": d, "ad": x["ad"], "ad_kisa": kisa_ad(x["ad"]), "tur": x["tur"], "kisa": x["kisa"],
                "uzun": x["uzun"], "maddeler": x.get("maddeler", []), "puan": x["puan"], "puan_sayisi": x["puan_sayisi"],
                "ekranlar": [f"/{o['slug']}/medya/{x['ekran_dili']}/{f}" for f in x["ekranlar"]],
                **{k: x.get(k) for k in ("surum", "surum_tarihi", "surum_notu", "ucretsiz", "ios", "ipad", "boyut_mb", "yas", "dil_sayisi")},
                "yorumlar": x.get("yorumlar", [])}
    y = YAKINDA.get(o["slug"])
    if y:
        d = dil if dil in y else "en"
        x = y[d]
        m = os.path.join(KOK, o["slug"], "medya")
        alt_ = next((x_ + "/" for x_ in (d, "en") if os.path.isdir(os.path.join(m, x_))), "")
        ekran = ekran_dosyalari(os.path.join(m, alt_))
        return {"dil": d, "ad": x["ad"], "ad_kisa": kisa_ad(x["ad"]), "tur": x["tur"], "kisa": x["kisa"],
                "uzun": x["uzun"], "maddeler": x.get("maddeler", []), "puan": 0, "puan_sayisi": 0,
                "ekranlar": [f"/{o['slug']}/medya/{alt_}{f}" for f in ekran]}
    d = "tr" if dil == "tr" else "en"
    m = os.path.join(KOK, o["slug"], "medya")
    alt_ = d + "/" if os.path.isdir(os.path.join(m, d)) else ""  # dile özel ekranlar varsa onları kullan
    ekran = ekran_dosyalari(os.path.join(m, alt_))
    return {"dil": d, "ad": o["ad"] if d == "tr" else o["ad_en"], "ad_kisa": o["ad"] if d == "tr" else kisa_ad(o["ad_en"]),
            "tur": o["tur"] if d == "tr" else o["tur_en"], "kisa": o["kisa"] if d == "tr" else o["kisa_en"],
            "uzun": [o["uzun"] if d == "tr" else o["uzun_en"]], "maddeler": [], "puan": 0, "puan_sayisi": 0,
            "ekranlar": [f"/{o['slug']}/medya/{alt_}{f}" for f in ekran]}


def ekran_dosyalari(d):
    """ekran-1 … ekran-10, sayı sırasıyla."""
    return sorted((f for f in os.listdir(d) if f.startswith("ekran-")), key=lambda f: int(re.search(r"\d+", f).group()))


def video(o, dil):
    m = os.path.join(KOK, o["slug"], "medya")
    for d in (dil, "en", "tr", "hepsi"):
        if os.path.exists(os.path.join(m, f"oynanis-{d}.mp4")):
            return f"/{o['slug']}/medya/oynanis-{d}.mp4", f"/{o['slug']}/medya/oynanis-{d}.jpg"
    return None, None


def paylasim(o, dil):
    m = os.path.join(KOK, o["slug"], "medya")
    for d in (dil, "en", "tr"):
        if os.path.exists(os.path.join(m, f"paylasim-{d}.jpg")):
            return f"{SITE}/{o['slug']}/medya/paylasim-{d}.jpg"


def kaynak_kodu(temel, dil):
    return temel if dil == "tr" else f"{temel}-{dil}"


def magaza_url(o, kaynak):
    # ct = kampanya; App Store Connect > Uygulama Analizi > Edinme > Kampanyalar'da görünür.
    return f"https://apps.apple.com/app/apple-store/id{o['appstore_id']}?pt={PT}&ct={quote(o['slug'] + '-' + kaynak)}&mt=8"


def kaynaklar(o):
    k = list(V["kaynaklar"])
    for d in DILLER:  # ana sayfa kartları her dilde görünür
        if d != "tr":
            k += [f"site-{d}", f"qr-{d}"]
    return k


def puan_html(b, dil):
    if not b["puan_sayisi"]:
        return ""
    yildiz = "★" * round(b["puan"]) + "☆" * (5 - round(b["puan"]))
    return (f'<p class="puan"><span aria-hidden="true">{yildiz}</span> <strong>{b["puan"]:.1f}</strong> · '
            f'{e(T[dil].get("degerlendirme_tek" if b["puan_sayisi"] == 1 else "", T[dil]["degerlendirme"]).format(n=b["puan_sayisi"]))} · App Store</p>')


def alternatifler(diller, slug=None):
    s = "".join(f'<link rel="alternate" hreflang="{d}" href="{SITE}{sayfa_yolu(d, slug)}">\n' for d in diller)
    xd = "en" if "en" in diller else diller[0]
    return s + f'<link rel="alternate" hreflang="x-default" href="{SITE}{sayfa_yolu(xd, slug)}">\n'


def bas(dil, baslik, aciklama, yol, goruntu, diller, slug=None, ek=""):
    oneri = {d: {"url": sayfa_yolu(d, slug), "metin": T[d]["bu_dilde"]} for d in diller if d != dil}
    return f"""<!doctype html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<link rel="canonical" href="{SITE}{yol}">
{alternatifler(diller, slug)}<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(V['studyo'])}">
<meta property="og:url" content="{SITE}{yol}">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:image" content="{goruntu}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{dil}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{goruntu}">
<link rel="stylesheet" href="{surumlu('site.css')}">
<link rel="manifest" href="{kok(dil)}manifest.webmanifest">
<link rel="alternate" type="application/rss+xml" title="{e(V['studyo'])} · {e(ET[dil]['haberler'])}" href="{kok(dil)}feed.xml">
<script>document.documentElement.classList.add("js");window.DIL_ONERI={json.dumps(oneri, ensure_ascii=False)}</script>
{olcum(dil)}{ek}</head>
"""


def dil_secici(dil, diller, slug=None):
    secenek = "".join(
        f'<li><a href="{sayfa_yolu(d, slug)}" hreflang="{d}" lang="{d}"{" aria-current=page" if d == dil else ""}>{e(T[d]["dil_adi"])}</a></li>'
        for d in diller)
    return (f'<details class="dil"><summary aria-label="{e(T[dil]["dil"])}"><svg viewBox="0 0 24 24" aria-hidden="true">'
            '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
            '<path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
            f'{dil.upper()}</summary><ul>{secenek}</ul></details>')


def ust(dil, diller, slug=None):
    return f"""<header class="ust"><div class="kap">
<a class="marka" href="{kok(dil)}"><span class="logo" aria-hidden="true"></span>{e(V['studyo'])}</a>
<nav><a href="{kok(dil)}#oyunlar">{e(T[dil]['oyunlar'])}</a><a class="ust-oyna" href="{kok(dil)}play/">{e(DN[dil]['ortak']['menu'])}</a>{dil_secici(dil, diller, slug)}</nav>
</div></header>
<div class="dil-oneri" id="dil-oneri" hidden></div>
"""


def alt(dil):
    k = kok(dil)
    oyunlar = [(sayfa_yolu(hedef_dil(o, dil), o["slug"]), bilgi(o, dil)["ad_kisa"]) for o in V["oyunlar"] if canli(o) or inceleme(o)]
    sutunlar = (
        (T[dil]["oyunlar"], oyunlar),
        (DN[dil]["ortak"]["menu"], [(k + "play/", DN[dil]["ortak"]["bolum"]), (k + "weekly/", YT[dil]["w_b"]), (k + "practice/", AT[dil]["hepsi"]), (k + "jigsaw/", MT[dil]["y_b"]),
                                    (k + "memory/", MT[dil]["h_b"]), (k + "badges/", MT[dil]["r_b"]), (k + "my-page/", YT[dil]["b_b"])]),
        (T[dil]["alt_arac"], [(k + "sudoku-solver/", YT[dil]["c_b"]), (k + "nonogram-solver/", NT[dil]["s_b"]), (k + "nonogram-maker/", NT[dil]["y_b"]), (k + "print/", GT[dil]["yazdir_baslik"]),
                              (k + "teachers/", YT[dil]["o_b"]), (k + "embed/", GT[dil]["embed_baslik"])]),
        (T[dil]["alt_kesfet"], [(k + "quiz/", ET[dil]["test_baslik"]), (k + "games/", KT[dil]["k_b"]), (k + "guides/", ET[dil]["rehberler"]), (k + "videos/", KT[dil]["v_b"]),
                                (k + "wallpapers/", KT[dil]["d_b"]), (k + "cards/", MT[dil]["c_b"])]),
        (V["studyo"], [(k + "news/", ET[dil]["haberler"]), (k + "basin/", T[dil]["basin"]), (k + "legal/", hukuk_basligi(dil)), (k + "feed.xml", "RSS")]),
    )
    nav = "".join(f'<div><h2>{e(b)}</h2><ul>' + "".join(f'<li><a href="{y}"{" rel=nofollow" if y.endswith("/my-page/") else ""}>{e(ad)}</a></li>' for y, ad in x) + "</ul></div>" for b, x in sutunlar)
    return f"""<footer class="alt"><div class="kap">
<div class="alt-ust"><a class="marka" href="{k}"><span class="logo" aria-hidden="true"></span>{e(V['studyo'])}</a><p>{e(T[dil]['alt'])}</p>{sosyal_html(T[dil]['takip'])}</div>
<nav class="alt-sutun" aria-label="{e(V['studyo'])}">{nav}</nav>
<div class="alt-son"><span>© {date.today().year} {e(V['studyo'])}</span><a href="#">{e(T[dil]['yukari'])} ↑</a></div>
</div></footer>
<script src="{surumlu('site.js')}" defer data-kapat="{e(T[dil]['kapat'])}" data-nisan="{e(MT[dil]['r_yeni'])}" data-nisan-yol="{kok(dil)}badges/"></script>
"""


def hukuk_basligi(dil):
    return f"{T[dil]['destek']} · {T[dil]['gizlilik']}"


def hukuk_listesi(dil):
    """/legal/: bütün oyunların destek, gizlilik ve şartlar sayfaları."""
    satir = []
    for o in V["oyunlar"]:
        bag = "".join(f'<a href="/{o["slug"]}/{k}/#{dil}">{e(ad)}</a>' for k, ad in (("support", T[dil]["destek"]), ("privacy", T[dil]["gizlilik"]), ("terms", SARTLAR[dil][1]))
                      if os.path.exists(os.path.join(KOK, o["slug"], k, "index.html")))
        if bag:
            satir.append(f'<li><img src="/{o["slug"]}/medya/ikon.png" width="52" height="52" alt="" loading="lazy"><div><strong>{e(bilgi(o, dil)["ad_kisa"])}</strong><p>{bag}</p></div></li>')
    ek_sayfa(dil, "legal", hukuk_basligi(dil), T[dil]["hukuk_g"], f'<ul class="hukuk-liste">{"".join(satir)}</ul>')


MINI = (("jigsaw", "y_b"), ("memory", "h_b"), ("cards", "c_b"), ("badges", "r_b"))  # adres, başlık anahtarı


def rozet(o, dil):
    """Mağaza durumu: App Store ve (sayfası henüz açılmadıysa) Google Play."""
    r = f'<span class="rozet {"canli" if canli(o) else "inceleme" if inceleme(o) else "yakinda"}">{e(durum_yazisi(o, dil))}</span>'
    if o.get("play") and not o.get("play_yayinda"):
        r += f'<span class="rozet play">{e(T[dil]["play_yakinda"])}</span>'
    return f'<div class="rozetler">{r}</div>'


def indir_dugmesi(o, dil, buyuk=False):
    b = " buyuk" if buyuk else ""
    if canli(o):
        return (f'<a class="dugme{b}" href="/{o["slug"]}/i/{kaynak_kodu("site", dil)}/">'
                '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M5 21h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                f'{e(T[dil]["indir"])}</a>') + play_dugmesi(o, dil, b)
    if inceleme(o) and o["slug"] in DEMOLAR:  # mağaza açılana kadar oynanabilen şey tarayıcı denemesi
        return f'<a class="dugme{b}" href="{sayfa_yolu(dil, o["slug"] + "/demo")}">{e(DN[dil]["ortak"]["dene"])}</a>' + play_dugmesi(o, dil, b)
    pasif = "" if inceleme(o) else f'<span class="dugme pasif">{e(T[dil]["yakinda"])}</span>'  # incelemede olduğunu rozet ve not zaten söylüyor
    return pasif + play_dugmesi(o, dil, b)


def play_dugmesi(o, dil, b=""):
    if not (o.get("play") and o.get("play_yayinda")):
        return ""
    return (f'<a class="dugme ikinci{b}" href="/{o["slug"]}/i/{kaynak_kodu("play", dil)}/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5v17l14-8.5z" fill="currentColor"/></svg>'
            f'{e(T[dil]["play_indir"])}</a>')


def dene_baglantisi(o, dil):
    """İkincil "Tarayıcıda dene"; oyun incelemedeyken ana düğme zaten budur."""
    if o["slug"] not in DEMOLAR or inceleme(o):
        return ""
    return f'<a class="ikincil dene" href="{sayfa_yolu(dil, o["slug"] + "/demo")}">{e(DN[dil]["ortak"]["dene"])}</a>'


def qr_kutu(o, dil):
    if not canli(o):
        return ""
    return (f'<figure class="qr"><img src="/{o["slug"]}/medya/qr/{kaynak_kodu("qr", dil)}.svg" width="112" height="112" alt="QR">'
            f'<figcaption>{e(T[dil]["tara"])}</figcaption></figure>')


def hedef_dil(o, dil):
    """Bu dilde sayfası yoksa kart nereye gitsin."""
    ds = oyun_dilleri(o)
    return dil if dil in ds else ("en" if "en" in ds else ds[0])


def kart(o, dil):
    b = bilgi(o, dil)
    s = o["slug"]
    hd = hedef_dil(o, dil)
    resimler = "".join(resim(u, f'{b["ad_kisa"]} – {T[dil]["ekranlar"]} {i}', ' loading="lazy"') for i, u in enumerate(b["ekranlar"][:4], 1))
    yatay = " yatay" if o.get("ekran_yatay") else ""
    v, _ = video(o, dil)
    oyn = f'<a class="ikincil" href="{sayfa_yolu(hd, s)}#oynanis">▶ {e(T[dil]["izle"])}</a>' if v else ""
    if v:
        _, poster = video(o, dil)
        resimler = (f'<div class="onizleme{" yatay" if o.get("video_yatay") else ""}"><video muted loop playsinline preload="none" poster="{poster}" data-src="{v}" aria-label="{e(T[dil]["izle"])}"></video>'
                    f'<span class="oynat" aria-hidden="true">▶</span></div>') + resimler
    oyn = dene_baglantisi(o, dil) + oyn
    md = f' lang="{b["dil"]}"' if b["dil"] != dil else ""
    return f"""<article class="kart belir{'' if canli(o) or inceleme(o) else ' sonuk'}" style="--vurgu:{o['renk']}" id="{s}">
<div class="kart-bas">
<img class="ikon" src="/{s}/medya/ikon.png" width="72" height="72" alt="">
<div><h3{md}><a href="{sayfa_yolu(hd, s)}">{e(b['ad_kisa'])}</a></h3><p class="tur"{md}>{e(b['tur'])}</p>{rozet(o, dil)}</div>
</div>
<p{md}>{e(b['kisa'])}</p>
{puan_html(b, dil)}
<div class="serit{yatay}">{resimler}</div>
<div class="kart-alt">
<div class="eylem">{indir_dugmesi(o, dil)}{oyn}<a class="ikincil" href="{sayfa_yolu(hd, s)}">{e(T[dil]['ayrinti'])} →</a></div>
{qr_kutu(o, dil)}
</div>
</article>
"""


VITRIN = ["casebound", "kacakaslan", "brickwright"]


def vitrin(dil):
    telefonlar = []
    for i, slug in enumerate(VITRIN):
        o = next(x for x in V["oyunlar"] if x["slug"] == slug)
        b = bilgi(o, dil)
        telefonlar.append(f'<a class="telefon t{i}" href="{sayfa_yolu(hedef_dil(o, dil), slug)}" style="--vurgu:{o["renk"]}" aria-label="{e(b["ad_kisa"])}">'
                          f'{resim(b["ekranlar"][0], b["ad_kisa"])}</a>')
    return f'<div class="vitrin" aria-label="{e(T[dil]["vitrin"])}">{"".join(telefonlar)}</div>'


def ana_sayfa(dil):
    t = T[dil]
    oynanir = [o for o in V["oyunlar"] if canli(o) or inceleme(o)]
    oynanir.sort(key=lambda o: (not canli(o), dil not in oyun_dilleri(o)))  # yayındakiler, içlerinde bu dilde olanlar önce
    yakinda = [o for o in V["oyunlar"] if o not in oynanir]
    ikonlar = "".join(f'<a href="#{o["slug"]}"><img src="/{o["slug"]}/medya/ikon.png" alt="{e(bilgi(o, dil)["ad_kisa"])}" width="64" height="64"></a>' for o in V["oyunlar"])
    gd = dil if os.path.exists(os.path.join(KOK, "medya", f"paylasim-{dil}.jpg")) else "en"
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": V["studyo"], "url": SITE + "/",
           "logo": f"{SITE}/medya/logo.png", "sameAs": list(V["sosyal"].values())},
          {"@context": "https://schema.org", "@type": "WebSite", "name": V["studyo"], "url": SITE + kok(dil), "inLanguage": dil}]
    ek = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    sayfa = bas(dil, f"{V['studyo']} | {t['ust_yazi']}", t["giris"], kok(dil), f"{SITE}/medya/paylasim-{gd}.jpg", DILLER, None, ek)
    sayfa += f"""<body>
{ust(dil, DILLER)}
<main>
<section class="kahraman"><div class="kap kahraman-izgara">
<div>
<p class="ust-yazi">{e(t['ust_yazi'])}</p>
<h1>{e(t['baslik'][0])}<br>{e(t['baslik'][1])}</h1>
<p class="giris">{e(t['giris'])}</p>
<div class="ikon-dizi">{ikonlar}</div>
</div>
{vitrin(dil)}
</div></section>
<section id="dene" class="kap"><h2>{e(DN[dil]['ortak']['bolum'])}</h2><p class="bolum-alt">{e(DN[dil]['ortak']['bolum_alt'])}</p><div class="gunluk-izgara">{"".join(demo_karti(dil, s) for s in DEMOLAR)}</div></section>
<section id="bugun" class="kap">{gunluk_bolumu(dil)}</section>
<section id="oyunlar" class="kap">
<h2 class="belir">{e(t['oyunlar'])}</h2>
{konu_cipleri(dil)}
<div class="izgara">
{''.join(kart(o, dil) for o in oynanir)}
</div>
</section>
<section class="kap belir">{test_seridi(dil)}</section>
<section id="yakinda" class="kap">
<h2 class="belir">{e(t['yakinda'])}</h2>
<div class="izgara">
{''.join(kart(o, dil) for o in yakinda)}
</div>
</section>
<section id="mini" class="kap belir">{mini_bolumu(dil)}</section>
<section id="kesfet" class="kap belir"><div class="gunluk-izgara">{kesfet_kartlari(dil)}</div></section>
<section id="rehberler" class="kap belir"><h2>{e(ET[dil]['rehberler'])}</h2><p class="bolum-alt">{e(ET[dil]['rehberler_alt'])}</p>{rehber_kartlari(dil)}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(sayfa_yolu(dil).lstrip("/") + "index.html", sayfa)


# Tarayıcıda oynanan günlük bulmacalar: oyun -> (tür, başlık anahtarı, giriş anahtarı, devam anahtarı)
# Çerçeve içinde çalışan denemeler: oyun -> (sahne biçimi, zemin rengi). Metinler veri/deneme.json, derleme <oyun>/demo/oyun/.
CERCEVELI = {"thunder-rods": ("dikey", "#0b1020"), "casebound": ("dikey", "#17120f"), "dugum": ("dikey", "#1d1a3a"), "magnethaul": ("dikey", "#070b1a"),
             "griddleroad": ("dikey", "#1f6f6b"), "kibbleranch": ("dikey", "#6f9a4a"), "kokofactory": ("yatay", "#4a2414")}
# Denemenin yazısı eksiksiz görünen diller; ötekilerde deneme İngilizce açılır ve sayfa bunu söyler.
DENEME_DIL = {"casebound": "tr en de fr es it pt ru zh pl nl id vi", "dugum": "tr en de fr es it pt", "magnethaul": "tr en de fr es it pt ru ja ko zh", "kokofactory": "tr en de fr es it pt ja ko zh id"}
CERCEVELI = {s: x for s, x in CERCEVELI.items() if os.path.exists(os.path.join(KOK, s, "demo", "oyun", "index.html"))}
DEMOLAR = ("kacakaslan", *CERCEVELI)
DN = json.load(open(os.path.join(KOK, "veri", "deneme.json"), encoding="utf-8"))


def deneme_metni(dil, slug):
    """Oyunun deneme metinleri: ortak kalıplar + oyuna özel giriş, nasıl oynanır ve tam oyun cümlesi."""
    ad = bilgi(next(o for o in V["oyunlar"] if o["slug"] == slug), dil)["ad_kisa"]
    t = {k: x.replace("{ad}", ad) for k, x in DN[dil]["ortak"].items()}
    return {**t, **DN[dil][slug]}
# tür: (oyun, sayfa, başlık, giriş, sayfa sonundaki çağrı, yazdırılabilir paket)
GUNLUK = {"vaka": ("casebound", "casebound/daily", "vaka_baslik", "vaka_giris", "devam_vaka", "print/murder-mystery"),
          "tac": ("dugum", "dugum/daily", "tac_baslik", "tac_giris", "devam_tac", "print/crown"),
          "nono": ("dugum", "dugum/nonogram", "nono_baslik", "nono_giris", "devam_tac", "print/nonogram"),
          "sudoku": ("dugum", "dugum/sudoku", "sudoku_baslik", "sudoku_giris", "devam_tac", "print/sudoku"),
          "ikili": ("dugum", "dugum/binairo", "ikili_baslik", "ikili_giris", "devam_tac", "print/binairo"),
          "kopru": ("dugum", "dugum/bridges", "kopru_baslik", "kopru_giris", "devam_tac", "print/bridges")}
# Alıştırma sayfaları: tür -> (adres, seviyelerin tahta boyu). Veri dugum/practice/veri/<tür>.json, üç seviye × 60 bulmaca.
ALISTIRMA = {"sudoku": ("practice/sudoku", ("9×9",) * 3), "nono": ("practice/nonogram", ("5×5", "8×8", "10×10")), "tac": ("practice/crown", ("6×6", "7×7", "8×8")),
             "ikili": ("practice/binairo", ("6×6", "8×8", "10×10")), "kopru": ("practice/bridges", ("7×7", "8×8", "10×10")),
             "vaka": ("practice/murder-mystery", ("5×5", "6×6", "6×6"))}  # vaka verisi casebound/practice/veri/<seviye>.json
ALISTIRMA_ADET = 60
AT = oku("veri", "alistirma.json")
NT = oku("veri", "nonogram.json")  # nonogram yapıcı ve çözücü
YT = oku("veri", "bolumler.json")  # haftalık bulmaca, Benim sayfam, Sudoku çözücü, öğretmen paketi, takvim
SINIF = oku("veri", "sinif.json")
HAFTA_SIRA = ["nono", "vaka", "sudoku", "tac", "ikili", "kopru"]  # Program.cs haftalik ile aynı; yayınlanan sıra değişmez
SIMGE = {"vaka": "🔍", "tac": "👑", "nono": "🔲", "sudoku": "🔢", "ikili": "⚖️", "kopru": "🌉"}
BASILI = [x for x in GUNLUK if GUNLUK[x][5]]  # yazdırılabilir paketi olanlar (yeni türde yol None bırakılabilir)
GUNLUK_ILK = {"casebound": "vaka", "dugum": "tac"}  # oyunun ana günlük bulmacası
for _d in DILLER:
    GT[_d].update(ET[_d]["yeni"])
    GT[_d].update(BT[_d])
_TAC = '<svg viewBox="0 0 28 24" aria-hidden="true"><path d="M3 20h22l2-14-7 5-6-9-6 9-7-5z" fill="currentColor"/></svg>'


def gunluk_karti(tur, dil):
    _, yol, bas_, giris, *_ = GUNLUK[tur]
    if tur == "vaka":
        zemin = ["hall"] * 3 + ["library", "library", "bedroom"] + ["library", "bedroom", "bedroom"]
        kisi = {1: "f_14", 3: "m_04", 8: "f_08"}
        renk = {"hall": "#8c6a44", "library": "#665030", "bedroom": "#57242a"}
        resim_ = "".join(f'<span style="background:url(/casebound/medya/vaka/mansion/floor_{z}.webp) center/cover {renk[z]};background-blend-mode:multiply">'
                         + (f'<img src="/casebound/medya/vaka/portre/{kisi[i]}.webp" width="30" height="30" alt="" loading="lazy">' if i in kisi else "") + "</span>" for i, z in enumerate(zemin))
    elif tur == "nono":
        resim_ = "".join(f'<span style="background:{"#3f7fd1" if x == "1" else "#fffdf8"}"></span>' for x in "101111010")
    elif tur in ("sudoku", "ikili"):
        resim_ = "".join(f'<span style="background:#fffdf8;color:{"#b5472b" if x in "571" else "#241f1b"};font-weight:800;font-size:20px">{x.strip()}</span>' for x in ("5 38 1 72" if tur == "sudoku" else "01 10 0 1"))
    elif tur == "kopru":
        resim_ = ('<svg viewBox="0 0 90 90" style="width:100%;grid-column:1/-1;grid-row:1/-1;background:#fffdf8"><path d="M20 16.5h50M20 23.5h50M70 20v50M20 20v50" stroke="#3f7fd1" stroke-width="3.5"/>'
                  + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#fffdf8" stroke="#241f1b" stroke-width="2.5"/><text x="{x}" y="{y + 5.5}" font-size="16" font-weight="800" text-anchor="middle" fill="#241f1b">{v}</text>' for x, y, v in ((20, 20, 3), (70, 20, 3), (70, 70, 1), (20, 70, 1))) + "</svg>")
    else:
        resim_ = "".join(f'<span style="background:{r}">{_TAC if i in (1, 5, 6) else ""}</span>'
                         for i, r in enumerate(["#e2d878", "#e2d878", "#accdcd", "#e892ab", "#e2d878", "#accdcd", "#e892ab", "#e892ab", "#accdcd"]))
    g = GT[dil]
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, yol)}"><span class="g-resim" aria-hidden="true">{resim_}</span>'
            f'<span><strong>{e(g[bas_])}</strong><small>{e(g[giris])}</small>'
            f'<span class="g-seri" data-tur="{tur}" data-gun="{e(ET[dil]["seri_gun"])}" data-tamam="{e(ET[dil]["bugun_tamam"])}" data-bekliyor="{e(ET[dil]["seri_bekliyor"])}" hidden></span>'
            f'<em>{e(g["oyna"])} →</em></span></a>')


def demo_karti(dil, slug="kacakaslan"):
    t = DT[dil] if slug == "kacakaslan" else dict(deneme_metni(dil, slug), oyna=DT[dil]["oyna"])
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, slug + "/demo")}"><span class="g-resim tek" aria-hidden="true"><img src="/{slug}/medya/demo-kare.webp" width="104" height="104" alt="" loading="lazy"></span>'
            f'<span><strong>{e(t["kart"])}</strong><small>{e(t["giris"])}</small><em>{e(t["oyna"])} →</em></span></a>')


def demo_sayfasi(dil):
    slug, alt_slug = "kacakaslan", "kacakaslan/demo"
    o = next(x for x in V["oyunlar"] if x["slug"] == slug)
    b, m, t = bilgi(o, dil), DT[dil], T[dil]
    yol = sayfa_yolu(dil, alt_slug)
    dosyalar = [os.path.join(KOK, slug, "demo", "oyun", x) for x in os.listdir(os.path.join(KOK, slug, "demo", "oyun"))]
    mb = round(sum(os.path.getsize(x) for x in dosyalar) / 1e6)
    surum = hashlib.sha256(b"".join(open(x, "rb").read() for x in sorted(dosyalar))).hexdigest()[:8]
    ayar = {"oyun": slug, "dil": dil, "yol": f"/{slug}/demo/oyun/", "surum": surum,
            "m": {k: m[k] for k in ("yukleniyor", "yakalandi", "carpti", "tamam", "hud") if k in m}}
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["oyunlar"], "item": SITE + kok(dil)},
              {"@type": "ListItem", "position": 2, "name": b["ad_kisa"], "item": SITE + sayfa_yolu(hedef_dil(o, dil), slug)},
              {"@type": "ListItem", "position": 3, "name": m["oyna"], "item": SITE + yol}]},
          {"@context": "https://schema.org", "@type": ["WebApplication", "VideoGame"], "name": m["baslik"], "description": m["giris"], "url": SITE + yol,
           "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": dil, "isAccessibleForFree": True, "image": paylasim(o, dil),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}]
    ek = (f'<meta name="theme-color" content="#1d1712">\n<link rel="icon" href="/{slug}/medya/ikon.png">\n<link rel="apple-touch-icon" href="/{slug}/medya/ikon.png">\n'
          f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n<link rel="stylesheet" href="{surumlu("demo.css")}">\n'
          f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<script>window.DEMO={json.dumps(ayar, ensure_ascii=False)}</script>\n')
    indir = indir_dugmesi(o, dil).replace("/" + kaynak_kodu("site", dil) + "/", "/demo/")
    sayfa = bas(dil, m["baslik"], m["giris"], yol, paylasim(o, dil), DILLER, alt_slug, ek)
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, DILLER, alt_slug)}
<main class="kap gunluk-sayfa">
<nav class="iz"><a href="{kok(dil)}">{e(t['oyunlar'])}</a> / <a href="{sayfa_yolu(hedef_dil(o, dil), slug)}">{e(b['ad_kisa'])}</a></nav>
<div class="g-bas"><img class="ikon" src="/{slug}/medya/ikon.png" width="60" height="60" alt=""><h1>{e(m['baslik'])}</h1></div>
<p class="g-giris">{e(m['giris'])}</p>
<div id="demo" style="--afis:url(/{slug}/medya/demo-afis.webp)">
<canvas id="d-tuval" tabindex="0" aria-label="{e(b['ad_kisa'])}"></canvas>
<div id="d-perde">
<div id="d-giris"><button type="button" class="d-dugme" id="d-oyna">{e(m['oyna'])}</button><small>{e(m['boyut'].replace('{mb}', str(mb)))}</small><p id="d-hata" role="alert" hidden>{e(m['hata'])}</p></div>
<div id="d-yukle" hidden><p id="d-yuzde" role="status"></p><div class="d-serit"><div id="d-cubuk"></div></div></div>
<div id="d-durdu" hidden><h2>{e(m['durdu'])}</h2><button type="button" class="d-dugme" id="d-devam">{e(m['devam'])}</button></div>
<div id="d-sonuc" hidden><h2 id="d-bas"></h2><span id="d-rekor">{e(m['rekor'])}</span><dl class="d-olcu"><div><dt>{e(m['mesafe'])}</dt><dd id="d-mesafe"></dd></div><div><dt>{e(m['coin'])}</dt><dd id="d-coin"></dd></div></dl>
<button type="button" class="d-dugme" id="d-tekrar">{e(m['tekrar'])}</button><p>{e(m['tam_oyun'])}</p>{indir}</div>
</div>
<button type="button" id="d-kapat" aria-label="×" hidden>×</button>
</div>
<p class="demo-tuslar"><span class="fare">{e(m['tuslar'])}</span><span class="dokun">{e(m['kaydir'])}</span></p>
<div class="g-devam"><strong>{e(m['tam_oyun'])}</strong>{indir}</div>
<section>{gunluk_bolumu(dil, list(GUNLUK))}</section>
</main>
{alt(dil)}
<script src="{surumlu('demo.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def gunluk_bolumu(dil, sluglar=None):
    g = GT[dil]
    return (f'<h2>{e(g["bolum"])}</h2><p class="bolum-alt">{e(g["bolum_alt"])}</p>'
            f'<div class="gunluk-izgara">{"".join(gunluk_karti(s, dil) for s in sluglar or GUNLUK)}{haftalik_karti(dil) + yapici_karti(dil) + yazdir_karti(dil) if not sluglar else ""}</div>')


def surumlu(ad):
    """Dosya değişince adres de değişsin: betik ve stil önbellekte eski kalmaz."""
    return f"/{ad}?v=" + hashlib.sha256(open(os.path.join(KOK, ad), "rb").read()).hexdigest()[:8]


def gunluk_ayari(tur, dil):
    """gunluk.js ayarları; günlük sayfa ve gömülebilir sürüm ortak kullanır."""
    slug, alt_slug = GUNLUK[tur][:2]
    b, g, u = bilgi(next(x for x in V["oyunlar"] if x["slug"] == slug), dil), GT[dil], GO[dil]
    yol = sayfa_yolu(dil, alt_slug)
    gunluk_ad = u["ui.daily"] if tur == "vaka" else g[tur + "_ad"]
    ayar = {"tur": tur, "oyun": slug, "dil": dil, "ad": b["ad_kisa"], "tacAd": g["tac_ad"], "veri": f"/{slug}/daily/veri/", "sayfa": SITE + yol,
            "paylas": f"{SITE}{yol}?utm_source=paylas&utm_medium=gunluk",
            "m": {**{k: g[k] for k in ("yeni", "yanlis", "siradaki", "kopya", "bastan", "hata")}, **{k: v for k, v in g.items() if k.startswith("meydan") or k in ("sen", "arkadas", "boya", "bos", "not", "sil", "kare_sec", "kesisir", "tek_ag")}, **{k: ET[dil][k] for k in ("seri_gun", "seri_bekliyor", "bugune_don")}, "al_sonraki": AT[dil]["sonraki"], "al_daha": AT[dil]["daha"], "gunluk": gunluk_ad,
                  "cozuldu": u["ui.solved"] if tur == "vaka" else g["cozuldu"], "ipucu": u["ui.hint"], "ipuclari": u["ui.clues"], "ele": u["ui.mark"],
                  "kurban": u["ui.victim"], "paylas": u["ui.share"], "ipucu_sayisi": u["ui.hints_used"], "seri": u["ui.streak"], "sure": u["ui.time"]}}
    return ayar, gunluk_ad


def tur_adi(tur, dil):
    return AT[dil]["vaka_ad"] if tur == "vaka" else GT[dil][tur + "_ad"]


def oyun_kurallari(tur, dil):
    return [GO[dil][k] for k in ("tut.1", "tut.7", "tut.2", "tut.3", "tut.4", "tut.5", "tut.6")] if tur == "vaka" else gunluk_kurallari(tur, GT[dil])


def gunluk_kurallari(tur, g, tip="k"):
    return [g[f"{tur}_{tip}{i}"] for i in range(1, 6) if f"{tur}_{tip}{i}" in g]


def gunluk_sayfasi(tur, dil):
    slug, alt_slug, bas_, giris, devam, yazdir_slug = GUNLUK[tur]
    o = next(x for x in V["oyunlar"] if x["slug"] == slug)
    b, g, u, t = bilgi(o, dil), GT[dil], GO[dil], T[dil]
    yol = sayfa_yolu(dil, alt_slug)
    kurallar = [u[k] for k in ("tut.1", "tut.7", "tut.2", "tut.3", "tut.4", "tut.5", "tut.6")] if tur == "vaka" else gunluk_kurallari(tur, g)
    ayar, gunluk_ad = gunluk_ayari(tur, dil)
    if tur in ALISTIRMA:
        ayar["alistir"] = sayfa_yolu(dil, ALISTIRMA[tur][0])
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["oyunlar"], "item": SITE + kok(dil)},
              {"@type": "ListItem", "position": 2, "name": b["ad_kisa"], "item": SITE + sayfa_yolu(hedef_dil(o, dil), slug)},
              {"@type": "ListItem", "position": 3, "name": g[bas_], "item": SITE + yol}]},
          {"@context": "https://schema.org", "@type": ["WebApplication", "Game"], "name": g[bas_], "description": g[giris], "url": SITE + yol,
           "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": dil, "isAccessibleForFree": True, "image": paylasim(o, dil),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}]
    ek = (f'<meta name="theme-color" content="#10141f">\n<link rel="icon" href="/{slug}/medya/ikon.png">\n<link rel="apple-touch-icon" href="/{slug}/medya/ikon.png">\n'
          f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n'
          f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<script>window.GUNLUK={json.dumps(ayar, ensure_ascii=False)}</script>\n')
    diger = [x for x in GUNLUK if x != tur]
    tk = gunluk_kurallari(tur, g, "t")
    taktik = f'\n<section class="g-kural"><h2>{e(g["taktik"])}</h2><ol>{"".join(f"<li>{e(k)}</li>" for k in tk)}</ol></section>' if tk else ""
    sayfa = bas(dil, f"{g[bas_]} | {b['ad_kisa']}", f"{g[giris]} {g['bolum_alt']}", yol, paylasim(o, dil), DILLER, alt_slug, ek)
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, DILLER, alt_slug)}
<main class="kap gunluk-sayfa">
<nav class="iz"><a href="{kok(dil)}">{e(t['oyunlar'])}</a> / <a href="{sayfa_yolu(hedef_dil(o, dil), slug)}">{e(b['ad_kisa'])}</a></nav>
<div class="g-bas"><img class="ikon" src="/{slug}/medya/ikon.png" width="60" height="60" alt=""><h1>{e(g[bas_])}</h1></div>
<p class="g-giris">{e(g[giris])}</p>
<a class="b-don" id="b-don" href="{yol}" hidden>← {e(ET[dil]['bugune_don'])}</a>
<div class="g-kutu">
<div class="g-durum"><span id="b-ad">{e(gunluk_ad)}</span><span id="b-no"></span><span id="b-seri" hidden></span><span id="b-sure">0:00</span></div>
<div id="bulmaca"><noscript>JavaScript</noscript></div>
<div class="b-sonuc" id="b-sonuc" tabindex="-1" hidden></div>
</div>
<div class="b-bildirim" id="b-bildirim" role="status" aria-live="polite"></div>
<div class="g-devam"><strong>{e(g[devam])}</strong>{indir_dugmesi(o, dil).replace("/" + kaynak_kodu("site", dil) + "/", "/gunluk/")}</div>
<section class="g-arsiv"><h2>{e(ET[dil]['arsiv'])}</h2><p class="bolum-alt">{e(ET[dil]['arsiv_alt'])}</p><div id="b-arsiv"></div></section>
<section class="g-kural"><h2>{e(u['ui.tutorial'])}</h2><ul>{"".join(f"<li>{e(k)}</li>" for k in kurallar)}</ul></section>{taktik}
<section><h2>{e(ET[dil]['rehberler'])}</h2>{rehber_kartlari(dil, [r for r in REHBER if REHBER[r][1] == tur])}<p class="g-ekler">{f'<a href="{sayfa_yolu(dil, yazdir_slug)}">🖨 {e(g["yz_" + tur])}</a>' if yazdir_slug else ""}{f'<a href="{sayfa_yolu(dil, ALISTIRMA[tur][0])}">♾ {e(AT[dil]["daha"])}</a>' if tur in ALISTIRMA else ""}{arac_baglantilari(tur, dil)}<a href="{sayfa_yolu(dil, 'embed')}">&lt;/&gt; {e(g['embed_baslik'])}</a></p></section>
<section>{gunluk_bolumu(dil, diger)}</section>
</main>
{alt(dil)}
<script src="{surumlu('gunluk.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def alistirma_adi(tur, dil):
    return AT[dil]["baslik"].replace("{ad}", tur_adi(tur, dil))


def alistirma_alt(tur, dil):
    return AT[dil]["giris"].replace("{ad}", tur_adi(tur, dil)).replace("{n}", str(3 * ALISTIRMA_ADET))


def alistirma_kartlari(dil, turler=ALISTIRMA):
    return '<div class="rehber-izgara">' + "".join(
        f'<a class="rehber-kart" href="{sayfa_yolu(dil, ALISTIRMA[x][0])}"><strong>{e(alistirma_adi(x, dil))}</strong><small>{e(alistirma_alt(x, dil))}</small><em>{e(GT[dil]["oyna"])} →</em></a>' for x in turler) + "</div>"


def alistirma_listesi(dil):
    a, yol = AT[dil], sayfa_yolu(dil, "practice")
    sayfa = bas(dil, f"{a['hepsi']} | {V['studyo']}", a["hepsi_giris"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "practice", ek_basi() + f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n')
    sayfa += f"""<body>
{ust(dil, DILLER, "practice")}
<main class="kap oyun">
<nav class="iz"><a href="{sayfa_yolu(dil, 'play')}">{e(DN[dil]['ortak']['bolum'])}</a> / {e(a['hepsi'])}</nav>
<div class="ek-bas"><h1>{e(a['hepsi'])}</h1><p class="giris">{e(a['hepsi_giris'])}</p></div>
<section>{alistirma_kartlari(dil)}</section>
<section>{gunluk_bolumu(dil)}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def alistirma_sayfasi(tur, dil):
    slug = GUNLUK[tur][0]
    alt_slug, boylar = ALISTIRMA[tur]
    o = next(x for x in V["oyunlar"] if x["slug"] == slug)
    b, g, a = bilgi(o, dil), GT[dil], AT[dil]
    yol, baslik, giris = sayfa_yolu(dil, alt_slug), alistirma_adi(tur, dil), alistirma_alt(tur, dil)
    ayar, ad = gunluk_ayari(tur, dil)
    adlar = [a["kolay"], a["orta"], a["zor"]]
    ayar.update(veri=f"/{slug}/practice/veri/", sayfa=SITE + yol, paylas=f"{SITE}{yol}?utm_source=paylas&utm_medium=alistirma", alistirma={"adet": ALISTIRMA_ADET, "adlar": adlar})
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": a["hepsi"], "item": SITE + sayfa_yolu(dil, "practice")},
              {"@type": "ListItem", "position": 2, "name": baslik, "item": SITE + yol}]},
          {"@context": "https://schema.org", "@type": ["WebApplication", "Game"], "name": baslik, "description": giris, "url": SITE + yol,
           "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": dil, "isAccessibleForFree": True, "image": paylasim(o, dil),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}]
    ek = (f'<meta name="theme-color" content="#10141f">\n' + ek_basi() + f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n'
          f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<script>window.GUNLUK={json.dumps(ayar, ensure_ascii=False)}</script>\n')
    seviye = "".join(f'<a href="{yol}?seviye={i}" rel="nofollow">{e(x)}<small>{boylar[i - 1]}</small></a>' for i, x in enumerate(adlar, 1))
    kural = "".join(f"<li>{e(k)}</li>" for k in oyun_kurallari(tur, dil))
    ad = tur_adi(tur, dil)
    sayfa = bas(dil, f"{baslik} | {b['ad_kisa']}", giris, yol, paylasim(o, dil), DILLER, alt_slug, ek)
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, DILLER, alt_slug)}
<main class="kap gunluk-sayfa">
<nav class="iz"><a href="{sayfa_yolu(dil, 'practice')}">{e(a['hepsi'])}</a> / {e(ad)}</nav>
<div class="g-bas"><img class="ikon" src="/{slug}/medya/ikon.png" width="60" height="60" alt=""><h1>{e(baslik)}</h1></div>
<p class="g-giris">{e(giris)}</p>
<nav class="al-seviye" id="b-seviye" aria-label="{e(a['seviye'])}">{seviye}</nav>
<div class="g-kutu">
<div class="g-durum"><span id="b-ad">{e(ad)}</span><span id="b-no"></span><span id="b-seri" hidden></span><span id="b-sure">0:00</span></div>
<div id="bulmaca"><noscript>JavaScript</noscript></div>
<div class="b-sonuc" id="b-sonuc" tabindex="-1" hidden></div>
</div>
<div class="b-bildirim" id="b-bildirim" role="status" aria-live="polite"></div>
<section class="g-arsiv"><h2>{e(a['liste'])}</h2><p class="bolum-alt">{e(a['liste_alt'])}</p><div id="b-arsiv"></div></section>
<div class="g-devam"><strong>{e(g[GUNLUK[tur][4]])}</strong>{kaynakli_indir(o, dil, "alistirma")}</div>
<section class="g-kural"><h2>{e(GO[dil]['ui.tutorial'])}</h2><ul>{kural}</ul></section>
<section><h2>{e(ET[dil]['rehberler'])}</h2>{rehber_kartlari(dil, [r for r in REHBER if REHBER[r][1] == tur])}{f'<p class="g-ekler">{arac_baglantilari(tur, dil)}</p>' if arac_baglantilari(tur, dil) else ""}</section>
<section><div class="gunluk-izgara">{gunluk_karti(tur, dil)}{haftalik_karti(dil)}</div></section>
<section><h2>{e(a['hepsi'])}</h2>{alistirma_kartlari(dil, [x for x in ALISTIRMA if x != tur])}</section>
</main>
{alt(dil)}
<script src="{surumlu('gunluk.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def arac_baglantilari(tur, dil):
    """Sudoku ve nonogram sayfalarında ilgili araçlar."""
    l = {"sudoku": [("sudoku-solver", "🧮", YT[dil]["c_b"])], "nono": [("nonogram-maker", "🎨", NT[dil]["y_b"]), ("nonogram-solver", "🧮", NT[dil]["s_b"])]}.get(tur, [])
    return "".join(f'<a href="{sayfa_yolu(dil, y)}">{s} {e(a)}</a>' for y, s, a in l)


def haftalik_karti(dil):
    renk = ["#d2a689", "#e2d878", "#cfd9bf", "#c4f3e5", "#accdcd", "#b1abed", "#cba5d4", "#f3c4f3", "#e892ab"]
    simge = list(SIMGE.values())
    resim_ = "".join(f'<span style="background:{r};font-size:17px">{simge[i // 3 * 2 + i % 3 // 2] if i % 3 != 1 else ""}</span>' for i, r in enumerate(renk))
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, "weekly")}"><span class="g-resim" aria-hidden="true">{resim_}</span>'
            f'<span><strong>{e(YT[dil]["w_b"])}</strong><small>{e(YT[dil]["w_g"])}</small><em>{e(GT[dil]["oyna"])} →</em></span></a>')


def web_oyunu_ld(ad, aciklama, yol, dil, tur=("WebApplication", "Game"), kategori="GameApplication"):
    return {"@context": "https://schema.org", "@type": list(tur), "name": ad, "description": aciklama, "url": SITE + yol, "applicationCategory": kategori, "operatingSystem": "Web",
            "inLanguage": dil, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}


def haftalik_sayfasi(dil):
    """/weekly/: her pazar yeni büyük bulmaca; türler sırayla. Türe özel parçalar data-tur ile işaretli, gunluk.js o haftanınkini bırakır."""
    w, yol = YT[dil], sayfa_yolu(dil, "weekly")
    turler, ortak = {}, None
    for tur in HAFTA_SIRA:
        a, _ = gunluk_ayari(tur, dil)
        a["m"].update(gunluk=w["w_b"], bugune_don=w["w_don"], kart=w["kart"])
        ortak = ortak or a["m"]
        turler[tur] = {"oyun": a["oyun"], "ad": a["ad"], "turAd": tur_adi(tur, dil), "m": {k: v for k, v in a["m"].items() if ortak.get(k) != v}}
    ayar = {"dil": dil, "tacAd": GT[dil]["tac_ad"], "veri": "/dugum/weekly/veri/", "sayfa": SITE + yol, "paylas": f"{SITE}{yol}?utm_source=paylas&utm_medium=haftalik",
            "m": ortak, "haftalik": {"sira": HAFTA_SIRA, "turler": turler}}
    ek = (f'<meta name="theme-color" content="#10141f">\n' + ek_basi() + f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n'
          f'<script type="application/ld+json">{json.dumps(web_oyunu_ld(w["w_b"], w["w_g"], yol, dil), ensure_ascii=False)}</script>\n<script>window.GUNLUK={json.dumps(ayar, ensure_ascii=False)}</script>\n')
    parca = ""
    for tur in HAFTA_SIRA:
        o = OYUN[GUNLUK[tur][0]]
        parca += (f'<div data-tur="{tur}"><div class="g-devam"><strong>{e(GT[dil][GUNLUK[tur][4]])}</strong>{kaynakli_indir(o, dil, "haftalik")}</div>'
                  f'<section class="g-kural"><h2>{e(tur_adi(tur, dil))}: {e(GO[dil]["ui.tutorial"])}</h2><ul>{"".join(f"<li>{e(k)}</li>" for k in oyun_kurallari(tur, dil))}</ul></section></div>')
    sayfa = bas(dil, f"{w['w_b']} | {V['studyo']}", w["w_g"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "weekly", ek)
    sayfa += f"""<body>
{ust(dil, DILLER, "weekly")}
<main class="kap gunluk-sayfa haftalik">
<nav class="iz"><a href="{sayfa_yolu(dil, 'play')}">{e(DN[dil]['ortak']['bolum'])}</a> / {e(w['w_b'])}</nav>
<div class="g-bas"><h1>{e(w['w_b'])}</h1></div>
<p class="g-giris">{e(w['w_g'])}</p>
<a class="b-don" id="b-don" href="{yol}" hidden>← {e(w['w_don'])}</a>
<div class="g-kutu">
<div class="g-durum"><span id="b-ad"></span><span id="b-no"></span><span id="b-seri" hidden></span><span id="b-sure">0:00</span></div>
<div id="bulmaca"><noscript>JavaScript</noscript></div>
<div class="b-sonuc" id="b-sonuc" tabindex="-1" hidden></div>
</div>
<div class="b-bildirim" id="b-bildirim" role="status" aria-live="polite"></div>
<section class="g-arsiv"><h2>{e(w['w_arsiv'])}</h2><p class="bolum-alt">{e(w['w_arsiv_alt'])}</p><div id="b-arsiv"></div></section>
{parca}
<section>{gunluk_bolumu(dil, list(GUNLUK))}</section>
</main>
{alt(dil)}
<script src="{surumlu('gunluk.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def benim_sayfam(dil):
    b, g, a = YT[dil], GT[dil], AT[dil]
    ayar = {"dil": dil, "adet": ALISTIRMA_ADET, "nisan": list(NISAN), "hafta": {"url": sayfa_yolu(dil, "weekly"), "ad": b["w_b"]},
            "turler": [{"tur": x, "ad": tur_adi(x, dil), "simge": SIMGE[x], "url": sayfa_yolu(dil, GUNLUK[x][1]), "al": sayfa_yolu(dil, ALISTIRMA[x][0])} for x in GUNLUK],
            "m": {"oyna": g["oyna"], "devam": b["b_devam"], "gunluk": b["b_gunluk"], "alis": b["b_alis"], "eniyi": b["b_eniyi"], "seri": b["b_seri"], "seviye": [a["kolay"], a["orta"], a["zor"]]}}
    ek_sayfa(dil, "my-page", b["b_b"], b["b_g"], f"""<link rel="stylesheet" href="{surumlu('mini.css')}">
<section><h2>{e(b['b_bugun'])}</h2><div class="b-cipler" id="b-bugun"></div></section>
<section><h2>{e(b['b_hafta'])}</h2><div class="b-cipler" id="b-hafta"></div></section>
<section id="b-yarim-bolum" hidden><h2>{e(b['b_yarim'])}</h2><div class="b-cipler" id="b-yarim"></div></section>
<p class="b-bos" id="b-bos">{e(b['b_bos'])}</p>
<section id="b-toplam-bolum" hidden><h2>{e(b['b_toplam'])}: <span id="b-sayi">0</span></h2><div class="b-kartlar" id="b-toplam"></div></section>
<section><h2><a href="{sayfa_yolu(dil, 'badges')}">🏅 {e(MT[dil]['r_b'])}: <span id="b-nisan">0 / {len(NISAN)}</span></a></h2></section>
<section><h2>{e(a['hepsi'])}</h2>{alistirma_kartlari(dil)}</section>
<script>window.BEN={json.dumps(ayar, ensure_ascii=False)}</script><script src="{surumlu('ben.js')}" defer></script>""", noindex=True)


def cozucu_sayfasi(dil):
    b, yol = YT[dil], sayfa_yolu(dil, "sudoku-solver")
    m = {k: b[k] for k in ("ileri", "hepsi", "basa", "temizle", "ornek", "hazir", "cakisma", "az", "yok", "cok", "bitti", "tek_aday", "tek_blok", "tek_satir", "tek_sutun", "kilit_blok", "kilit_cizgi", "acik_kume", "gizli_ikili", "xwing", "cozumden")}
    m.update(sil=GT[dil]["sil"], kare_sec=GT[dil]["kare_sec"])
    ek_sayfa(dil, "sudoku-solver", b["c_b"], b["c_g"], f"""<link rel="stylesheet" href="{surumlu('gunluk.css')}">
<div class="g-kutu c-kutu"><div id="cozucu"><p id="c-durum" role="status" aria-live="polite"></p></div></div>
<section class="g-kural"><h2>{e(b['c_nasil'])}</h2><ul><li>{e(b['c_1'])}</li><li>{e(b['c_2'])}</li><li>{e(b['c_3'])}</li></ul></section>
<section><h2>{e(ET[dil]['rehberler'])}</h2>{rehber_kartlari(dil, ['sudoku'])}</section>
<section><h2>{e(AT[dil]['hepsi'])}</h2>{alistirma_kartlari(dil, ['sudoku'])}<div class="gunluk-izgara" style="margin-top:16px">{gunluk_karti('sudoku', dil)}{haftalik_karti(dil)}</div></section>
<script>window.COZUCU={json.dumps({"m": m}, ensure_ascii=False)}</script><script src="{surumlu('cozucu.js')}" defer></script>""",
             ld=web_oyunu_ld(b["c_b"], b["c_g"], yol, dil, ("WebApplication",), "UtilitiesApplication"))


def yapici_karti(dil):
    resim_ = "".join(f'<span style="background:{"#f0a83c" if x == "2" else "#3f7fd1" if x == "1" else "#fffdf8"}"></span>' for x in "101111012")
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, "nonogram-maker")}"><span class="g-resim" aria-hidden="true">{resim_}</span>'
            f'<span><strong>{e(NT[dil]["y_b"])}</strong><small>{e(NT[dil]["y_g"])}</small></span></a>')


def nonogram_sayfalari(dil):
    """/nonogram-maker/ (çiz, bağlantısını gönder, gelen bulmacayı oyna) ve /nonogram-solver/."""
    b, y, g, o = NT[dil], YT[dil], GT[dil], OYUN["dugum"]
    ayar = gunluk_ayari("nono", dil)[0]["m"]
    ortak = {k: y[k] for k in ("ileri", "hepsi", "basa", "temizle", "ornek")} | {k: ayar[k] for k in ("boya", "bos", "bastan", "ipucu", "kopya", "cozuldu")}
    son = (f'<div class="g-devam"><strong>{e(g["devam_tac"])}</strong>{kaynakli_indir(o, dil, "nonogram")}</div>',
           f'<section><h2>{e(ET[dil]["rehberler"])}</h2>{rehber_kartlari(dil, [r for r in REHBER if REHBER[r][1] == "nono"])}</section>'
           f'<section><h2>{e(AT[dil]["hepsi"])}</h2>{alistirma_kartlari(dil, ["nono"])}<div class="gunluk-izgara" style="margin-top:16px">{gunluk_karti("nono", dil)}{haftalik_karti(dil)}</div></section>')
    for tip, on, slug, oteki, kategori in (("yap", "y", "nonogram-maker", ("nonogram-solver", "🧮", "s"), "GameApplication"), ("coz", "s", "nonogram-solver", ("nonogram-maker", "🎨", "y"), "UtilitiesApplication")):
        m = ortak | {k: v for k, v in b.items() if k[0] == on and not re.fullmatch(r"[ys]_(b|g|\d)", k)}
        liste = "".join(f"<li>{e(b[k])}</li>" for k in (f"{on}_1", f"{on}_2", f"{on}_3", f"{on}_4") if k in b)
        ek_sayfa(dil, slug, b[on + "_b"], b[on + "_g"], f"""<link rel="stylesheet" href="{surumlu('gunluk.css')}">
<div class="g-kutu c-kutu n-kutu"><div id="nono"><p id="c-durum" role="status" aria-live="polite"></p></div></div>
{son[0]}
<section class="g-kural"><h2>{e(y['c_nasil'])}</h2><ul>{liste}</ul></section>
<section><div class="rehber-izgara">{arac_karti(dil, *oteki)}{arac_karti(dil, "sudoku-solver", "🧮", "c")}</div></section>
{son[1]}
<script>window.NONO={json.dumps({"tip": tip, "m": m}, ensure_ascii=False)}</script><script src="{surumlu('nonogram.js')}" defer></script>""",
                 ld=web_oyunu_ld(b[on + "_b"], b[on + "_g"], sayfa_yolu(dil, slug), dil, ("WebApplication",), kategori))


def sinif_kagitlari(dil):
    """Öğretmen paketi: küçük boylu kolay bulmacalar, sonda çözümler."""
    ilk = {"nono": "nonogram", "tac": "crown-puzzle", "ikili": "binairo", "kopru": "bridges"}
    ciz = {"tac": tac_svg, "nono": nono_svg, "kopru": kopru_svg}
    kagit, coz, no = [], "", 0
    for k, boy in (("sudoku4", 4), ("sudoku6", 6), ("nono", 5), ("tac", 6), ("ikili", 6), ("kopru", 7)):
        tur = "sudoku" if k.startswith("sudoku") else k
        c = ciz.get(tur) or (lambda p, cozum=False, tur=tur: rakam_svg(p, tur, cozum))
        kural = [YT[dil]["o_sudoku"].replace("{n}", str(boy))] if tur == "sudoku" else next(b_["liste"] for b_ in RT[dil][ilk[tur]]["bolumler"] if "liste" in b_)
        sekil = ""
        for p in SINIF[k]:
            no += 1
            sekil += f'<figure><figcaption>{e(GT[dil]["yz_no"].replace("{n}", str(no)))}</figcaption>{c(p)}</figure>'
            coz += f'<figure><figcaption>{no}</figcaption>{c(p, True)}</figure>'
        kagit.append((f"{e(GT[dil][tur + '_ad'])} {boy}×{boy}", '<ul class="kurallar">' + "".join(f"<li>{e(x)}</li>" for x in kural) + f'</ul><div class="k-izgara {"k3 k-iri" if len(SINIF[k]) == 6 else "k2 k-genis"}">{sekil}</div>'))
    kagit.append((e(GT[dil]["cozumler"]), f'<div class="k-izgara k6">{coz}</div>'))
    return kagit_sar(kagit, OYUN["dugum"], dil), no


def ogretmen_sayfasi(dil):
    b, g = YT[dil], GT[dil]
    kagitlar, n = sinif_kagitlari(dil)
    pdf, olay = f"/pdf/classroom-{dil}.pdf", "if(window.gtag)gtag('event','%s',{bulmaca:'sinif',transport_type:'beacon'})"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": b["o_b"], "description": b["o_g"], "url": SITE + sayfa_yolu(dil, "teachers"), "inLanguage": dil, "isAccessibleForFree": True,
          "learningResourceType": "worksheet", "audience": {"@type": "EducationalAudience", "educationalRole": "teacher"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}
    ek_sayfa(dil, "teachers", b["o_b"], b["o_g"], f"""{yazdir_basi()}<p class="yazdir-dugmeler"><a class="dugme" href="{pdf}" download onclick="{olay % 'pdf_indir'}">{e(g['pdf'])}</a><button type="button" class="dugme ikinci" onclick="{olay % 'yazdir'};print()">{e(g['yazdir_dugme'])}</button></p>
<section class="g-kural"><h2>{e(b['o_icinde'])}</h2><p>{e(b['o_liste'].replace('{n}', str(n)))}</p><p><strong>{e(b['o_izin'])}</strong></p></section>
<section class="g-kural"><h2>{e(b['o_derste'])}</h2><ol>{"".join(f"<li>{e(b[k])}</li>" for k in ("o_1", "o_2", "o_3", "o_4"))}</ol></section>
<div class="kagitlar">{kagitlar}</div>
<section class="yazdir-son"><h2>{e(g['yazdir_baslik'])}</h2>{yazdir_kartlari(dil)}</section>
<section class="yazdir-son"><h2>{e(AT[dil]['hepsi'])}</h2>{alistirma_kartlari(dil)}</section>
{ekle_kutusu(dil)}""", ld=ld, sinif="yazdirma")


def arac_karti(dil, yol, simge, on):
    b = (YT if on in "bc" else NT)[dil]
    return f'<a class="rehber-kart" href="{sayfa_yolu(dil, yol)}"><strong>{simge} {e(b[on + "_b"])}</strong><small>{e(b[on + "_g"])}</small></a>'


def ogretmen_karti(dil):
    return (f'<a class="rehber-kart" href="{sayfa_yolu(dil, "teachers")}"><strong>🍎 {e(YT[dil]["o_b"])}</strong><small>{e(YT[dil]["o_g"])}</small><em>{e(GT[dil]["yazdir_dugme"])} · PDF →</em></a>')


def takvim_satiri(o, dil):
    """Yakındaki oyunda veri/oyunlar.json'a "cikis": "2027-01-31" yazılınca çıkış tarihi ve takvim dosyası bağlantısı görünür."""
    t = o.get("cikis")
    if canli(o) or not t:
        return ""
    ad, gun = bilgi(o, dil)["ad_kisa"], date.fromisoformat(t)
    kac = lambda x: x.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
    yol = f"{o['slug']}/medya/takvim-{dil}.ics"
    satir = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Brick Bloom//Takvim//TR", "BEGIN:VEVENT", f"UID:cikis-{o['slug']}@brick-bloom.github.io", f"DTSTAMP:{gun:%Y%m%d}T000000Z",
             f"DTSTART;VALUE=DATE:{gun:%Y%m%d}", f"DTEND;VALUE=DATE:{date.fromordinal(gun.toordinal() + 1):%Y%m%d}", "SUMMARY:" + kac(YT[dil]["t_ad"].replace("{ad}", ad)),
             f"URL:{SITE}{sayfa_yolu(dil, o['slug'])}", "TRANSP:TRANSPARENT", "END:VEVENT", "END:VCALENDAR", ""]
    with open(os.path.join(KOK, yol), "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(satir))
    tarih_ = e(YT[dil]["t_tarih"]).replace("{t}", f'<time datetime="{t}" data-yerel>{t}</time>')
    return f'<p class="not takvim">📅 {tarih_} <a href="/{yol}" onclick="if(window.gtag)gtag(\'event\',\'takvim_ekle\',{{oyun:\'{o["slug"]}\',transport_type:\'beacon\'}})">{e(YT[dil]["t_ekle"])}</a></p>'


def oyun_sayfasi(o, dil):
    t = T[dil]
    s = o["slug"]
    b = bilgi(o, dil)
    diller = oyun_dilleri(o)
    yol = sayfa_yolu(dil, s)
    og = paylasim(o, dil)
    v, poster = video(o, dil)
    ek = (f'<meta name="theme-color" content="{o["renk"]}">\n<link rel="icon" href="/{s}/medya/ikon.png">\n'
          f'<link rel="apple-touch-icon" href="/{s}/medya/ikon.png">\n')
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["oyunlar"], "item": SITE + kok(dil)},
        {"@type": "ListItem", "position": 2, "name": b["ad_kisa"], "item": SITE + yol}]}]
    if canli(o):
        ek += f'<meta name="apple-itunes-app" content="app-id={o["appstore_id"]}">\n'
        uyg = {"@context": "https://schema.org", "@type": "MobileApplication" if o.get("uygulama") else ["MobileApplication", "VideoGame"],
               "name": b["ad"], "description": " ".join([b["kisa"]] + b["uzun"])[:500], "url": SITE + yol,
               "image": og, "screenshot": [SITE + u for u in b["ekranlar"]], "inLanguage": diller,
               "operatingSystem": "iOS, Android" if o.get("play_yayinda") else "iOS", "applicationCategory": "BookApplication" if o.get("uygulama") else "GameApplication", "genre": b["tur"],
               "installUrl": f"https://apps.apple.com/app/id{o['appstore_id']}",
               "sameAs": [f"https://apps.apple.com/app/id{o['appstore_id']}"],
               "offers": {"@type": "Offer", "price": "0" if b.get("ucretsiz", True) else None, "priceCurrency": "USD", "availability": "https://schema.org/InStock"},
               "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}
        if b["puan_sayisi"]:
            uyg["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": b["puan"], "ratingCount": b["puan_sayisi"], "bestRating": 5, "worstRating": 1}
        ld.append(uyg)
    sss = sss_listesi(b, dil) if canli(o) else []
    if sss:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sss]})
    if v:
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": f"{b['ad_kisa']} · {t['oynanis']}",
                   "description": b["kisa"], "thumbnailUrl": SITE + poster, "contentUrl": SITE + v,
                   "uploadDate": V["video_tarihi"], "inLanguage": dil})
    ek += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    sayfa = bas(dil, f"{b['ad']} | {V['studyo']}", b["kisa"], yol, og, diller, s, ek)
    yatay = " yatay" if o.get("video_yatay") else ""
    if v:
        vid = f'<div class="video{yatay}" id="oynanis"><video src="{v}" poster="{poster}" autoplay muted loop playsinline preload="metadata" controls aria-label="{e(b["ad_kisa"])} · {e(t["oynanis"])}"></video></div>'
    else:
        vid = f'<div class="video" id="oynanis">{resim(b["ekranlar"][0], b["ad_kisa"])}</div>'
    galeri_yatay = " yatay" if o.get("ekran_yatay") else ""
    galeri = "".join(resim(u, f'{b["ad_kisa"]} – {t["ekranlar"]} {i}', ' loading="lazy"') for i, u in enumerate(b["ekranlar"], 1))
    durum = "" if canli(o) else f'<p class="not">{e(t["inceleme_not" if inceleme(o) else "yakinda_not_uyg" if o.get("uygulama") else "yakinda_not"])}</p>' + takvim_satiri(o, dil)
    uzun = "".join(f"<p>{e(p)}</p>" for p in b["uzun"])
    one_cikan = ""
    if b["maddeler"]:
        one_cikan = (f'<section class="belir"><h2>{e(t["one_cikan"])}</h2><ul class="maddeler">'
                     + "".join(f"<li>{e(m)}</li>" for m in b["maddeler"]) + "</ul></section>")
    yapiskan = ""
    if canli(o):
        yapiskan = (f'<div class="yapiskan" id="yapiskan" hidden><img src="/{s}/medya/ikon.png" width="40" height="40" alt="">'
                    f'<strong>{e(b["ad_kisa"])}</strong>{indir_dugmesi(o, dil)}</div>')
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, diller, s)}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(t['oyunlar'])}</a> / {e(b['ad_kisa'])}</nav>
<section class="oyun-bas">
<div class="oyun-metin">
<div class="kart-bas"><img class="ikon" src="/{s}/medya/ikon.png" width="96" height="96" alt=""><div><h1>{e(b['ad_kisa'])}</h1><p class="tur">{e(b['tur'])}</p>{rozet(o, dil)}</div></div>
{puan_html(b, dil)}
<p class="giris">{e(b['kisa'])}</p>
<div class="uzun">{uzun}</div>
{durum}
<div class="kart-alt" id="ana-indir"><div class="eylem">{indir_dugmesi(o, dil, True)}{dene_baglantisi(o, dil)}</div>{qr_kutu(o, dil)}</div>
</div>
{vid}
</section>
{f'<section class="belir">{gunluk_bolumu(dil, [x for x in GUNLUK if GUNLUK[x][0] == s])}</section>' if s in GUNLUK_ILK else ""}
{f'<section class="belir"><div class="gunluk-izgara">{demo_karti(dil, s)}</div></section>' if s in DEMOLAR else ""}
{f'<section class="belir"><h2>{e(ET[dil]["rehberler"])}</h2>{rehber_kartlari(dil, [r for r in REHBER if REHBER[r][0] == s])}</section>' if s in {x[0] for x in REHBER.values()} else ""}
{one_cikan}
<section class="belir">
<h2>{e(t['ekranlar'])}</h2>
<div class="galeri{galeri_yatay}">{galeri}</div>
<p class="dosyalar">{oyun_ekleri(o, dil)}</p>
</section>
{yorum_html(b, dil)}
{yenilik_html(b, dil)}
{sss_html(sss, dil)}
{diger_oyunlar(o, dil)}
<section class="baglantilar">
{"".join(f'<a href="/{s}/{k}/#{dil}">{e(ad)}</a>' for k, ad in (("support", t["destek"]), ("privacy", t["gizlilik"]), ("terms", SARTLAR[dil][1])) if os.path.exists(os.path.join(KOK, s, k, "index.html")))}
</section>
</main>
{yapiskan}
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def sss_listesi(b, dil):
    t, ad = T[dil], b["ad_kisa"]
    if b.get("ios") is None:
        return []
    f = lambda k, **kw: t[k].format(ad=ad, **kw)
    liste = [(f("s_ucret"), f("c_ucretsiz" if b["ucretsiz"] else "c_ucretli")),
             (f("s_cihaz"), f("c_cihaz_ipad" if b["ipad"] else "c_cihaz", ios=b["ios"]))]
    if b.get("dil_sayisi"):
        liste.append((f("s_dil"), f("c_dil", n=b["dil_sayisi"])))
    if b.get("yas"):
        liste.append((f("s_yas"), f("c_yas", yas=b["yas"])))
    if b.get("boyut_mb"):
        liste.append((f("s_boyut"), f("c_boyut", mb=b["boyut_mb"])))
    return liste


def sss_html(sss, dil):
    if not sss:
        return ""
    return (f'<section class="belir sss"><h2>{e(T[dil]["sss"])}</h2>'
            + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in sss) + "</section>")


def yenilik_html(b, dil):
    if not b.get("surum_notu"):
        return ""
    md = "" if b["dil"] == dil else f' lang="{b["dil"]}"'
    govde = surum_notu_html(b["surum_notu"])
    return (f'<section class="belir yenilik"><h2>{e(T[dil]["yenilikler"])}</h2>'
            f'<p class="surum">{e(T[dil]["surum"].format(v=b["surum"], t=b["surum_tarihi"]))}</p><div{md}>{govde}</div></section>')


def surum_notu_html(metin):
    satirlar = [x.strip() for x in metin.split("\n") if x.strip()]
    govde = "".join(f"<li>{e(x.lstrip('•-· ').strip())}</li>" if x[:1] in "•-·" else f"<p>{e(x)}</p>" for x in satirlar)
    govde = govde.replace("</li><p>", "</li></ul><p>").replace("</p><li>", "</p><ul><li>")
    if govde.startswith("<li>"):
        govde = "<ul>" + govde
    if govde.endswith("</li>"):
        govde += "</ul>"
    return govde


def yorum_html(b, dil):
    if b["dil"] != dil or not b.get("yorumlar"):
        return ""
    kartlar = "".join(
        f'<blockquote class="yorum"><span class="yildiz" aria-label="{y["puan"]}/5">{"★" * y["puan"]}</span>'
        f'<strong>{e(y["baslik"])}</strong><p>{e(y["metin"])}</p><cite>{e(y["yazar"])} · App Store</cite></blockquote>'
        for y in b["yorumlar"])
    return f'<section class="belir"><h2>{e(T[dil]["yorumlar"])}</h2><div class="yorumlar">{kartlar}</div></section>'


def basin_sayfasi(dil):
    t = T[dil]
    yol = kok(dil) + "basin/"
    bloklar = []
    for o in V["oyunlar"]:
        b = bilgi(o, dil)
        s = o["slug"]
        dosyalar = [(t["b_ikon"], f"/{s}/medya/ikon.png")]
        if os.path.exists(os.path.join(KOK, s, "icon-512.png")):
            dosyalar.append((t["b_ikon"] + " 512", f"/{s}/icon-512.png"))
        dosyalar.append((t["b_paylasim"], paylasim(o, dil).replace(SITE, "")))
        v, _ = video(o, dil)
        if v:
            dosyalar.append((t["b_video"], v))
        tembel = ' loading="lazy"'
        ekran = "".join('<a href="' + u + '" download>' + resim(u, b["ad_kisa"] + " – " + t["ekranlar"] + f" {i}", tembel) + "</a>"
                        for i, u in enumerate(b["ekranlar"], 1))
        md = "" if b["dil"] == dil else f' lang="{b["dil"]}"'
        bloklar.append(
            f'<section class="basin-oyun belir" id="{s}" style="--vurgu:{o["renk"]}">'
            f'<div class="kart-bas"><img class="ikon" src="/{s}/medya/ikon.png" width="72" height="72" alt="">'
            f'<div><h2><a href="{sayfa_yolu(hedef_dil(o, dil), s)}"{md}>{e(b["ad_kisa"])}</a></h2><p class="tur"{md}>{e(b["tur"])}</p>{rozet(o, dil)}</div></div>'
            f'<p{md}>{e(b["kisa"])}</p>'
            f'<p class="dosyalar">' + " · ".join(f'<a href="{u}" download>{e(ad)}</a>' for ad, u in dosyalar) + "</p>"
            f'<div class="galeri basin-galeri">{ekran}</div></section>')
    diller = DILLER
    sayfa = bas(dil, f"{t['basin']} | {V['studyo']}", t["basin_giris"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", diller, "basin")
    sayfa += f"""<body>
{ust(dil, diller, "basin")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(t['basin'])}</nav>
<h1>{e(t['basin'])}</h1>
<p class="giris">{e(t['basin_giris'])}</p>
<section class="belir"><h2>{e(t['b_hakkinda'])}</h2><p>{e(V['studyo'])} · {e(t['ust_yazi'])}. {e(t['giris'])}</p>
<p class="dosyalar"><a href="/medya/logo.png" download>Logo (PNG)</a></p></section>
{"".join(bloklar)}
<section class="belir"><h2>{e(t['b_iletisim'])}</h2><p>{e(t['b_iletisim_not'])}</p></section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


# ---------------------------------------------------------------- Rehberler, yenilikler, test, Thunder Rods demosu
# adres -> (oyun, yazının sonunda oynanacak günlük bulmaca)
REHBER = {"murder-logic-puzzles": ("casebound", "vaka"), "deduction-tactics": ("casebound", "vaka"), "crown-puzzle": ("dugum", "tac"), "nonogram": ("dugum", "nono"),
          "sudoku": ("dugum", "sudoku"), "binairo": ("dugum", "ikili"), "bridges": ("dugum", "kopru"),
          "thunder-rods-tips": ("thunder-rods", None), "kacak-aslan-tips": ("kacakaslan", None), "brickwright-tips": ("brickwright", None), "fifth-chair-tips": ("fifthchair", None)}
# Oyun rehberleri: başlıktaki {ad} oyunun o dildeki mağaza adı olur; iki ekran görüntüsü (sıra no) metnin yanında durur.
REHBER_EKRAN = {"thunder-rods-tips": (1, 2), "kacak-aslan-tips": (1, 5), "brickwright-tips": (2, 3), "fifth-chair-tips": (2, 4)}
for _r in REHBER_EKRAN:
    for _d in DILLER:
        RT[_d][_r]["baslik"] = RT[_d][_r]["baslik"].replace("{ad}", bilgi(next(x for x in V["oyunlar"] if x["slug"] == REHBER[_r][0]), _d)["ad_kisa"])


def rehber_ekranlari(ad, dil):
    o = next(x for x in V["oyunlar"] if x["slug"] == REHBER[ad][0])
    b = bilgi(o, dil)
    return (f'<figure class="sekil ekranlar{" yatay" if o.get("ekran_yatay") else ""}">'
            + "".join(resim(b["ekranlar"][i - 1], f'{b["ad_kisa"]} – {T[dil]["ekranlar"]} {i}', ' loading="lazy"') for i in REHBER_EKRAN[ad] if i <= len(b["ekranlar"])) + "</figure>")


def ek_basi():
    return f'<link rel="stylesheet" href="{surumlu("ekler.css")}">\n'


def kaynakli_indir(o, dil, kaynak):
    return indir_dugmesi(o, dil).replace("/" + kaynak_kodu("site", dil) + "/", f"/{kaynak}/")


def tahta_svg(satirlar, renkler, isaret=None, kapali=(), ust_sayi=None, sol_sayi=None, etiket=True, sinir=True):
    """Rehber çizimi. satirlar: her karenin renk harfi; isaret: {"B3": "Mia" | "tac" | "×"}; ust/sol_sayi: nonogram sayıları."""
    n, m, k = len(satirlar[0]), len(satirlar), 56
    sol, ust_ = (54 if sol_sayi else 26 if etiket else 2), (58 if ust_sayi else 26 if etiket else 2)
    x0, y0 = sol + (22 if sol_sayi else 0), ust_ + (18 if ust_sayi else 0)
    p = [f'<svg viewBox="0 0 {x0 + n * k + 3} {y0 + m * k + 3}" aria-hidden="true">']
    yazi = lambda x, y, t, b, ek="": f'<text x="{x}" y="{y}" font-size="{b}" font-weight="700" text-anchor="middle" fill="currentColor"{ek}>{e(t)}</text>'
    if etiket:
        for c in range(n):
            p.append(yazi(x0 + c * k + k / 2, 18, "ABCDEFGHIJ"[c], 15, ' opacity=".65"'))
        for r in range(m):
            p.append(yazi(12, y0 + r * k + k / 2 + 5, str(r + 1), 15, ' opacity=".65"'))
    for c, u in enumerate(ust_sayi or []):
        for i, t in enumerate(reversed(u.split())):
            p.append(yazi(x0 + c * k + k / 2, y0 - 8 - i * 18, t, 17))
    for r, u in enumerate(sol_sayi or []):
        p.append(yazi(x0 - 22, y0 + r * k + k / 2 + 6, u, 17, ' word-spacing="6"'))
    for r, s in enumerate(satirlar):
        for c, h in enumerate(s):
            ad = "ABCDEFGHIJ"[c] + str(r + 1)
            x, y = x0 + c * k, y0 + r * k
            p.append(f'<rect x="{x}" y="{y}" width="{k}" height="{k}" fill="{renkler[h]}" stroke="#241f1b" stroke-opacity=".35"/>')
            if ad in kapali:
                p.append(f'<rect x="{x}" y="{y}" width="{k}" height="{k}" fill="#241f1b" fill-opacity=".45"/>')
            v = (isaret or {}).get(ad)
            if v and v[0] in "=+":  # rakam: "=5" verilen, "+5" çözümde bulunan
                p.append(f'<text x="{x + k / 2}" y="{y + k / 2 + 11}" font-size="31" font-weight="{800 if v[0] == "=" else 600}" text-anchor="middle" fill="{"#241f1b" if v[0] == "=" else "#1f5fae"}">{v[1:]}</text>')
            elif v == "tac":
                p.append(f'<g transform="translate({x + 14},{y + 16})"><path d="M3 20h22l2-14-7 5-6-9-6 9-7-5z" fill="#241f1b"/></g>')
            elif v == "×":
                p.append(f'<text x="{x + k / 2}" y="{y + k / 2 + 8}" font-size="24" font-weight="700" text-anchor="middle" fill="#8a7f72">×</text>')
            elif v:
                kotu = v.startswith("!")
                p.append(f'<rect x="{x + 4}" y="{y + 15}" width="{k - 8}" height="26" rx="13" fill="{"#c2362c" if kotu else "#241f1b"}"/>'
                         f'<text x="{x + k / 2}" y="{y + 33}" font-size="{15 if len(v.strip("!")) < 5 else 13}" font-weight="700" text-anchor="middle" fill="#fff">{e(v.strip("!"))}</text>')
    if sinir:
        for r in range(m):
            for c in range(n):
                x, y = x0 + c * k, y0 + r * k
                if c + 1 < n and satirlar[r][c] != satirlar[r][c + 1]:
                    p.append(f'<path d="M{x + k} {y}v{k}" stroke="#241f1b" stroke-width="3"/>')
                if r + 1 < m and satirlar[r][c] != satirlar[r + 1][c]:
                    p.append(f'<path d="M{x} {y + k}h{k}" stroke="#241f1b" stroke-width="3"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{n * k}" height="{m * k}" fill="none" stroke="#241f1b" stroke-width="3"/></svg>')
    return "".join(p)


_ODA = {"L": "#d9b98c", "K": "#bcd3d8", "G": "#bcd6a4", "0": "#e2d878", "1": "#accdcd", "2": "#e892ab", "3": "#b1abed", "4": "#d2a689", ".": "#fffdf8", "#": "#3f7fd1", "+": "#e9dfcb"}
_VAKA = ["LLKK", "LLKK", "GGGG", "GGGG"]
_TACLI = ["00022", "11222", "12222", "13222", "33324"]
_KALP = [".#.#.", "#####", "#####", ".###.", "..#.."]


_KUTU = {**_ODA, "a": "#fffdf8", "b": "#f3ecdf"}
# Rehberlerin küçük örnekleri (verilen kareler, çözüm); adımları veri/rehber.json anlatır
_SUDOKU4 = ("1..4..1..1.34...", "1234341221434321")
_IKILI4 = (".11.......1....0", "0110100100111100")
_KOPRU6 = {"n": 5, "m": 4, "a": "40302" "00000" "00001" "30010", "k": [[0, 2, 2], [0, 15, 2], [2, 4, 1], [15, 18, 1], [4, 14, 1]]}


def rakam_sekli(satirlar, ornek, dolu):
    n = len(satirlar)
    return tahta_svg(satirlar, _KUTU, {"ABCD"[i % n] + str(i // n + 1): "=" + g if g != "." else "+" + c for i, (g, c) in enumerate(zip(*ornek)) if g != "." or dolu})


def rakam_svg(p, tur, cozum=False):
    """Kâğıda basılan Sudoku ve Binairo."""
    n, k, kaydir = round(len(p["g"]) ** .5), 40, 1 if tur == "ikili" else 0
    p_ = [f'<svg viewBox="0 0 {n * k + 4} {n * k + 4}" aria-hidden="true"><g transform="translate(2,2)">']
    for i, (g, c) in enumerate(zip(p["g"], p["s"])):
        x, y = i % n * k, i // n * k
        if g != "0" and cozum:
            p_.append(f'<rect x="{x}" y="{y}" width="{k}" height="{k}" fill="#e6e2da"/>')
        if g != "0" or cozum:
            p_.append(f'<text x="{x + k / 2}" y="{y + 28.5}" font-size="24" font-weight="{700 if g != "0" else 400}" text-anchor="middle">{int(c) - kaydir}</text>')
    for i in range(n + 1):
        # kutu eni/boyu: 9×9'da 3×3, 6×6'da 3×2, 4×4'te 2×2
        dik, yat = (2.8 if i in (0, n) or tur == "sudoku" and i % kutu == 0 else 0.9 for kutu in ((2, 2) if n == 4 else (3, 2) if n == 6 else (3, 3)))
        p_.append(f'<path d="M{i * k} 0v{n * k}" stroke="#241f1b" stroke-width="{dik}" stroke-linecap="square"/><path d="M0 {i * k}h{n * k}" stroke="#241f1b" stroke-width="{yat}" stroke-linecap="square"/>' if dik != yat
                  else f'<path d="M{i * k} 0v{n * k}M0 {i * k}h{n * k}" stroke="#241f1b" stroke-width="{dik}" stroke-linecap="square"/>')
    return "".join(p_) + "</g></svg>"


def kopru_svg(p, cozum=False, etiket=False):
    n, m, k = p["n"], p.get("m", p["n"]), 56
    s, o = 26 if etiket else 2, []
    for a, b, v in p["k"]:
        x1, y1, x2, y2 = s + a % n * k + k / 2, s + a // n * k + k / 2, s + b % n * k + k / 2, s + b // n * k + k / 2
        for d in ((-5, 5) if v == 2 else (0,) if v else ()) if cozum else ():
            dx, dy = (0, d) if y1 == y2 else (d, 0)
            o.append(f'<path d="M{x1 + dx} {y1 + dy}L{x2 + dx} {y2 + dy}" stroke="#3f7fd1" stroke-width="4.5"/>')
    for i, v in enumerate(p["a"]):
        if v != "0":
            x, y = s + i % n * k + k / 2, s + i // n * k + k / 2
            o.append(f'<circle cx="{x}" cy="{y}" r="21" fill="#fff" stroke="#241f1b" stroke-width="2.6"/><text x="{x}" y="{y + 8.5}" font-size="24" font-weight="700" text-anchor="middle" fill="#241f1b">{v}</text>')
    harf = "".join(f'<text x="{s + c * k + k / 2}" y="18" font-size="15" font-weight="700" text-anchor="middle" fill="currentColor" opacity=".65">{"ABCDE"[c]}</text>' for c in range(n)) + "".join(
        f'<text x="12" y="{s + r * k + k / 2 + 5}" font-size="15" font-weight="700" text-anchor="middle" fill="currentColor" opacity=".65">{r + 1}</text>' for r in range(m)) if etiket else ""
    return (f'<svg viewBox="0 0 {s + n * k + 2} {s + m * k + 2}" aria-hidden="true">{harf}<rect x="{s}" y="{s}" width="{n * k}" height="{m * k}" fill="{"#fffdf8" if etiket else "#fff"}" stroke="#241f1b" stroke-width="{2.6 if etiket else 1.4}"/>'
            + "".join(o) + "</svg>")


def rehber_sekli(ad):
    ust5, sol5 = ["2", "4", "4", "4", "2"], ["1 1", "5", "5", "3", "1"]
    if ad == "vaka_bos":
        ic = tahta_svg(_VAKA, _ODA)
    elif ad == "vaka_dolu":
        ic = tahta_svg(_VAKA, _ODA, {"D4": "Victor", "C1": "Leo", "A2": "Ada", "B3": "!Mia"})
    elif ad == "cift":
        kapali = [c + r for c in "ABCDE" for r in "12"]
        ic = tahta_svg(["+++++", "+++++", ".....", ".....", "....."], _ODA, {"A1": "Ada", "B2": "Ada", "D1": "Leo", "C2": "Leo"}, [x for x in kapali if x not in ("A1", "B2", "D1", "C2")], sinir=False)
    elif ad == "tac_bos":
        ic = tahta_svg(_TACLI, _ODA)
    elif ad == "tac_dolu":
        ic = tahta_svg(_TACLI, _ODA, {x: "tac" for x in ("C1", "A2", "D3", "B4", "E5")})
    elif ad == "nono_bos":
        ic = tahta_svg(["....."] * 5, _ODA, None, (), ust5, sol5, sinir=False)
    elif ad == "nono_dolu":
        ic = tahta_svg(_KALP, _ODA, {"ABCDE"[c] + str(r + 1): "×" for r in range(5) for c in range(5) if _KALP[r][c] == "."}, (), ust5, sol5, sinir=False)
    elif ad.startswith("sudoku"):
        ic = rakam_sekli(["aabb", "aabb", "bbaa", "bbaa"], _SUDOKU4, ad.endswith("dolu"))
    elif ad.startswith("ikili"):
        ic = rakam_sekli(["aaaa"] * 4, _IKILI4, ad.endswith("dolu"))
    elif ad.startswith("kopru"):
        ic = kopru_svg(_KOPRU6, ad.endswith("dolu"), etiket=True)
    elif ad == "ortusme":
        ic = tahta_svg(["+++++++...", "...+++++++", "...####..."], _ODA, etiket=False, sinir=False)
        return f'<figure class="sekil genis">{ic}</figure>'
    return f'<figure class="sekil">{ic}</figure>'


def rehber_kartlari(dil, sluglar=None):
    return '<div class="rehber-izgara">' + "".join(
        f'<a class="rehber-kart" href="{sayfa_yolu(dil, "guides/" + r)}"><strong>{e(RT[dil][r]["baslik"])}</strong><small>{e(RT[dil][r]["aciklama"])}</small><em>{e(ET[dil]["rehber_oku"])} →</em></a>'
        for r in (sluglar or REHBER)) + "</div>"


def rehber_listesi(dil):
    t, yol = ET[dil], sayfa_yolu(dil, "guides")
    sayfa = bas(dil, f"{t['rehberler']} | {V['studyo']}", t["rehberler_alt"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "guides", ek_basi())
    sayfa += f"""<body>
{ust(dil, DILLER, "guides")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(t['rehberler'])}</nav>
<div class="ek-bas"><h1>{e(t['rehberler'])}</h1><p class="giris">{e(t['rehberler_alt'])}</p></div>
<section>{rehber_kartlari(dil)}</section>
<section>{gunluk_bolumu(dil, list(GUNLUK))}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def rehber_sayfasi(ad, dil):
    r, t = RT[dil][ad], ET[dil]
    oyun, gunluk = REHBER[ad]
    o = next(x for x in V["oyunlar"] if x["slug"] == oyun)
    b, slug = bilgi(o, dil), "guides/" + ad
    yol = sayfa_yolu(dil, slug)
    govde = []
    for x in r["bolumler"]:
        ic = "".join(f"<p>{e(p)}</p>" for p in x.get("p", []))
        if x.get("liste"):
            ic += "<ul>" + "".join(f"<li>{e(m)}</li>" for m in x["liste"]) + "</ul>"
        if x.get("sira"):
            ic += "<ol>" + "".join(f"<li>{e(m)}</li>" for m in x["sira"]) + "</ol>"
        if x.get("sekil"):
            ic += rehber_ekranlari(ad, dil) if x["sekil"] == "ekran" else rehber_sekli(x["sekil"])
        govde.append(f"<section><h2>{e(x['h'])}</h2>{ic}</section>")
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["rehberler"], "item": SITE + sayfa_yolu(dil, "guides")},
              {"@type": "ListItem", "position": 2, "name": r["baslik"], "item": SITE + yol}]},
          {"@context": "https://schema.org", "@type": "Article", "headline": r["baslik"], "description": r["aciklama"], "inLanguage": dil, "image": paylasim(o, dil),
           "datePublished": V["rehber_tarihi"] if gunluk else "2026-12-26", "mainEntityOfPage": SITE + yol, "author": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/", "logo": f"{SITE}/medya/logo.png"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in r["sss"]]}]
    ek = ek_basi() + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    kart = gunluk_karti(gunluk, dil) if gunluk else demo_karti(dil, oyun) if oyun in DEMOLAR else ""
    dene = f'<div class="gunluk-izgara">{kart}</div>' if kart else ""
    sayfa = bas(dil, f"{r['baslik']} | {b['ad_kisa'] if gunluk else V['studyo']}", r["aciklama"], yol, paylasim(o, dil), DILLER, slug, ek)
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, DILLER, slug)}
<main class="kap oyun">
<nav class="iz"><a href="{sayfa_yolu(dil, 'guides')}">{e(t['rehberler'])}</a> / {e(r['baslik'])}</nav>
<article class="yazi">
<h1>{e(r['baslik'])}</h1>
<p class="giris">{e(r['giris'])}</p>
{"".join(govde)}
{dene}
<div class="yazi-cagri"><img class="ikon" src="/{oyun}/medya/ikon.png" width="56" height="56" alt=""><strong>{e(GT[dil][GUNLUK[gunluk][4]] if gunluk else b["kisa"])}</strong>{kaynakli_indir(o, dil, "rehber")}</div>
<section class="sss"><h2>{e(t['sss'])}</h2>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in r["sss"])}</section>
</article>
<section><h2>{e(t['diger_rehber'])}</h2>{rehber_kartlari(dil, [x for x in REHBER if x != ad])}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def surumleri_biriktir():
    """App Store yalnız son sürümün notunu verir; geçmiş burada birikir: veri/surumler.json."""
    yol = os.path.join(KOK, "veri", "surumler.json")
    h = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
    for slug, m in MAGAZA.items():
        for d, x in m.items():
            if x.get("surum") and x.get("surum_notu"):
                k = h.setdefault(slug, {}).setdefault(x["surum"], {"tarih": x["surum_tarihi"], "not": {}})
                k["not"][d] = x["surum_notu"]
    yaz("veri/surumler.json", json.dumps(h, ensure_ascii=False, indent=1, sort_keys=True))
    return h


def haber_sayfasi(dil, surumler):
    t, yol = ET[dil], sayfa_yolu(dil, "news")
    oyun = {o["slug"]: o for o in V["oyunlar"]}
    hepsi = sorted(((x["tarih"], s, v, x["not"]) for s, m in surumler.items() for v, x in m.items()), key=lambda x: (x[0], x[1], x[2]), reverse=True)
    satir = []
    for tarih, s, v, notlar in hepsi:
        o = oyun[s]
        b, d = bilgi(o, dil), dil if dil in notlar else "en" if "en" in notlar else next(iter(notlar))
        md = "" if d == dil else f' lang="{d}"'
        satir.append(f'<article class="haber"><img class="ikon" src="/{s}/medya/ikon.png" width="64" height="64" alt="" loading="lazy"><div><h2><a href="{sayfa_yolu(hedef_dil(o, dil), s)}">{e(b["ad_kisa"])}</a></h2>'
                     f'<p class="surum"><time datetime="{tarih}">{e(T[dil]["surum"].format(v=v, t=tarih))}</time></p><div{md}>{surum_notu_html(notlar[d])}</div></div></article>')
    sayfa = bas(dil, f"{t['haberler']} | {V['studyo']}", t["haberler_alt"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "news", ek_basi())
    sayfa += f"""<body>
{ust(dil, DILLER, "news")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(t['haberler'])}</nav>
<div class="ek-bas"><h1>{e(t['haberler'])}</h1><p class="giris">{e(t['haberler_alt'])}</p></div>
{"".join(satir)}
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


# Testin puanları: soru -> seçenek -> oyun puanları. Değiştirince her oyunun çıkabildiğini denetle.
TEST_PUAN = [
    [{"kacakaslan": 2, "thunder-rods": 2, "dugum": 1}, {"dugum": 2, "casebound": 1, "kacakaslan": 1, "brickwright": 1}, {"fifthchair": 2, "brickwright": 2, "casebound": 1}],
    [{"casebound": 3, "dugum": 2}, {"kacakaslan": 4}, {"brickwright": 3, "thunder-rods": 3}, {"fifthchair": 4, "casebound": 1}],
    [{"dugum": 2, "casebound": 1, "brickwright": 1, "fifthchair": 1}, {"kacakaslan": 3, "fifthchair": 1}, {"thunder-rods": 4}],
    [{"casebound": 3}, {"kacakaslan": 3}, {"thunder-rods": 3}, {"brickwright": 3}, {"fifthchair": 3}, {"dugum": 3}],
]
TEST_OYUN = ["casebound", "dugum", "kacakaslan", "thunder-rods", "brickwright", "fifthchair"]


def test_seridi(dil):
    t = ET[dil]
    return f'<div class="test-serit"><div><h2>{e(t["test_baslik"])}</h2><p>{e(t["test_alt"])}</p></div><a class="dugme" href="{sayfa_yolu(dil, "quiz")}">{e(t["test_basla"])} →</a></div>'


def test_sayfasi(dil):
    t, yol = ET[dil], sayfa_yolu(dil, "quiz")
    oyunlar = {s: next(o for o in V["oyunlar"] if o["slug"] == s) for s in TEST_OYUN}
    kartlar, mini = [], []
    for s, o in oyunlar.items():
        b = bilgi(o, dil)
        md = f' lang="{b["dil"]}"' if b["dil"] != dil else ""
        ayr = f'<a class="ikincil" href="{sayfa_yolu(hedef_dil(o, dil), s)}">{e(T[dil]["ayrinti"])} →</a>'
        if s in GUNLUK_ILK or s in DEMOLAR:
            ayr = f'<a class="ikincil" href="{sayfa_yolu(dil, s + ("/daily" if s in GUNLUK_ILK else "/demo"))}">▶ {e(GT[dil]["oyna"] if s in GUNLUK_ILK else DT[dil]["oyna"])}</a>' + ayr
        kartlar.append(f'<div class="t-oyun" data-oyun="{s}" style="--vurgu:{o["renk"]}" hidden><div class="kart-bas"><img class="ikon" src="/{s}/medya/ikon.png" width="84" height="84" alt=""><div><h2{md}>{e(b["ad_kisa"])}</h2><p class="tur"{md}>{e(b["tur"])}</p></div></div>'
                       f'<p class="t-neden">{e(t["neden"][s])}</p><p{md}>{e(b["kisa"])}</p><div class="eylem">{kaynakli_indir(o, dil, "test")}{ayr}</div></div>')
        mini.append(f'<a class="mini" data-oyun="{s}" href="{sayfa_yolu(hedef_dil(o, dil), s)}" style="--vurgu:{o["renk"]}" hidden><img src="/{s}/medya/ikon.png" width="56" height="56" alt=""><span><strong{md}>{e(b["ad_kisa"])}</strong><small{md}>{e(b["tur"])}</small></span></a>')
    ayar = {"oyunlar": TEST_OYUN, "sorular": t["sorular"], "puan": TEST_PUAN, "adlar": {s: bilgi(o, dil)["ad_kisa"] for s, o in oyunlar.items()},
            "paylas": f"{SITE}{yol}?utm_source=paylas&utm_medium=test", "m": {"soru": t["test_soru"], "paylas": t["test_paylas_metin"], "kopya": GT[dil]["kopya"]}}
    ek = ek_basi() + f'<script>window.TEST={json.dumps(ayar, ensure_ascii=False)}</script>\n'
    sayfa = bas(dil, f"{t['test_baslik']} | {V['studyo']}", t["test_alt"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "quiz", ek)
    sayfa += f"""<body>
{ust(dil, DILLER, "quiz")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(t['test_baslik'])}</nav>
<div class="ek-bas"><h1>{e(t['test_baslik'])}</h1><p class="giris">{e(t['test_alt'])}</p></div>
<div class="test">
<div id="t-sorular"><div class="test-ilerleme"><span id="t-sayi"></span><i aria-hidden="true"><b id="t-cubuk"></b></i></div>
<h2 id="t-soru" tabindex="-1"></h2><div class="test-secenek" id="t-secenek"></div><button type="button" class="test-geri" id="t-geri" hidden>← {e(t['test_geri'])}</button></div>
<div id="t-sonuc" class="t-sonuc" tabindex="-1" hidden><p class="t-ust">{e(t['test_sonuc'])}</p>{"".join(kartlar)}
<div class="t-ikinci"><p>{e(t['test_ikinci'])}</p>{"".join(mini)}</div>
<div class="eylem"><button type="button" class="ikincil" id="t-paylas" data-metin="{e(t['test_paylas'])}">{e(t['test_paylas'])}</button><button type="button" class="ikincil" id="t-tekrar">{e(t['test_tekrar'])}</button></div></div>
</div>
</main>
{alt(dil)}
<script src="{surumlu('test.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def demo2_sayfasi(dil, slug):
    """Hazır web derlemesi çerçeve içinde. Mağazadaki oyunda 5 dakikada bir uygulamayı önerir, yayında olmayanda süre sınırı yok."""
    alt_slug, (bicim, zemin_) = slug + "/demo", CERCEVELI[slug]
    o = next(x for x in V["oyunlar"] if x["slug"] == slug)
    b, m, t, x = bilgi(o, dil), DT[dil], T[dil], deneme_metni(dil, slug)
    yol = sayfa_yolu(dil, alt_slug)
    mb = max(1, round(sum(os.path.getsize(os.path.join(k_, f)) for k_, _, ff in os.walk(os.path.join(KOK, slug, "demo", "oyun")) for f in ff) / 1e6))
    kendi_dili = dil in DENEME_DIL.get(slug, " ".join(DILLER)).split()
    ayar = {"oyun": slug, "dil": dil if kendi_dili else "en", "ad": b["ad_kisa"], "yol": f"/{slug}/demo/oyun/", "sinir": 300 if canli(o) else 0, "m": {"yukleniyor": m["yukleniyor"]}}
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["oyunlar"], "item": SITE + kok(dil)},
              {"@type": "ListItem", "position": 2, "name": b["ad_kisa"], "item": SITE + sayfa_yolu(hedef_dil(o, dil), slug)},
              {"@type": "ListItem", "position": 3, "name": m["oyna"], "item": SITE + yol}]},
          {"@context": "https://schema.org", "@type": ["WebApplication", "VideoGame"], "name": x["baslik"], "description": x["giris"], "url": SITE + yol,
           "applicationCategory": "GameApplication", "operatingSystem": "Web", "inLanguage": dil, "isAccessibleForFree": True, "image": paylasim(o, dil),
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}]
    ek = (f'<meta name="theme-color" content="{zemin_}">\n<link rel="icon" href="/{slug}/medya/ikon.png">\n<link rel="apple-touch-icon" href="/{slug}/medya/ikon.png">\n'
          f'<link rel="stylesheet" href="{surumlu("gunluk.css")}">\n<link rel="stylesheet" href="{surumlu("demo.css")}">\n'
          f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<script>window.DEMO={json.dumps(ayar, ensure_ascii=False)}</script>\n')
    indir = kaynakli_indir(o, dil, "demo") if canli(o) else indir_dugmesi(o, dil)
    digerleri = "".join(demo_karti(dil, s) for s in DEMOLAR if s != slug)
    sayfa = bas(dil, x["baslik"], x["giris"], yol, paylasim(o, dil), DILLER, alt_slug, ek)
    sayfa += f"""<body style="--vurgu:{o['renk']}">
{ust(dil, DILLER, alt_slug)}
<main class="kap gunluk-sayfa">
<nav class="iz"><a href="{kok(dil)}">{e(t['oyunlar'])}</a> / <a href="{sayfa_yolu(hedef_dil(o, dil), slug)}">{e(b['ad_kisa'])}</a></nav>
<div class="g-bas"><img class="ikon" src="/{slug}/medya/ikon.png" width="60" height="60" alt=""><h1>{e(x['baslik'])}</h1></div>
<p class="g-giris">{e(x['giris'])}</p>
<div id="demo" class="{bicim}" style="--afis:url(/{slug}/medya/demo-afis.webp);--dzemin:{zemin_}">
<div id="d-perde">
<div id="d-giris"><button type="button" class="d-dugme" id="d-oyna">{e(m['oyna'])}</button><small>{e(m['boyut'].replace('{mb}', str(mb)))}</small><p id="d-hata" role="alert" hidden>{e(m['hata'] if canli(o) else x['hata_yakinda'])}</p></div>
<div id="d-yukle" hidden><p id="d-yuzde" role="status"></p><div class="d-serit"><div id="d-cubuk"></div></div></div>
<div id="d-durdu" hidden><h2>{e(m['durdu'])}</h2><button type="button" class="d-dugme" id="d-devam">{e(m['devam'])}</button></div>
<div id="d-sonuc" hidden><h2>{e(x['sure_bitti'])}</h2><p>{e(x['tam_oyun'])}</p>{indir}<button type="button" class="d-dugme" id="d-tekrar">{e(x['biraz'])}</button></div>
</div>
<button type="button" id="d-kapat" aria-label="×" hidden>×</button>
</div>
<p class="demo-tuslar">{e(x['nasil'])}{"" if kendi_dili else " " + e(x['ing'])}</p>
<div class="g-devam"><strong>{e(x['tam_oyun'])}</strong>{indir}</div>
<section><h2>{e(x['diger'])}</h2><div class="gunluk-izgara">{digerleri}</div></section>
<section>{gunluk_bolumu(dil, list(GUNLUK))}</section>
</main>
{alt(dil)}
<script src="{surumlu('demo2.js')}" defer></script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def oyna_sayfasi(dil):
    """/play/: tarayıcıda oynanabilen her şey tek sayfada."""
    n, yol, t = DN[dil]["ortak"], sayfa_yolu(dil, "play"), T[dil]
    adlar = [(deneme_metni(dil, s)["baslik"] if s != "kacakaslan" else DT[dil]["baslik"], sayfa_yolu(dil, s + "/demo")) for s in DEMOLAR]
    adlar += [(GT[dil][GUNLUK[g][2]], sayfa_yolu(dil, GUNLUK[g][1])) for g in GUNLUK]
    adlar += [(YT[dil]["w_b"], sayfa_yolu(dil, "weekly"))]
    adlar += [(NT[dil]["y_b"], sayfa_yolu(dil, "nonogram-maker"))]
    adlar += [(alistirma_adi(x, dil), sayfa_yolu(dil, ALISTIRMA[x][0])) for x in ALISTIRMA]
    adlar += [(MT[dil][b], sayfa_yolu(dil, y)) for y, b in MINI[:3]]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": n["bolum"],
          "itemListElement": [{"@type": "ListItem", "position": i, "name": a, "url": SITE + u} for i, (a, u) in enumerate(adlar, 1)]}
    sayfa = bas(dil, f"{n['play_baslik']} | {V['studyo']}", n["play_giris"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "play",
                ek_basi() + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
    sayfa += f"""<body>
{ust(dil, DILLER, "play")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(n['bolum'])}</nav>
<div class="ek-bas"><h1>{e(n['play_baslik'])}</h1><p class="giris">{e(n['play_giris'])}</p></div>
<div class="gunluk-izgara">{"".join(demo_karti(dil, s) for s in DEMOLAR)}</div>
<section>{gunluk_bolumu(dil)}</section>
<section><h2><a href="{sayfa_yolu(dil, 'practice')}">{e(AT[dil]['hepsi'])}</a></h2><p class="bolum-alt">{e(AT[dil]['hepsi_giris'])}</p>{alistirma_kartlari(dil)}</section>
<section><div class="rehber-izgara">{arac_karti(dil, "nonogram-maker", "🎨", "y")}{arac_karti(dil, "nonogram-solver", "🧮", "s")}{arac_karti(dil, "sudoku-solver", "🧮", "c")}{arac_karti(dil, "my-page", "📒", "b")}{ogretmen_karti(dil)}</div></section>
<section>{mini_bolumu(dil)}</section>
{ekle_kutusu(dil)}
{test_seridi(dil)}
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


# ---------------------------------------------------------------- Keşfet: türüne göre oyunlar, videolar, duvar kâğıtları, ana ekran, haber akışı
KONU = {"logic": ("zeka", ("casebound", "dugum", "fiber-oceans")), "quick": ("hizli", ("kacakaslan", "thunder-rods", "magnethaul")),
        "building": ("kur", ("brickwright", "griddleroad", "kokofactory", "kibbleranch", "fiber-oceans")),
        "story": ("hikaye", ("fifthchair", "inkozupi")), "animals": ("hayvan", ("kibbleranch", "kittogether", "kacakaslan"))}
OYUN = {o["slug"]: o for o in V["oyunlar"]}


def konu_cipleri(dil, secili=None):
    return '<nav class="cipler">' + "".join(
        f'<a href="{sayfa_yolu(dil, "games/" + a)}"{" aria-current=page" if a == secili else ""}>{e(KT[dil][k])}</a>' for a, (k, _) in KONU.items()) + "</nav>"


def kesfet_kartlari(dil):
    k = KT[dil]
    return "".join(f'<a class="gunluk-kart" href="{sayfa_yolu(dil, yol)}"><span class="g-resim tek" aria-hidden="true"><img src="{r}" width="104" height="104" alt="" loading="lazy"></span>'
                   f'<span><strong>{e(k[b])}</strong><small>{e(k[g])}</small></span></a>'
                   for yol, b, g, r in (("wallpapers", "d_b", "d_g", "/medya/duvar/griddleroad-phone-2.webp"), ("videos", "v_b", "v_g", "/casebound/medya/demo-kare.webp")))


def oyun_ekleri(o, dil):
    s, k, ek = o["slug"], KT[dil], []
    if video(o, dil)[0]:
        ek.append((sayfa_yolu(dil, s + "/video"), k["v_ad"].format(ad=bilgi(o, dil)["ad_kisa"])))
    if any(x["oyun"] == s for x in DUVAR):
        ek.append((f"{kok(dil)}wallpapers/#{s}", k["d_b"]))
    ek += [(sayfa_yolu(dil, "games/" + a), k[x]) for a, (x, ss) in KONU.items() if s in ss]
    return " · ".join(f'<a href="{u}">{e(a)}</a>' for u, a in ek)


def ekle_kutusu(dil):
    """site.js, tarayıcı destekliyorsa (ya da iPhone Safari'de) görünür yapar."""
    k = KT[dil]
    return (f'<div class="test-serit ekle" hidden><div><h2>{e(k["e_b"])}</h2><p>{e(k["e_g"])}</p><p class="ekle-ios" hidden>{e(k["e_ios"])}</p></div>'
            f'<button type="button" class="dugme">{e(k["e_b"])}</button></div>')


def ek_sayfa(dil, slug, baslik, giris, govde, ld=None, diller=None, goruntu=None, iz="", vurgu=None, aciklama=None, noindex=False, sinif=None):
    """Keşfet sayfalarının ortak kalıbı."""
    yol, diller = sayfa_yolu(dil, slug), diller or DILLER
    ek = ek_basi() + (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else "") + ('<meta name="robots" content="noindex">\n' if noindex else "")
    sayfa = bas(dil, f"{baslik} | {V['studyo']}", aciklama or giris, yol, goruntu or f"{SITE}/medya/paylasim-{dil}.jpg", diller, slug, ek)
    sayfa += f"""<body{f' class="{sinif}"' if sinif else ""}{f' style="--vurgu:{vurgu}"' if vurgu else ""}>
{ust(dil, diller, slug)}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {iz}{e(baslik)}</nav>
<div class="ek-bas"><h1>{e(baslik)}</h1><p class="giris">{e(giris)}</p></div>
{govde}
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def oyun_listesi_ld(dil, ad, oyunlar):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": ad, "itemListElement": [
        {"@type": "ListItem", "position": i, "name": bilgi(o, dil)["ad_kisa"], "url": SITE + sayfa_yolu(hedef_dil(o, dil), o["slug"])} for i, o in enumerate(oyunlar, 1)]}


def konu_sayfalari(dil):
    k = KT[dil]
    bolum = []
    for a, (x, ss) in KONU.items():
        oyunlar = sorted((OYUN[s] for s in ss), key=lambda o: 0 if canli(o) else 1 if inceleme(o) else 2)
        kartlar = "".join(kart(o, dil) for o in oyunlar)
        gunluk = [g for g in GUNLUK if GUNLUK[g][0] in ss]
        ek = (f'<section>{gunluk_bolumu(dil, gunluk)}</section><section><h2>{e(ET[dil]["rehberler"])}</h2>{rehber_kartlari(dil)}</section>' if gunluk else "")
        dene = [s for s in ss if s in DEMOLAR]
        if dene:
            ek = f'<section><h2>{e(DN[dil]["ortak"]["bolum"])}</h2><div class="gunluk-izgara">{"".join(demo_karti(dil, s) for s in dene)}</div></section>' + ek
        ek_sayfa(dil, "games/" + a, k[x], k[x + "_g"], f'{konu_cipleri(dil, a)}\n<div class="izgara">{kartlar}</div>{ek}', oyun_listesi_ld(dil, k[x], oyunlar),
                 iz=f'<a href="{sayfa_yolu(dil, "games")}">{e(k["k_b"])}</a> / ')
        mini = "".join(f'<a class="mini" href="{sayfa_yolu(hedef_dil(o, dil), o["slug"])}" style="--vurgu:{o["renk"]}"><img src="/{o["slug"]}/medya/ikon.png" width="56" height="56" alt="" loading="lazy">'
                       f'<span><strong>{e(bilgi(o, dil)["ad_kisa"])}</strong><small>{e(bilgi(o, dil)["tur"])}</small>{"" if canli(o) else "<em>" + e(durum_yazisi(o, dil)) + "</em>"}</span></a>' for o in oyunlar)
        bolum.append(f'<section><h2><a href="{sayfa_yolu(dil, "games/" + a)}">{e(k[x])} →</a></h2><p class="bolum-alt">{e(k[x + "_g"])}</p><div class="mini-izgara">{mini}</div></section>')
    ek_sayfa(dil, "games", k["k_b"], k["k_g"], "".join(bolum) + test_seridi(dil), oyun_listesi_ld(dil, k["k_b"], V["oyunlar"]))


VIDEOLU = [o for o in V["oyunlar"] if video(o, "en")[0]]


def video_karti(o, dil):
    b, (_, poster) = bilgi(o, dil), video(o, dil)
    return (f'<a class="v-kart" href="{sayfa_yolu(hedef_dil(o, dil), o["slug"] + "/video")}" style="--vurgu:{o["renk"]}"><span class="v-resim">{resim(poster, b["ad_kisa"], " loading=lazy")}<i aria-hidden="true">▶</i></span>'
            f'<strong>{e(b["ad_kisa"])}</strong><small>{e(b["tur"])}</small></a>')


def video_sayfalari(dil):
    k, t = KT[dil], T[dil]
    ek_sayfa(dil, "videos", k["v_b"], k["v_g"], f'<div class="v-izgara">{"".join(video_karti(o, dil) for o in VIDEOLU)}</div>',
             {"@context": "https://schema.org", "@type": "ItemList", "name": k["v_b"], "itemListElement": [
                 {"@type": "ListItem", "position": i, "url": SITE + sayfa_yolu(hedef_dil(o, dil), o["slug"] + "/video")} for i, o in enumerate(VIDEOLU, 1)]})
    for o in VIDEOLU:
        diller, s = oyun_dilleri(o), o["slug"]
        if dil not in diller:
            continue
        b, (v, poster) = bilgi(o, dil), video(o, dil)
        baslik, yol = k["v_ad"].format(ad=b["ad_kisa"]), sayfa_yolu(dil, s + "/video")
        ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": baslik, "description": b["kisa"], "thumbnailUrl": [SITE + poster], "contentUrl": SITE + v,
              "url": SITE + yol, "uploadDate": V["video_tarihi"] + "T12:00:00+03:00", "inLanguage": dil, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}}
        govde = (f'<div class="video izle{" yatay" if o.get("video_yatay") else ""}"><video src="{v}" poster="{poster}" muted loop playsinline controls preload="metadata" aria-label="{e(baslik)}"></video></div>'
                 f'<div class="eylem v-eylem" id="ana-indir">{indir_dugmesi(o, dil)}'
                 + (f'<a class="ikincil dene" href="{sayfa_yolu(dil, s + "/demo")}">{e(DN[dil]["ortak"]["dene"])}</a>' if s in DEMOLAR else "")
                 + f'<a class="ikincil" href="{sayfa_yolu(dil, s)}">{e(t["ayrinti"])} →</a></div>'
                 f'<section><h2><a href="{sayfa_yolu(dil, "videos")}">{e(k["v_hepsi"])} →</a></h2><div class="v-izgara">{"".join(video_karti(x, dil) for x in VIDEOLU if x is not o)}</div></section>')
        ek_sayfa(dil, s + "/video", baslik, b["kisa"], govde, ld, diller, paylasim(o, dil), f'<a href="{sayfa_yolu(dil, s)}">{e(b["ad_kisa"])}</a> / ', o["renk"])


def duvar_sayfasi(dil):
    k, bolum, gorsel = KT[dil], [], []
    for s in dict.fromkeys(x["oyun"] for x in DUVAR):
        o = OYUN[s]
        b, kartlar = bilgi(o, dil), []
        for x in (x for x in DUVAR if x["oyun"] == s):
            tip, u = k["d_t" if x["tip"] == "tel" else "d_m"], f'/medya/duvar/{x["ad"]}.jpg'
            ad = f'{b["ad_kisa"]} · {tip}'
            kartlar.append(f'<a class="d-kart {x["tip"]}" href="{u}" download="{x["ad"]}.jpg" data-oyun="{s}">{resim("/medya/duvar/" + x["ad"] + ".webp", ad, " loading=lazy")}'
                           f'<span><b>{e(k["d_i"])}</b> {e(tip)} · {x["boyut"][0]}×{x["boyut"][1]}</span></a>')
            gorsel.append({"@type": "ImageObject", "name": ad, "contentUrl": SITE + u, "thumbnailUrl": f'{SITE}/medya/duvar/{x["ad"]}.webp', "width": x["boyut"][0], "height": x["boyut"][1],
                           "creditText": V["studyo"], "creator": {"@type": "Organization", "name": V["studyo"]}, "copyrightNotice": V["studyo"]})
        bolum.append(f'<section id="{s}" style="--vurgu:{o["renk"]}"><h2><a href="{sayfa_yolu(hedef_dil(o, dil), s)}">{e(b["ad_kisa"])}</a></h2><div class="d-izgara">{"".join(kartlar)}</div></section>')
    ek_sayfa(dil, "wallpapers", k["d_b"], k["d_g"], "".join(bolum), {"@context": "https://schema.org", "@type": "ImageGallery", "name": k["d_b"], "url": SITE + sayfa_yolu(dil, "wallpapers"), "image": gorsel},
             goruntu=SITE + "/medya/duvar/paylasim.jpg")


def mini_karti(dil, yol, baslik, alt_, resim_):
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, yol)}"><span class="g-resim{" tek" if isinstance(resim_, str) else ""}" aria-hidden="true">'
            + (f'<img src="{resim_}" width="104" height="104" alt="" loading="lazy">' if isinstance(resim_, str) else "".join(f'<span style="background:{z}">{x}</span>' for z, x in resim_))
            + f'</span><span><strong>{e(baslik)}</strong><small>{e(alt_)}</small></span></a>')


def mini_bolumu(dil):
    m = MT[dil]
    simge = [("#b5472b", "") if o is None else ("#fffdf8", f'<img src="/{o}/medya/ikon.png" width="30" height="30" alt="" loading="lazy">')
             for o in ("casebound", None, None, None, "kittogether", None, "kokofactory", None, "casebound")]
    return (f'<h2>{e(m["mini_b"])}</h2><div class="gunluk-izgara">' + mini_karti(dil, "jigsaw", m["y_b"], m["y_g"], "/medya/kare/koko-ciftlik-k.webp")
            + mini_karti(dil, "memory", m["h_b"], m["h_g"], simge) + mini_karti(dil, "cards", m["c_b"], m["c_g"], "/medya/kare/barinak-kedi-k.webp")
            + mini_karti(dil, "badges", m["r_b"], m["r_g"], [("#f2a640", x) for x in "🔍👑🧩🔥🏅🐘🃏💌⭐"]) + "</div>")


# rozet -> (simge, nerede kazanılır)
NISAN = {"vaka": ("🔍", "casebound/daily"), "tac": ("👑", "dugum/daily"), "nono": ("🔲", "dugum/nonogram"), "seri3": ("🔥", "play"), "seri7": ("📅", "play"), "yapboz": ("🧩", "jigsaw"),
         "yapbozzor": ("🏆", "jigsaw"), "hafiza": ("🃏", "memory"), "hafizazor": ("🐘", "memory"), "deneme": ("🎮", "play"), "test": ("🧭", "quiz"), "kart": ("💌", "cards"),
         "sudoku": ("🔢", "dugum/sudoku"), "ikili": ("⚖️", "dugum/binairo"), "kopru": ("🌉", "dugum/bridges")}


def mini_sayfalari(dil):
    """Yapboz, hafıza oyunu, kart hazırlama ve rozetler: mini.js + mini.css."""
    m, sure, kopya = MT[dil], GO[dil]["ui.time"], GT[dil]["kopya"]
    oyunlar = [{"slug": o["slug"], "oyun": bilgi(o, dil)["ad_kisa"]} for o in V["oyunlar"]]

    def resimler(liste, secili=0):
        return '<div class="m-resimler" id="m-resimler">' + "".join(
            f'<button type="button" aria-pressed="{"true" if i == secili else "false"}"><img src="/medya/kare/{x["ad"]}-k.webp" width="120" height="120" alt="{e(bilgi(OYUN[x["oyun"]], dil)["ad_kisa"])}" loading="lazy"></button>' for i, x in enumerate(liste)) + "</div>"

    def resim_ayari(liste):
        return [{"ad": x["ad"], "slug": x["oyun"], "oyun": bilgi(OYUN[x["oyun"]], dil)["ad_kisa"], "url": sayfa_yolu(hedef_dil(OYUN[x["oyun"]], dil), x["oyun"])} for x in liste]

    def boylar(anahtar, sayilar, secili):
        return '<div class="m-boy" id="m-boy" role="group">' + "".join(f'<button type="button" value="{v}" aria-pressed="{"true" if v == secili else "false"}">{e(m[anahtar].format(n=n))}</button>' for v, n in sayilar) + "</div>"

    sayac = f'<dl class="m-sayac"><div><dt>{e(sure)}</dt><dd id="m-sure">0:00</dd></div><div><dt>{e(m["hamle"])}</dt><dd id="m-hamle">0</dd></div></dl>'

    def bitti(ek=""):
        return (f'<div class="m-bitti" id="m-bitti" role="status" hidden><h2>{e(m["bitti"])}</h2><p id="m-ozet"></p><p class="soluk" id="m-rekor"></p>'
                f'<div class="eylem"><button type="button" class="dugme" id="m-yeniden">{e(m["baska"] if ek else m["tekrar"])}</button><button type="button" class="ikincil" id="m-paylas">{e(m["paylas"])}</button>{ek}</div></div>')

    def sayfa(tur, yol, baslik, giris, govde, ayar, uygulama="GameApplication"):
        ayar = {"tur": tur, "dil": dil, "baslik": baslik, "sayfa": SITE + sayfa_yolu(dil, yol), "m": {**{k: m[k] for k in ("hamle", "rekor")}, "kopya": kopya}, **ayar}
        ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": baslik, "description": giris, "url": SITE + sayfa_yolu(dil, yol), "inLanguage": dil, "applicationCategory": uygulama, "operatingSystem": "Any",
              "browserRequirements": "JavaScript", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": V["studyo"], "url": SITE + "/"}} if uygulama else None
        ek_sayfa(dil, yol, baslik, giris, f'<link rel="stylesheet" href="{surumlu("mini.css")}">{govde}<script>window.MINI={json.dumps(ayar, ensure_ascii=False)}</script><script src="{surumlu("mini.js")}" defer></script>',
                 ld, goruntu=SITE + "/medya/kare/paylasim.jpg")

    yap = [x for x in KARE if x["yapboz"]]
    sayfa("yapboz", "jigsaw", m["y_b"], m["y_g"],
          f'<div class="m-duzen"><div class="m-ust"><strong id="m-bugun"></strong>{sayac}</div>{boylar("parca", ((3, 9), (5, 25), (7, 49)), 5)}'
          f'<div class="m-alan"><div class="yapboz" id="m-tahta"></div><img class="m-tam" id="m-tam" alt="" hidden></div>'
          f'<div class="m-arac"><button type="button" id="m-bak" aria-pressed="false">{e(m["bak"])}</button><button type="button" id="m-tekrar">{e(m["kar"])}</button></div>'
          + bitti('<a class="ikincil" id="m-oyun" href="/"></a>') + f'<p class="soluk" id="m-durum" role="status"></p><p class="m-ipucu">{e(m["y_nasil"])}</p></div><section><h2>{e(m["sec"])}</h2>{resimler(yap, -1)}</section><section>{mini_bolumu(dil)}</section>',
          {"resimler": resim_ayari(yap)})
    mini = "".join(f'<a class="mini" href="{sayfa_yolu(hedef_dil(o, dil), o["slug"])}" style="--vurgu:{o["renk"]}"><img src="/{o["slug"]}/medya/ikon.png" width="56" height="56" alt="" loading="lazy">'
                   f'<span><strong>{e(bilgi(o, dil)["ad_kisa"])}</strong><small>{e(bilgi(o, dil)["tur"])}</small></span></a>' for o in V["oyunlar"])
    sayfa("hafiza", "memory", m["h_b"], m["h_g"],
          f'<div class="m-duzen"><div class="m-ust">{boylar("cift", ((6, 6), (8, 8), (12, 12)), 8)}{sayac}</div><div class="hafiza c8" id="m-tahta"></div>'
          f'<div class="m-arac"><button type="button" id="m-tekrar">{e(m["tekrar"])}</button></div>{bitti()}<p class="soluk" id="m-durum" role="status"></p></div>'
          f'<section><h2>{e(T[dil]["oyunlar"])}</h2><div class="mini-izgara">{mini}</div></section><section>{mini_bolumu(dil)}</section>', {"oyunlar": oyunlar})
    # Sevimli resimler önde; ilk kart barınaktaki uyuyan kedi.
    kartlik = sorted(KARE, key=lambda x: (x["ad"] not in ("barinak-kedi", "kitto-kedi", "griddle-senlik", "barinak-ev", "griddle-gece", "koko-sef"), x["ad"] != "barinak-kedi"))
    sayfa("kart", "cards", m["c_b"], m["c_g"],
          f'<div class="k-duzen"><div class="k-on"><canvas id="k-tuval" width="1080" height="1350" role="img"></canvas></div><div class="k-ic"><div><h2>{e(m["sec"])}</h2>{resimler(kartlik)}</div>'
          f'<div><h2>{e(m["c_yazi"])}</h2><div class="m-boy" id="k-yazilar">{"".join(f"<button type=button>{e(x)}</button>" for x in m["yazilar"])}</div></div>'
          f'<div><h2><label for="k-not">{e(m["c_not"])}</label></h2><textarea id="k-not" rows="3" maxlength="140"></textarea></div>'
          f'<div class="eylem"><button type="button" class="dugme" id="k-indir">{e(m["c_indir"])}</button><button type="button" class="ikincil" id="k-paylas" hidden>{e(m["paylas"])}</button></div><p class="m-ipucu">{e(m["c_gizli"])}</p></div></div><section>{mini_bolumu(dil)}</section>',
          {"resimler": resim_ayari(kartlik), "yazilar": m["yazilar"], "imza": SITE.split("//")[1]}, uygulama="DesignApplication")
    nisanlar = "".join(f'<a class="nisan" id="n-{k}" href="{sayfa_yolu(dil, yol)}"><i aria-hidden="true">{simge}</i><span><strong>{e(m["nisan"][k][0])}</strong><small>{e(m["nisan"][k][1])}</small><em></em></span></a>' for k, (simge, yol) in NISAN.items())
    sayfa("rozet", "badges", m["r_b"], m["r_g"], f'<div class="r-durum"><span id="r-sayi">0 / {len(NISAN)}</span><i><b id="r-cubuk"></b></i></div><div class="nisanlar">{nisanlar}</div><p class="m-ipucu" style="margin-top:20px">{e(m["r_gizli"])}</p><section>{mini_bolumu(dil)}</section>', {}, uygulama=None)


def bildirge(dil):
    """Ana ekrana eklenince açılan küçük uygulama: Oyna sayfasından başlar."""
    yaz(kok(dil).lstrip("/") + "manifest.webmanifest", json.dumps({
        "id": f"/?dil={dil}", "name": V["studyo"], "short_name": V["studyo"], "description": DN[dil]["ortak"]["play_giris"], "lang": dil, "dir": "ltr",
        "start_url": sayfa_yolu(dil, "play") + "?utm_source=ana-ekran&utm_medium=uygulama", "scope": "/", "display": "standalone",
        "background_color": "#fbf6ea", "theme_color": "#b5472b", "categories": ["games", "entertainment"],
        "icons": [{"src": "/medya/uygulama-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/medya/logo.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "/medya/uygulama-dolu-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
        "shortcuts": [{"name": GT[dil][GUNLUK[g][2]], "url": sayfa_yolu(dil, GUNLUK[g][1])} for g in GUNLUK]}, ensure_ascii=False, indent=1))


def haber_akisi(dil, surumler):
    """RSS: oyunların sürüm yenilikleri, en yeni 30."""
    from email.utils import format_datetime
    from datetime import datetime, timezone
    hepsi = sorted(((x["tarih"], s, v, x["not"]) for s, m in surumler.items() for v, x in m.items()), key=lambda x: x[:3], reverse=True)[:30]
    oge = []
    for tarih, s, v, notlar in hepsi:
        o, d = OYUN[s], dil if dil in notlar else "en" if "en" in notlar else next(iter(notlar))
        an = format_datetime(datetime.fromisoformat(tarih).replace(hour=9, tzinfo=timezone.utc))
        oge.append(f'<item><title>{e(bilgi(o, dil)["ad_kisa"])} {e(v)}</title><link>{SITE}{sayfa_yolu(hedef_dil(o, dil), s)}</link><guid isPermaLink="false">{s}-{e(v)}-{dil}</guid>'
                   f'<pubDate>{an}</pubDate><description>{e(surum_notu_html(notlar[d]))}</description></item>')
    adres = f"{SITE}{kok(dil)}feed.xml"
    yaz(kok(dil).lstrip("/") + "feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>
<title>{e(V['studyo'])} · {e(ET[dil]['haberler'])}</title><link>{SITE}{sayfa_yolu(dil, "news")}</link><description>{e(ET[dil]['haberler_alt'])}</description><language>{dil}</language>
<atom:link href="{adres}" rel="self" type="application/rss+xml"/>
{chr(10).join(oge)}
</channel></rss>
""")


# ---------------------------------------------------------------- Yazdırılabilir bulmacalar ve başka sitelere gömme
_ACIK = ["#f6ead2", "#e3efda", "#dfe9f4", "#f6e0d8", "#ebe3f5", "#f4efcf"]  # yazıcı mürekkebini yormayan oda renkleri
_TACRENK = dict(zip("012345678", ["#ead3c4", "#f1ebbb", "#e7ecdf", "#e1f9f2", "#d5e6e6", "#d8d5f6", "#e5d2ea", "#f9e1f9", "#f3c8d5"]))


def nono_svg(p, cozum=False):
    n, k = p["n"], 30
    kare = [p["s"][r * n:r * n + n] for r in range(n)]
    grup = lambda x: [len(g) for g in x.split("0") if g]
    sat, sut = [grup(x) for x in kare], [grup("".join(x[c] for x in kare)) for c in range(n)]
    x0, y0 = 8 + 21 * max(map(len, sat)), 4 + 17 * max(map(len, sut))
    p_ = [f'<svg viewBox="0 0 {x0 + n * k + 2} {y0 + n * k + 2}" aria-hidden="true">']
    for r in range(n):
        p_ += [f'<text x="{x0 - 15 - 21 * i}" y="{y0 + r * k + 21}" font-size="16" font-weight="700" text-anchor="middle">{v}</text>' for i, v in enumerate(reversed(sat[r]))]
        p_ += [f'<text x="{x0 + r * k + 15}" y="{y0 - 6 - 17 * i}" font-size="16" font-weight="700" text-anchor="middle">{v}</text>' for i, v in enumerate(reversed(sut[r]))]
        if cozum:
            p_ += [f'<rect x="{x0 + c * k}" y="{y0 + r * k}" width="{k}" height="{k}" fill="#555"/>' for c in range(n) if kare[r][c] == "1"]
    for i in range(n + 1):
        w = 2.6 if i % 5 == 0 and n % 5 == 0 or i in (0, n) else 0.9
        p_.append(f'<path d="M{x0 + i * k} {y0}v{n * k}M{x0} {y0 + i * k}h{n * k}" stroke="#241f1b" stroke-width="{w}"/>')
    return "".join(p_) + "</svg>"


def tac_svg(p, cozum=False):
    n = p["n"]
    return tahta_svg([p["b"][r * n:r * n + n] for r in range(n)], _TACRENK, {"ABCDEFGHI"[c % n] + str(c // n + 1): "tac" for c in p["c"]} if cozum else None, etiket=False)


def vaka_svg(p, t, cozum=False):
    n, k = p["n"], 80
    s = [f'<svg viewBox="0 0 {n * k + 4} {n * k + 4}" aria-hidden="true"><g transform="translate(2,2)">']
    s += [f'<rect x="{i % n * k}" y="{i // n * k}" width="{k}" height="{k}" fill="{_ACIK[o % 6]}" stroke="#241f1b" stroke-opacity=".4"/>' for i, o in enumerate(p["oda"])]
    for ad, r, c, w, h, durulur, donuk in [] if cozum else p["esya"]:
        g, y, x_, y_ = w * k - 12, h * k - 12, c * k + w * k / 2, r * k + h * k / 2
        if donuk:
            g, y = y, g
        s.append(f'<image href="/casebound/medya/baski/{p["t"]}-{ad}.webp" x="{x_ - g / 2}" y="{y_ - y / 2}" width="{g}" height="{y}"' + (f' transform="rotate(90 {x_} {y_})"' if donuk else "") + "/>")
    for i, o in enumerate(p["oda"]):
        x, y = i % n * k, i // n * k
        if i % n < n - 1 and p["oda"][i + 1] != o:
            s.append(f'<path d="M{x + k} {y - 2}v{k + 4}" stroke="#241f1b" stroke-width="4"/>')
        if i // n < n - 1 and p["oda"][i + n] != o:
            s.append(f'<path d="M{x - 2} {y + k}h{k + 4}" stroke="#241f1b" stroke-width="4"/>')
    s.append(f'<rect width="{n * k}" height="{n * k}" fill="none" stroke="#241f1b" stroke-width="4"/>')
    if cozum:
        for kisi, i in enumerate(p["cozum"]):
            ad = t["isim"][kisi]
            boy = min(18, 118 / max(len(ad), 1) if ad.isascii() or ord(ad[0]) < 0x2e80 else 76 / len(ad))
            s.append(f'<rect x="{i % n * k + 2}" y="{i // n * k + 26}" width="{k - 4}" height="28" rx="6" fill="{"#c2362c" if kisi == p["katil"] else "#241f1b"}"/>'
                     f'<text x="{i % n * k + k / 2}" y="{i // n * k + 40 + boy * .36}" font-size="{boy:.1f}" font-weight="700" text-anchor="middle" fill="#fff">{e(ad)}</text>')
    else:
        dolu = {(r + a) * n + c + b for _, r, c, w, h, *_ in p["esya"] for a in range(h) for b in range(w)}
        for o, ad in enumerate(t["oda"]):  # oda adı: okunur boyda sığan, mümkünse eşyasız aralıkta
            en, aday = sum(1 if ord(x) < 0x2e80 else 1.8 for x in ad) * .56, []
            for i in (i for i, x in enumerate(p["oda"]) if x == o):
                for u in range(1, n - i % n + 1):
                    if p["oda"][i + u - 1] != o:
                        break
                    boy = min(13, (u * k - 10) / en)
                    aday.append((boy >= 9.5, not any(j in dolu for j in range(i, i + u)), boy, -i))
            *_, boy, i = max(aday)
            i = -i
            s.append(f'<text x="{i % n * k + 6}" y="{i // n * k + 15}" font-size="{boy:.1f}" font-weight="700" fill="#241f1b" stroke="#fff" stroke-width="3" paint-order="stroke">{e(ad)}</text>')
    return "".join(s) + "</g></svg>"


def yazdir_kagitlari(tur, dil):
    """A4 ve Letter'a sığan kâğıtlar: önce bulmacalar, son kâğıtta çözümler."""
    g, u, o = GT[dil], GO[dil], next(x for x in V["oyunlar"] if x["slug"] == GUNLUK[tur][0])
    kural = next(RT[dil][r]["bolumler"][0]["liste"] for r in REHBER if REHBER[r][1] == tur and "liste" in RT[dil][r]["bolumler"][0])
    kural = "<ul class=\"kurallar\">" + "".join(f"<li>{e(k)}</li>" for k in kural) + "</ul>"
    no = lambda i: e(g["yz_no"].replace("{n}", str(i + 1)))
    kagit = []
    if tur == "vaka":
        for i, p in enumerate(YZ["vaka"]):
            t = YZ["metin"][dil][i]
            kisi = "".join(f'<li><img src="/casebound/medya/baski/{k}.webp" width="44" height="44" alt=""><b>{e(t["isim"][j])}</b>{"<small>" + e(u["ui.victim"]) + "</small>" if j == p["kurban"] else ""}</li>' for j, k in enumerate(p["kisi"]))
            ipucu = "".join(f"<li>{e(x)}</li>" for x in t["ipucu"])
            kagit.append((f'{no(i)}: {e(t["ad"])}', f'<div class="k-vaka">{vaka_svg(p, t)}<ul class="k-kisi">{kisi}</ul></div><h3>{e(u["ui.clues"])}</h3><ol class="k-ipucu">{ipucu}</ol><p class="k-katil">{e(u["ui.killer"])}: <i></i></p>' + (kural if i == 0 else "")))
        coz = "".join(f'<figure>{vaka_svg(p, YZ["metin"][dil][i], True)}<figcaption>{i + 1}. {e(YZ["metin"][dil][i]["son"])}</figcaption></figure>' for i, p in enumerate(YZ["vaka"]))
        sinif = "k3"
    else:
        ciz = {"tac": tac_svg, "nono": nono_svg, "kopru": kopru_svg}.get(tur) or (lambda p, c=False: rakam_svg(p, tur, c))
        gruplar = [(0, 4), (4, 8), (8, 9), (9, 10)] if tur == "nono" else [(i, i + 4) for i in range(0, len(YZ[tur]), 4)]
        for a, b in gruplar:
            kagit.append((e(g["yz_" + tur]), (kural if a == 0 else "") + f'<div class="k-izgara {"tek" if b - a == 1 else "k2"}">' + "".join(f"<figure><figcaption>{no(i)}</figcaption>{ciz(YZ[tur][i])}</figure>" for i in range(a, b)) + "</div>"))
        coz = "".join(f"<figure><figcaption>{i + 1}</figcaption>{ciz(p, True)}</figure>" for i, p in enumerate(YZ[tur]))
        sinif = "k4"
    kagit.append((e(g["cozumler"]), f'<div class="k-izgara {sinif}">{coz}</div>'))
    return kagit_sar(kagit, o, dil)


def kagit_sar(kagit, o, dil):
    g = GT[dil]
    qr = segno.make(f"{SITE}/{o['slug']}/i/yazdir/", error="m").svg_inline(scale=1, border=0, omitsize=True)
    ad = bilgi(o, dil)["ad_kisa"]
    return "".join(f'<section class="kagit"><header><h2>{b}</h2><span>{i + 1}/{len(kagit)}</span></header>{ic}'
                   f'<footer><img src="/{o["slug"]}/medya/ikon.png" width="40" height="40" alt=""><span><b>{e(ad)}</b> · brick-bloom.github.io<br>{e(g["qr_daha"])}</span>{qr}</footer></section>' for i, (b, ic) in enumerate(kagit))


def pdf_yolu(tur, dil):
    return f"/pdf/{GUNLUK[tur][5].split('/')[1]}-{dil}.pdf"


def yazdir_kartlari(dil, turler=None):
    g = GT[dil]
    return '<div class="rehber-izgara">' + "".join(
        f'<a class="rehber-kart" href="{sayfa_yolu(dil, GUNLUK[x][5])}"><strong>{e(g["yz_" + x])}</strong><small>{e(g["yz_" + x + "_a"])}</small><em>{e(g["yazdir_dugme"])} · PDF →</em></a>' for x in turler or BASILI) + "</div>"


def yazdir_karti(dil):
    g = GT[dil]
    kagit = "".join(f'<span style="background:{"#241f1b" if x == "1" else "#fff"}"></span>' for x in "010111010")
    return (f'<a class="gunluk-kart" href="{sayfa_yolu(dil, "print")}"><span class="g-resim" aria-hidden="true">{kagit}</span>'
            f'<span><strong>{e(g["yazdir_baslik"])}</strong><small>{e(g["yazdir_alt"])}</small><em>{e(g["yazdir_dugme"])} · PDF →</em></span></a>')


def yazdir_basi():
    return f'<link rel="stylesheet" href="{surumlu("yazdir.css")}">\n'


def yazdir_listesi(dil):
    g, yol = GT[dil], sayfa_yolu(dil, "print")
    sayfa = bas(dil, f"{g['yazdir_baslik']} | {V['studyo']}", g["yazdir_alt"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "print", ek_basi())
    sayfa += f"""<body>
{ust(dil, DILLER, "print")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(g['yazdir_baslik'])}</nav>
<div class="ek-bas"><h1>{e(g['yazdir_baslik'])}</h1><p class="giris">{e(g['yazdir_alt'])}</p></div>
<section>{yazdir_kartlari(dil)}<div class="rehber-izgara" style="margin-top:16px">{ogretmen_karti(dil)}</div></section>
<section>{gunluk_bolumu(dil, list(GUNLUK))}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def yazdir_sayfasi(tur, dil):
    slug = GUNLUK[tur][5]
    g, yol = GT[dil], sayfa_yolu(dil, slug)
    o = next(x for x in V["oyunlar"] if x["slug"] == GUNLUK[tur][0])
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": g["yazdir_baslik"], "item": SITE + sayfa_yolu(dil, "print")},
        {"@type": "ListItem", "position": 2, "name": g["yz_" + tur], "item": SITE + yol}]}
    pdf = pdf_yolu(tur, dil)
    ek = ek_basi() + yazdir_basi() + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    olay = f"if(window.gtag)gtag('event','%s',{{bulmaca:'{tur}',transport_type:'beacon'}})"
    sayfa = bas(dil, f"{g['yz_' + tur]} | {V['studyo']}", g["yz_" + tur + "_a"], yol, paylasim(o, dil), DILLER, slug, ek)
    sayfa += f"""<body class="yazdirma" style="--vurgu:{o['renk']}">
{ust(dil, DILLER, slug)}
<main class="kap oyun">
<nav class="iz"><a href="{sayfa_yolu(dil, 'print')}">{e(g['yazdir_baslik'])}</a> / {e(g['yz_' + tur])}</nav>
<div class="ek-bas"><h1>{e(g['yz_' + tur])}</h1><p class="giris">{e(g['yz_' + tur + '_a'])}</p>
<p class="yazdir-dugmeler"><a class="dugme" href="{pdf}" download onclick="{olay % 'pdf_indir'}">{e(g['pdf'])}</a><button type="button" class="dugme ikinci" onclick="{olay % 'yazdir'};print()">{e(g['yazdir_dugme'])}</button></p></div>
<div class="kagitlar">{yazdir_kagitlari(tur, dil)}</div>
<div class="yazi-cagri"><img class="ikon" src="/{o['slug']}/medya/ikon.png" width="56" height="56" alt=""><strong>{e(g[GUNLUK[tur][4]])}</strong>{kaynakli_indir(o, dil, "yazdir")}</div>
<section class="yazdir-son">{gunluk_bolumu(dil, [tur])}</section>
<section class="yazdir-son"><h2>{e(g['yazdir_baslik'])}</h2>{yazdir_kartlari(dil, [x for x in BASILI if x != tur])}</section>
</main>
{alt(dil)}
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


GOMME = {"vaka": ("murder-mystery", 1420), "tac": ("crown", 920), "nono": ("nonogram", 920), "sudoku": ("sudoku", 1040), "ikili": ("binairo", 920), "kopru": ("bridges", 920)}  # adres, çerçeve yüksekliği


def gomme_cercevesi(tur, dil):
    """Başka sitelerin iframe ile gösterdiği sade sayfa. Ölçüm yok: ziyaretçi bizim izin çubuğumuzu görmüyor."""
    slug = GUNLUK[tur][0]
    o, g, u = next(x for x in V["oyunlar"] if x["slug"] == slug), GT[dil], GO[dil]
    ayar, ad = gunluk_ayari(tur, dil)
    ayar["gomulu"] = True
    yol = sayfa_yolu(dil, "embed/" + GOMME[tur][0])
    kural = gunluk_kurallari(tur, g) or [u[k] for k in ("tut.1", "tut.7", "tut.2", "tut.3")]
    indir = kaynakli_indir(o, dil, "embed").replace("<a ", '<a target="_blank" rel="noopener" ', 1)
    yaz(yol.lstrip("/") + "index.html", f"""<!doctype html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(g[GUNLUK[tur][2]])} | {e(V['studyo'])}</title>
<link rel="canonical" href="{SITE}{sayfa_yolu(dil, GUNLUK[tur][1])}">
<link rel="stylesheet" href="/site.css">
<link rel="stylesheet" href="{surumlu('gunluk.css')}">
<script>window.GUNLUK={json.dumps(ayar, ensure_ascii=False)}</script>
</head>
<body class="gomulu">
<div class="g-kutu">
<div class="g-durum"><span id="b-ad">{e(ad)}</span><span id="b-no"></span><span id="b-seri" hidden></span><span id="b-sure">0:00</span></div>
<div id="bulmaca"><noscript>JavaScript</noscript></div>
<div class="b-sonuc" id="b-sonuc" tabindex="-1" hidden></div>
<details class="g-nasil"><summary>{e(u['ui.tutorial'])}</summary><ul>{"".join(f"<li>{e(k)}</li>" for k in kural)}</ul></details>
<div class="g-imza"><a href="{SITE}{sayfa_yolu(dil, GUNLUK[tur][1])}?utm_source=embed&amp;utm_medium={tur}" target="_blank" rel="noopener">{e(g['embed_sitede'])}</a>{indir}</div>
</div>
<div class="b-bildirim" id="b-bildirim" role="status" aria-live="polite"></div>
<script src="{surumlu('gunluk.js')}" defer></script>
</body>
</html>
""")


def gomme_sayfasi(dil):
    g, yol = GT[dil], sayfa_yolu(dil, "embed")
    kutu = []
    for tur, (ad, boy) in GOMME.items():
        bas_ = g[GUNLUK[tur][2]]
        kod = (f'<iframe src="{SITE}{sayfa_yolu(dil, "embed/" + ad)}" title="{e(bas_)}" width="100%" height="{boy}" style="border:0;max-width:600px" loading="lazy" allow="clipboard-write; web-share"></iframe>\n'
               f'<p><a href="{SITE}{sayfa_yolu(dil, GUNLUK[tur][1])}">Brick Bloom</a></p>')
        kutu.append(f'<section class="gomme"><h2>{e(bas_)}</h2><textarea readonly rows="5" aria-label="{e(bas_)}" onclick="this.select()">{e(kod)}</textarea>'
                    f'<p><button type="button" class="dugme gomme-kopya" data-tur="{tur}" data-tamam="✓ {e(g["kopya"])}">{e(g["embed_kopyala"])}</button></p></section>')
    sayfa = bas(dil, f"{g['embed_baslik']} | {V['studyo']}", g["embed_alt"], yol, f"{SITE}/medya/paylasim-{dil}.jpg", DILLER, "embed", ek_basi() + yazdir_basi())
    sayfa += f"""<body>
{ust(dil, DILLER, "embed")}
<main class="kap oyun">
<nav class="iz"><a href="{kok(dil)}">{e(V['studyo'])}</a> / {e(g['embed_baslik'])}</nav>
<div class="ek-bas"><h1>{e(g['embed_baslik'])}</h1><p class="giris">{e(g['embed_alt'])}</p><p>{e(g['embed_dil'])} {e(g['embed_kosul'])}</p></div>
<div class="gomme-izgara"><div>{"".join(kutu)}</div>
<iframe src="{sayfa_yolu(dil, 'embed/crown')}" title="{e(g['tac_baslik'])}" height="{GOMME['tac'][1]}" loading="lazy" allow="clipboard-write; web-share"></iframe></div>
</main>
{alt(dil)}
<script>document.querySelectorAll(".gomme-kopya").forEach(function(b){{var eski=b.textContent;b.onclick=function(){{var a=b.closest("section").querySelector("textarea");a.select();
(navigator.clipboard?navigator.clipboard.writeText(a.value):Promise.reject()).catch(function(){{document.execCommand("copy")}}).then(function(){{b.textContent=b.dataset.tamam;setTimeout(function(){{b.textContent=eski}},2200)}});
if(window.gtag)gtag("event","embed_kopya",{{bulmaca:b.dataset.tur}})}}}})</script>
</body>
</html>
"""
    yaz(yol.lstrip("/") + "index.html", sayfa)


def diger_oyunlar(o, dil):
    kartlar = []
    for x in V["oyunlar"]:
        if x["slug"] == o["slug"]:
            continue
        b = bilgi(x, dil)
        md = f' lang="{b["dil"]}"' if b["dil"] != dil else ""
        yk = "" if canli(x) else "<em>" + e(durum_yazisi(x, dil)) + "</em>"
        kartlar.append(f'<a class="mini" href="{sayfa_yolu(hedef_dil(x, dil), x["slug"])}" style="--vurgu:{x["renk"]}">'
                       f'<img src="/{x["slug"]}/medya/ikon.png" width="56" height="56" alt="" loading="lazy">'
                       f'<span><strong{md}>{e(b["ad_kisa"])}</strong><small{md}>{e(b["tur"])}</small>'
                       f'{yk}</span></a>')
    return f'<section class="belir"><h2>{e(T[dil]["diger"])}</h2><div class="mini-izgara">{"".join(kartlar)}</div></section>'



def yonlendirme(o, kaynak):
    play = play_url(o, kaynak) if o.get("play_yayinda") else None
    hedef = play if kaynak.split("-")[0] == "play" else magaza_url(o, kaynak)
    magaza = "Google Play" if hedef == play else "App Store"
    android = f'if(/Android/i.test(navigator.userAgent))h={json.dumps(play)};' if play and hedef != play else ""  # basılı QR ve sosyal bağlantılar tek kalır
    yaz(f"{o['slug']}/i/{kaynak}/index.html", f"""<!doctype html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(o['ad'])} · {magaza}</title>
<noscript><meta http-equiv="refresh" content="0; url={e(hedef)}"></noscript>
{olcum()}<script>(function(){{var h={json.dumps(hedef)},g=0;{android}function git(){{if(!g){{g=1;location.replace(h)}}}}
if(window.gtag){{gtag("event","magaza_yonlendirme",{{oyun:{json.dumps(o['slug'])},kaynak:{json.dumps(kaynak)},transport_type:"beacon",event_callback:git}})}}
setTimeout(git,{900 if GA else 0})}})();</script>
<style>body{{font:17px -apple-system,system-ui,sans-serif;display:grid;place-items:center;min-height:90vh;margin:0;text-align:center}}a{{color:#b5472b}}</style>
</head><body><p><a href="{e(hedef)}">{magaza} →</a></p></body></html>
""")


def qr_uret(o):
    d = os.path.join(KOK, o["slug"], "medya", "qr")
    os.makedirs(d, exist_ok=True)
    for dil in DILLER:
        k = kaynak_kodu("qr", dil)
        segno.make(f"{SITE}/{o['slug']}/i/{k}/", error="m").save(os.path.join(d, f"{k}.svg"), scale=4, border=2, dark="#1d1a17", light="#ffffff")
    # Afiş/kartvizit için ayrı kaynak: basılı QR'dan gelenler sitedekinden ayrı sayılır.
    segno.make(f"{SITE}/{o['slug']}/i/baski/", error="m").save(os.path.join(KOK, o["slug"], "medya", "qr-baski.svg"), scale=10, border=4)


def onceki_sayfalar():
    harita = os.path.join(KOK, "sitemap.xml")
    if not os.path.exists(harita):
        return
    for yol, tarih in re.findall(r"<loc>" + re.escape(SITE) + r"([^<]*)</loc><lastmod>([^<]+)<", open(harita, encoding="utf-8").read()):
        dosya = os.path.join(KOK, yol.lstrip("/"), "index.html")
        if os.path.exists(dosya):
            ONCEKI[yol] = (open(dosya, encoding="utf-8").read(), tarih)


def degisme_tarihi(yol):
    icerik, tarih = ONCEKI.get(yol, (None, BUGUN))
    return tarih if open(os.path.join(KOK, yol.lstrip("/"), "index.html"), encoding="utf-8").read() == icerik else BUGUN


def sitemap():
    satir = []

    def url(yol, diller, slug=None):
        alt_ = "".join(f'<xhtml:link rel="alternate" hreflang="{d}" href="{SITE}{sayfa_yolu(d, slug)}"/>' for d in diller)
        satir.append(f"  <url><loc>{SITE}{yol}</loc><lastmod>{degisme_tarihi(yol)}</lastmod>{alt_}</url>")

    for d in DILLER:
        url(kok(d), DILLER)
        url(sayfa_yolu(d, "basin"), DILLER, "basin")
        for slug in [x[1] for x in GUNLUK.values()] + ["print", "embed"] + [GUNLUK[x][5] for x in BASILI]:
            url(sayfa_yolu(d, slug), DILLER, slug)
        for slug in [s + "/demo" for s in DEMOLAR] + ["play", "practice", "weekly", "sudoku-solver", "nonogram-maker", "nonogram-solver", "teachers"] + [x[0] for x in ALISTIRMA.values()] + ["guides", "news", "quiz", "games", "videos", "wallpapers", "legal"] + [y for y, _ in MINI] + ["games/" + k for k in KONU] + ["guides/" + r for r in REHBER]:
            url(sayfa_yolu(d, slug), DILLER, slug)
    for o in V["oyunlar"]:
        ds = oyun_dilleri(o)
        for d in ds:
            url(sayfa_yolu(d, o["slug"]), ds, o["slug"])
            if o in VIDEOLU:
                url(sayfa_yolu(d, o["slug"] + "/video"), ds, o["slug"] + "/video")
        for a in ("support", "privacy", "terms"):
            if os.path.exists(os.path.join(KOK, o["slug"], a, "index.html")):
                satir.append(f"  <url><loc>{SITE}/{o['slug']}/{a}/</loc></url>")
    for slug in V.get("yalniz_hukuk_sayfalari", []):  # henüz yayında olmayan oyunların elle/özel üretilen sayfaları
        for a in ("support", "privacy"):
            if os.path.exists(os.path.join(KOK, slug, a, "index.html")):
                satir.append(f"  <url><loc>{SITE}/{slug}/{a}/</loc></url>")
    yaz("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(satir) + "\n</urlset>\n")


def baglanti_listesi():
    m = ["# İzlenebilir indirme bağlantıları", "",
         "Bu dosya `araclar/olustur.py` ile üretilir; elle düzenleme.", "",
         "Her bağlantı App Store'a `ct=<oyun>-<kaynak>` kampanya etiketiyle gider. Sonuçlar: "
         "**App Store Connect → Uygulama Analizi → Edinme → Kampanyalar** (Apple yalnız yeterli sayıya ulaşınca gösterir).", "",
         "Sitedeki düğme ve QR'lar dile göre ayrı sayılır: Türkçe sayfalar `site` / `qr`, diğerleri `site-<dil>` / `qr-<dil>` (ör. `casebound-site-de`).",
         "Yeni kaynak eklemek için `veri/oyunlar.json` içindeki `kaynaklar`'a satır ekleyip betiği yeniden çalıştır.", ""]
    for o in V["oyunlar"]:
        if not canli(o):
            m += [f"## {o['ad']}", "", "App Store incelemesinde; açılınca bağlantılar kendiliğinden üretilir." if inceleme(o) else "Henüz yayında değil; App Store kimliği eklenince bağlantılar üretilir.", ""]
            continue
        m += [f"## {o['ad']}", "", f"Diller: {', '.join(oyun_dilleri(o))}", "", "| Kaynak | Bağlantı | Kampanya (ct) |", "|---|---|---|"]
        for k, ad in V["kaynaklar"].items():
            m.append(f"| {ad} | {SITE}/{o['slug']}/i/{k}/ | `{o['slug']}-{k}` |")
        m += ["", f"Basılı QR: `{o['slug']}/medya/qr-baski.svg` (`{o['slug']}-baski`)", ""]
    yaz("BAGLANTILAR.md", "\n".join(m))


def temizle():
    for d in ("play", "practice", "weekly", "sudoku-solver", "nonogram-maker", "nonogram-solver", "teachers", "my-page", "guides", "news", "quiz", "print", "embed", "games", "videos", "wallpapers", "legal", *(y for y, _ in MINI), *(os.path.join("dugum", x) for x in ("nonogram", "sudoku", "binairo", "bridges"))):
        if os.path.isdir(os.path.join(KOK, d)):
            shutil.rmtree(os.path.join(KOK, d))
    for d in DILLER:
        if d != "tr" and os.path.isdir(os.path.join(KOK, d)):
            shutil.rmtree(os.path.join(KOK, d))
    for o in V["oyunlar"]:
        for alt_ in ("i", os.path.join("medya", "qr")):
            p = os.path.join(KOK, o["slug"], alt_)
            if os.path.isdir(p):
                shutil.rmtree(p)
        eski = os.path.join(KOK, o["slug"], "medya", "qr.svg")
        if os.path.exists(eski):
            os.remove(eski)


def main():
    onceki_sayfalar()
    temizle()
    for o in V["oyunlar"]:
        if o.get("play_yayinda"):
            for dil in DILLER:
                yonlendirme(o, kaynak_kodu("play", dil))
        if canli(o):
            for k in kaynaklar(o):
                yonlendirme(o, k)
            if o["slug"] in GUNLUK_ILK:
                for k in ("gunluk", "yazdir", "embed", "alistirma", "haftalik", "nonogram"):
                    yonlendirme(o, k)
            if o["slug"] in DEMOLAR:
                yonlendirme(o, "demo")
            if o["slug"] in {x[0] for x in REHBER.values()}:
                yonlendirme(o, "rehber")
            if o["slug"] in TEST_OYUN:
                yonlendirme(o, "test")
            qr_uret(o)
        for dil in oyun_dilleri(o):
            oyun_sayfasi(o, dil)
    surumler = surumleri_biriktir()
    for dil in DILLER:
        ana_sayfa(dil)
        rehber_listesi(dil)
        alistirma_listesi(dil)
        for x in ALISTIRMA:
            alistirma_sayfasi(x, dil)
        haftalik_sayfasi(dil)
        benim_sayfam(dil)
        cozucu_sayfasi(dil)
        nonogram_sayfalari(dil)
        ogretmen_sayfasi(dil)
        for r in REHBER:
            rehber_sayfasi(r, dil)
        haber_sayfasi(dil, surumler)
        test_sayfasi(dil)
        for s in CERCEVELI:
            demo2_sayfasi(dil, s)
        oyna_sayfasi(dil)
        konu_sayfalari(dil)
        hukuk_listesi(dil)
        video_sayfalari(dil)
        duvar_sayfasi(dil)
        mini_sayfalari(dil)
        bildirge(dil)
        haber_akisi(dil, surumler)
        basin_sayfasi(dil)
        for tur in GUNLUK:
            gunluk_sayfasi(tur, dil)
            gomme_cercevesi(tur, dil)
            if tur in BASILI:
                yazdir_sayfasi(tur, dil)
        yazdir_listesi(dil)
        gomme_sayfasi(dil)
        demo_sayfasi(dil)
    sitemap()
    baglanti_listesi()
    sayi = sum(len(oyun_dilleri(o)) for o in V["oyunlar"])
    print(f"tamam: {len(DILLER)} dilde ana sayfa, {sayi} oyun sayfası")


if __name__ == "__main__":
    main()
