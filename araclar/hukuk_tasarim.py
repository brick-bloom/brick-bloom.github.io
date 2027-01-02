#!/usr/bin/env python3
"""Gizlilik, destek ve kullanım şartları sayfalarını sitenin tasarımına giydirir (<oyun>/privacy|support|terms/index.html).

Metne dokunmaz: her dilin <section id="<dil>"> gövdesi olduğu gibi kalır, yalnız çevresi (başlık, sekmeler, dil menüsü, altlık)
yeniden kurulur. Adresler ve çapalar (#en, #pt-BR ...) değişmez; mağazalar ve oyunlar bunlara bağlı.
Dil seçimi, içindekiler ve destek akordeonu hukuk.js'te; betik çalışmazsa bütün diller alt alta görünür. Görünüm hukuk.css'te.
İki kez çalıştırılırsa bir şey değişmez. *_hukuk.py betikleri sayfayı yazdıktan sonra uygula() ile bunu kendileri çağırır.
Elle düzenlenen sayfadan sonra: python3 araclar/hukuk_tasarim.py
"""
import glob, html, json, os, re, sys
import baglanti_cumlesi

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
oku = lambda *p: json.load(open(os.path.join(KOK, *p), encoding="utf-8"))
V, T = oku("veri", "oyunlar.json"), oku("veri", "arayuz.json")
DN, ET = oku("veri", "deneme.json"), oku("veri", "ekler.json")
SITE = V["site"].rstrip("/")
OYUN = {o["slug"]: o for o in V["oyunlar"]}
e = lambda s: html.escape(s or "", quote=True)
ISARET = "<!-- hukuk-tasarim -->"
TURLER = ("support", "privacy", "terms")
# dil: (içindekiler, kullanım şartları)
EK = {
    "tr": ("İçindekiler", "Kullanım Şartları"), "en": ("Contents", "Terms of Use"), "de": ("Inhalt", "Nutzungsbedingungen"),
    "fr": ("Sommaire", "Conditions d'utilisation"), "es": ("Contenido", "Términos de uso"), "it": ("Indice", "Termini d'uso"),
    "pt": ("Conteúdo", "Termos de Uso"), "ja": ("目次", "利用規約"), "ko": ("목차", "이용약관"), "zh": ("目录", "使用条款"),
    "ru": ("Содержание", "Условия использования"), "pl": ("Spis treści", "Warunki korzystania"), "nl": ("Inhoud", "Gebruiksvoorwaarden"),
    "id": ("Daftar isi", "Ketentuan Penggunaan"), "vi": ("Mục lục", "Điều khoản sử dụng"),
}
HANT = {"dil_adi": "繁體中文", "destek": "支援", "gizlilik": "隱私權政策", "ic": "目錄", "terms": "使用條款"}
HI = {"dil_adi": "हिन्दी", "destek": "सहायता", "gizlilik": "प्राइवेसी पॉलिसी", "ic": "विषय सूची", "terms": "उपयोग की शर्तें"}  # sitenin kendisi Hintçe değil


def yazi(kod):
    """Bölüm kimliği (tr, pt-BR, zh-Hant ...) için arayüz yazıları."""
    if kod == "zh-Hant":
        return HANT
    if kod == "hi":
        return HI
    d = kod.split("-")[0]
    return {"dil_adi": T[d]["dil_adi"], "destek": T[d]["destek"], "gizlilik": T[d]["gizlilik"], "ic": EK[d][0], "terms": EK[d][1]}


def sosyal_html(ad=""):
    """Sosyal hesap simgeleri (medya/simge.svg); sitenin bütün altlıklarında aynı."""
    bag = "".join(f'<a href="{e(u)}" rel="me noopener" target="_blank" aria-label="{e(a)}" title="{e(a)}"><svg aria-hidden="true"><use href="/medya/simge.svg#{a.lower()}"/></svg></a>'
                  for a, u in V["sosyal"].items())
    ad = f' role="group" aria-label="{e(ad)}"' if ad else ""
    return f'<div class="sosyal"{ad}>{bag}</div>'


def altlik(kod):
    """Bir dilin altlık bağlantıları. Sitede olmayan diller (Hintçe, Geleneksel Çince) en yakın dile gider."""
    d = kod.split("-")[0]
    d = d if d in T else "en"
    k = "/" if d == "tr" else f"/{d}/"
    bag = ((k + "#oyunlar", T[d]["oyunlar"]), (k + "play/", DN[d]["ortak"]["bolum"]), (k + "guides/", ET[d]["rehberler"]), (k + "news/", ET[d]["haberler"]),
           (k + "basin/", T[d]["basin"]), (k + "legal/", f"{T[d]['destek']} · {T[d]['gizlilik']}"))
    kisa = f' data-kisa="{e(DN[d]["ortak"]["menu"])}"'  # üst menüdeki kısa adı
    return (f'<nav class="alt-dil" data-alt="{kod}" lang="{d}">' + "".join(f'<a href="{y}"{kisa if i == 1 else ""}>{e(ad)}</a>' for i, (y, ad) in enumerate(bag))
            + f'<a class="alt-yukari" href="#" onclick="scrollTo(0,0);return false">{e(T[d]["yukari"])} ↑</a></nav>')


