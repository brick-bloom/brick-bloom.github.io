#!/usr/bin/env python3
"""1200x630 paylaşım (Open Graph) görsellerini üretir. macOS yazı tipleri ve Pillow gerekir.

Kullanım:  pip install pillow  &&  python3 araclar/paylasim_gorseli.py [oyun ...]   (oyun verilmezse hepsi)
Çıktı: oyunun her dili için <oyun>/medya/paylasim-<dil>.jpg, düello için paylasim-duello.jpg,\nher dil için medya/paylasim-<dil>.jpg ve medya/logo.png
"""
import glob, os, sys, unicodedata
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import olustur as O  # veri ve metinler tek yerden

KOK, V, T = O.KOK, O.V, O.T
W, H = 1200, 630
SF = "/System/Library/Fonts/"


def hiragino(w):
    for f in glob.glob(SF + "*.ttc"):
        n = unicodedata.normalize("NFC", os.path.basename(f))
        if n == f"ヒラギノ角ゴシック W{w}.ttc":
            return f


# dil grubu -> kalınlık -> (dosya, indeks)
YAZI = {
    "latin": {"heavy": (SF + "Avenir Next.ttc", 8), "bold": (SF + "Avenir Next.ttc", 0), "demi": (SF + "Avenir Next.ttc", 2), "medium": (SF + "Avenir Next.ttc", 5)},
    "helv": {"heavy": (SF + "HelveticaNeue.ttc", 1), "bold": (SF + "HelveticaNeue.ttc", 1), "demi": (SF + "HelveticaNeue.ttc", 10), "medium": (SF + "HelveticaNeue.ttc", 0)},
    "ja": {"heavy": (hiragino(8), 0), "bold": (hiragino(6), 0), "demi": (hiragino(6), 0), "medium": (hiragino(4), 0)},
    "zh": {"heavy": (SF + "Hiragino Sans GB.ttc", 2), "bold": (SF + "Hiragino Sans GB.ttc", 2), "demi": (SF + "Hiragino Sans GB.ttc", 2), "medium": (SF + "Hiragino Sans GB.ttc", 0)},
    "ko": {"heavy": (SF + "AppleSDGothicNeo.ttc", 6), "bold": (SF + "AppleSDGothicNeo.ttc", 6), "demi": (SF + "AppleSDGothicNeo.ttc", 4), "medium": (SF + "AppleSDGothicNeo.ttc", 2)},
}
GRUP = {"ru": "helv", "vi": "helv", "ja": "ja", "zh": "zh", "ko": "ko"}
DIL = "en"


def F(boy, kalin, dil=None):
    dosya, i = YAZI[GRUP.get(dil or DIL, "latin")][kalin]
    return ImageFont.truetype(dosya, boy, index=i)


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def karistir(a, b, t):
    return tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))


def zemin(renk):
    koyu = (21, 18, 15)
    vurgu = hex2rgb(renk)
    im = Image.new("RGB", (W, H), koyu)
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=karistir(koyu, vurgu, 0.10 + 0.22 * y / H))
    parilti = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(parilti).ellipse((700, -220, 1400, 480), fill=karistir(koyu, vurgu, 0.75))
    parilti = parilti.filter(ImageFilter.GaussianBlur(140))
    return Image.blend(im, Image.composite(parilti, im, parilti.convert("L")), 0.55)


def yuvarlak(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255)
    im = im.convert("RGBA")
    im.putalpha(m)
    return im