def bolumler(s):
    """[(kimlik, bölümün HTML'i)]; bölüme alınmamış baştaki Türkçe metni <section id="tr"> içine alır."""
    govde = re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1)
    ilk = re.search(r"<section\b", govde)
    bas = govde[:ilk.start()] if ilk else govde
    sonuc = []
    if ISARET not in s:
        if "</nav>" in bas:
            bas = bas.split("</nav>", 1)[1]
        bas = re.sub(r"</?main>", "", bas).strip()
        if "<h1" in bas:
            sonuc.append(("tr", f'<section id="tr" lang="tr">\n{bas}\n</section>'))
        elif bas:
            raise SystemExit("beklenmeyen içerik: " + bas[:200])
    for m in re.finditer(r"<section\b([^>]*)>.*?</section>", govde, re.S):
        sonuc.append((re.search(r'id="([^"]+)"', m.group(1)).group(1), m.group(0)))
    return sonuc


def oyun_adi(bolum, slug):
    h1 = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", bolum, re.S).group(1)))
    for ayrac in (" — ", ": "):
        if ayrac in h1:
            return h1.split(ayrac)[0]
    return OYUN[slug]["ad"] if slug in OYUN else h1


def giydir(s, slug, tur):
    bl = bolumler(s)
    var = [t for t in TURLER if os.path.exists(os.path.join(KOK, slug, t, "index.html"))]
    ikon = os.path.exists(os.path.join(KOK, slug, "medya", "ikon.png"))
    bas = s[:s.find("<body")]
    baslik = re.search(r"<title>.*?</title>", bas, re.S).group(0)
    aciklama = re.search(r'<meta name="description"[^>]*>', bas)
    parca = []
    for kod, b in bl:
        y, d = yazi(kod), kod.split("-")[0]
        ad = oyun_adi(b, slug)
        yol = next((p for p in (f"/{slug}/" if d == "tr" else f"/{d}/{slug}/", f"/en/{slug}/", f"/{slug}/")
                    if os.path.exists(os.path.join(KOK, p.strip("/"), "index.html"))), None)
        kapak = (f'<img src="/{slug}/medya/ikon.png" alt="" width="64" height="64">' if ikon
                 else f'<span class="h-harf" aria-hidden="true">{e(ad[:1])}</span>')
        kapak += f"<strong>{e(ad)}</strong>"
        kapak = f'<a class="h-oyun" href="{yol}">{kapak}</a>' if yol else f'<span class="h-oyun">{kapak}</span>'
        ad_tur = {"support": y["destek"], "privacy": y["gizlilik"], "terms": y["terms"]}
        sekme = "".join(f'<a href="/{slug}/{t}/#{kod}"{" aria-current=page" if t == tur else ""}>{e(ad_tur[t])}</a>' for t in var)
        parca.append(f'<div class="h-dil" data-dil="{kod}" data-ic="{e(y["ic"])}">\n<div class="h-bas">{kapak}<nav class="h-sekme">{sekme}</nav></div>\n{b}\n</div>')
    menu = "".join(f'<li><a href="#{k}" lang="{k}">{e(yazi(k)["dil_adi"])}</a></li>' for k, _ in bl)
    renk = OYUN.get(slug, {}).get("renk", "#b5472b")
    dil = re.search(r'<html lang="([^"]+)"', bas).group(1)
    return f"""<!doctype html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{baslik}
{aciklama.group(0) + chr(10) if aciklama else ""}<link rel="canonical" href="{SITE}/{slug}/{tur}/">
{f'<link rel="icon" href="/{slug}/medya/ikon.png">' + chr(10) if ikon else ""}<link rel="stylesheet" href="/site.css">
<link rel="stylesheet" href="/hukuk.css">
<script src="/hukuk.js"></script>
</head>
<body class="hukuk h-{tur}" style="--vurgu:{renk}">
{ISARET}
<header class="ust"><div class="kap">
<a class="marka" href="/"><span class="logo" aria-hidden="true"></span>{e(V["studyo"])}</a>
<nav><a class="h-git" href="/#oyunlar" hidden></a><a class="h-git" href="/play/" hidden></a><details class="dil"><summary aria-label="Language"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="1.8"/></svg><span class="h-kod">{len(bl)}</span></summary><ul>{menu}</ul></details></nav>
</div></header>
<main class="kap">
{chr(10).join(parca)}
</main>
<footer class="alt"><div class="kap">
<div class="alt-ust"><a class="marka" href="/"><span class="logo" aria-hidden="true"></span>{e(V["studyo"])}</a>{sosyal_html()}</div>
{chr(10).join(altlik(k) for k, _ in bl)}
</div></footer>
</body>
</html>
"""


def uygula(yol):
    """Bir sayfayı giydirir; değiştiyse True döner."""
    slug, tur = os.path.relpath(os.path.abspath(yol), KOK).split(os.sep)[:2]
    eski = open(yol, encoding="utf-8").read()
    yeni = giydir(baglanti_cumlesi.ekle(eski, slug) if tur == "privacy" else eski, slug, tur)
    if yeni != eski:
        open(yol, "w", encoding="utf-8").write(yeni)
    return yeni != eski


if __name__ == "__main__":
    for tur in TURLER:
        for yol in sorted(glob.glob(os.path.join(KOK, "*", tur, "index.html"))):
            print("değişti" if uygula(yol) else "aynı   ", os.path.relpath(yol, KOK))