def golgeli_yapistir(taban, im, xy, r=28, golge=30):
    im = yuvarlak(im, r)
    g = Image.new("RGBA", (im.size[0] + golge * 4, im.size[1] + golge * 4), (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle((golge * 2, golge * 2 + 14, golge * 2 + im.size[0], golge * 2 + 14 + im.size[1]), r, fill=(0, 0, 0, 150))
    g = g.filter(ImageFilter.GaussianBlur(golge))
    taban.alpha_composite(g, (xy[0] - golge * 2, xy[1] - golge * 2))
    taban.alpha_composite(im, xy)


def sar(d, metin, font, gen, satir_max):
    bitisik = DIL in ("ja", "zh")  # Japonca/Çince: harf harf sar
    metin = " ".join(metin.split())
    kelimeler, satirlar, s = (list(metin) if bitisik else metin.split()), [], ""
    for k in kelimeler:
        t = (s + k) if bitisik else (s + " " + k).strip()
        if d.textlength(t, font=font) <= gen:
            s = t
        else:
            satirlar.append(s)
            s = k
    satirlar.append(s)
    if len(satirlar) > satir_max:
        satirlar = satirlar[:satir_max]
        satirlar[-1] = satirlar[-1].rstrip(",.:;") + "…"
    return satirlar


def hap(d, xy, metin, font, zemin_renk, yazi_renk):
    x, y = xy
    g = d.textlength(metin, font=font)
    d.rounded_rectangle((x, y, x + g + 36, y + 46), 23, fill=zemin_renk)
    d.text((x + 18, y + 23), metin, font=font, fill=yazi_renk, anchor="lm")


def oyun_gorseli(o, dil, duello=False):
    global DIL
    DIL = dil
    s = o["slug"]
    medya = os.path.join(KOK, s, "medya")
    b = O.bilgi(o, dil)
    DIL = b["dil"]  # metin İngilizceye düştüyse yazı tipi de ona göre
    taban = zemin(o["renk"]).convert("RGBA")
    d = ImageDraw.Draw(taban)
    ekran = [os.path.join(KOK, u.lstrip("/")) for u in b["ekranlar"]]
    if o.get("ekran_yatay"):
        im = Image.open(ekran[0]).convert("RGB")
        im = im.resize((560, round(560 * im.height / im.width)), Image.LANCZOS)
        golgeli_yapistir(taban, im, (600, H - im.height - 70), 22)
        sag_sinir = 600
    else:
        secim = ekran[1:3][::-1] if len(ekran) > 2 else ekran[:2]
        for (x, y), f in zip([(890, 60), (690, 110)], secim):
            im = Image.open(f).convert("RGB")
            im = im.resize((250, round(250 * im.height / im.width)), Image.LANCZOS)
            golgeli_yapistir(taban, im, (x, y), 26)
        sag_sinir = 670

    ikon = Image.open(os.path.join(medya, "ikon.png")).convert("RGB").resize((132, 132), Image.LANCZOS)
    golgeli_yapistir(taban, ikon, (64, 64), 30, 18)
    d = ImageDraw.Draw(taban)
    gen = sag_sinir - 64 - 40
    ad = b["ad_kisa"]
    boy = 74
    while d.textlength(ad, font=F(boy, "heavy")) > gen and boy > 40:
        boy -= 2
    d.text((64, 232), ad, font=F(boy, "heavy"), fill=(255, 250, 242))
    vurgu = karistir(hex2rgb(o["renk"]), (255, 255, 255), 0.35)
    d.text((64, 232 + boy + 14), (b["tur"].replace("i", "İ") if DIL == "tr" else b["tur"]).upper(), font=F(24, "demi"), fill=vurgu)

    if duello:
        metin = "A friend challenged you. Can you beat them?"
    else:
        metin = b["kisa"]
    y = 232 + boy + 58
    for satir in sar(d, metin, F(31, "medium"), gen, 3):
        d.text((64, y), satir, font=F(31, "medium"), fill=(236, 228, 216))
        y += 43

    durum = ("iOS · Android" if o.get("play") else "iOS") if O.inceleme(o) else T[dil]["canli" if O.canli(o) else "yakinda"]  # incelemedeki oyun açılınca görsel eskimesin
    hap(d, (64, H - 64 - 46), durum, F(22, "bold", dil), (255, 250, 242), (30, 26, 22))
    marka_x = 64 + d.textlength(durum, font=F(22, "bold", dil)) + 36 + 20
    d.text((marka_x, H - 64 - 23), V["studyo"], font=F(22, "demi", "en"), fill=(205, 196, 184), anchor="lm")
    ad_dosya = "paylasim-duello.jpg" if duello else f"paylasim-{dil}.jpg"
    taban.convert("RGB").save(os.path.join(medya, ad_dosya), "JPEG", quality=86, optimize=True, progressive=True)


def ana_gorsel(dil):
    global DIL
    DIL = dil
    taban = zemin("#b5472b").convert("RGBA")
    d = ImageDraw.Draw(taban)
    baslik, alt = T[dil]["baslik"], T[dil]["ust_yazi"]
    d.text((64, 64), V["studyo"].upper(), font=F(26, "bold", "en"), fill=(242, 166, 64))
    for i, s in enumerate(baslik):
        d.text((64, 112 + i * 76), s, font=F(64, "heavy"), fill=(255, 250, 242))
    d.text((64, 282), alt, font=F(30, "medium"), fill=(225, 216, 204))
    oyunlar = V["oyunlar"]
    sutun = -(-len(oyunlar) // 2)  # iki sıra
    ara = 28
    boyut = min(104, (W - 128 - (sutun - 1) * ara) // sutun)
    for i, o in enumerate(oyunlar):
        ikon = Image.open(os.path.join(KOK, o["slug"], "medya", "ikon.png")).convert("RGB").resize((boyut, boyut), Image.LANCZOS)
        golgeli_yapistir(taban, ikon, (64 + i % sutun * (boyut + ara), 352 + i // sutun * (boyut + ara)), 24, 14)
    os.makedirs(os.path.join(KOK, "medya"), exist_ok=True)
    taban.convert("RGB").save(os.path.join(KOK, "medya", f"paylasim-{dil}.jpg"), "JPEG", quality=86, optimize=True, progressive=True)


def logo():
    im = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 511, 511), 150, fill=(181, 71, 43))
    d.ellipse((250, 60, 450, 260), fill=(242, 166, 64))
    os.makedirs(os.path.join(KOK, "medya"), exist_ok=True)
    im.save(os.path.join(KOK, "medya", "logo.png"), optimize=True)


if __name__ == "__main__":
    for o in V["oyunlar"]:
        if sys.argv[1:] and o["slug"] not in sys.argv[1:]:
            continue
        for f in glob.glob(os.path.join(KOK, o["slug"], "medya", "paylasim-*.jpg")):
            os.remove(f)
        for dil in O.oyun_dilleri(o):
            oyun_gorseli(o, dil)
        if os.path.isdir(os.path.join(KOK, o["slug"], "d")):
            oyun_gorseli(o, "en", duello=True)
    for dil in T:
        ana_gorsel(dil)
    logo()
    print("tamam")
