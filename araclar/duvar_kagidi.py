#!/usr/bin/env python3
"""Duvar kâğıtları: oyun depolarındaki yazısız çizimlerden telefon (1080x2340) ve bilgisayar (16:9) görselleri.

Çalıştır: python3 araclar/duvar_kagidi.py   (oyun depoları ~/Projeler altında olmalı; yalnız okunur)
Çıktı: medya/duvar/*.jpg, küçük önizleme *.webp ve veri/duvar.json. Sayfayı olustur.py üretir.
"""
import json, os
from PIL import Image, ImageFilter, ImageOps

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.expanduser("~/Projeler/")
TEL, MASA = (1080, 2340), (1920, 1080)
# (oyun, tip, kaynak, yatay merkez 0-1, dikey merkez 0-1, tuval büyütme: None | "ayna" | "kenar", tuvaldeki dikey yer 0-1)
L = [
    ("casebound", "tel", "murdoku/art/gamecenter/games/daily.jpg", .315, .5, None, 0),
    ("casebound", "tel", "murdoku/art/store/event_winter26/event_details.jpg", .5, .5, None, 0),
    ("casebound", "masa", "murdoku/art/store/event_winter26/event_card.jpg", .5, .5, None, 0),
    ("dugum", "tel", "bulmaca/store-studio/bulmivo/2026-12-v113/gc-activities/bulmivo-daily.png", .5, .5, "ayna250", .56),
    ("dugum", "masa", "bulmaca/store-studio/bulmivo/2026-12-v113/gc-activities/bulmivo-event.png", .5, .5, None, 0),
    ("kacakaslan", "tel", "Aslan/store-studio/runaway-lion/1.2/event/winter_festival_3840x2160.png", .45, .5, None, 0),
    ("kacakaslan", "masa", "Aslan/store-studio/runaway-lion/1.2/event/winter_festival_3840x2160.png", .5, .5, None, 0),
    ("brickwright", "tel", "usta/docs/store/apple/events/noel-details-1080x1920.jpg", .5, .5, None, 0),
    ("brickwright", "masa", "usta/docs/store/apple/events/yilbasi-card-3840x2160.jpg", .5, .5, None, 0),
    ("fifthchair", "tel", "fifthChair/art/approved/final/bg/bg_street_night_lamp.png", .27, .5, None, 0),
    ("fifthchair", "masa", "fifthChair/art/approved/final/bg/bg_street_night_lamp.png", .5, .5, None, 0),
    ("fifthchair", "masa", "fifthChair/art/approved/final/bg/bg_old_school_yard_night.png", .5, .5, None, 0),
    ("griddleroad", "tel", "griddle/Unity/Assets/Resources/Art/title.png", .5, .5, "ayna", 1),
    ("griddleroad", "tel", "griddle/store/promo/event_winter_detail.png", .5, .5, None, 0),
    ("griddleroad", "masa", "griddle/art/_raw/scenes/bg_festival.png", .5, .35, None, 0),
    ("griddleroad", "masa", "griddle/art/_raw/coast/sea_main.png", .5, .4, None, 0),
    ("griddleroad", "masa", "griddle/art/_raw/bayou/by_main.png", .5, .4, None, 0),
    ("griddleroad", "masa", "griddle/store/promo/event_winter_card.png", .5, .5, None, 0),
    ("kokofactory", "tel", "coco-factory/tool/map_art/src/map_north.jpg", .56, .5, None, 0),
    ("kokofactory", "masa", "coco-factory/assets/images/kf/map_bg.png", .5, .5, None, 0),
    ("kokofactory", "masa", "coco-factory/tool/store/art/kapak.jpg", .5, .5, None, 0),
    ("kibbleranch", "tel", "barinak/art/promoted/shift.png", .5, .5, "kenar", .62),
    ("kibbleranch", "tel", "barinak/art/promoted/noads.png", .5, .5, "kenar", .62),
    ("magnethaul", "tel", "magnetHaul/art/approved/app_icon_c3.png", .5, .5, "kenar", .62),
    ("magnethaul", "masa", "magnetHaul/art/approved/app_icon_c2.png", .5, .5, "kenar", .5),
    ("kittogether", "tel", "kittogether/art/store/events/valentine_detail_1080x1920.png", .5, .5, None, 0),
    ("kittogether", "masa", "kittogether/art/store/events/valentine_card_3840x2160.png", .5, .5, None, 0),
    ("inkozupi", "tel", "comics/assets/comics/id-e4/cover.jpg", .55, .5, None, 0),
    ("inkozupi", "tel", "comics/assets/comics/gece-yikamasi-e1-v1/cover.jpg", .4, .5, None, 0),
]


def buyut(im, oran, yontem, yer):
    """Görseli kırpmadan hedef orana tamamlar: ayna yansıması ya da kenar renginin yumuşak devamı."""
    g, y = im.size
    if g / y > oran:  # yükseklik eksik
        toplam = round(g / oran) - y
        ust = round(toplam * yer)
        alt = toplam - ust
        t = Image.new("RGB", (g, y + toplam))
        if yontem.startswith("ayna"):
            serit = int(yontem[4:] or 10 ** 6)  # aynaN: yalnız kenardaki N pikseli yansıta yansıta çoğalt (ortadaki nesne tekrarlanmasın)
            for ek, ustte in ((ust, 1), (alt, 0)):
                k, sira = 0, 1
                while k < ek:
                    n = min(serit, ek - k, y)
                    if serit < y:
                        s = im.crop((0, 0, g, serit))  # üst kenar gölgesizdir, altta da o kullanılır
                    else:
                        s = im.crop((0, 0, g, n) if ustte else (0, y - n, g, y))
                    s = ImageOps.flip(s) if sira % 2 else s
                    t.paste(s, (0, ust - k - s.height) if ustte else (0, ust + y + k))
                    k, sira = k + s.height, sira + 1
        else:
            for ek, k, yy in ((ust, (0, 0, g, 6), 0), (alt, (0, y - 6, g, y), ust + y)):
                if ek:
                    t.paste(im.crop(k).resize((2, 1), Image.BOX).resize((9, 1), Image.BICUBIC).resize((g, ek), Image.BICUBIC), (0, yy))
        t.paste(im, (0, ust))
        if yontem == "kenar":  # birleşme çizgisini yumuşat
            for yy in (ust, ust + y):
                kutu = (0, max(0, yy - 90), g, min(t.height, yy + 90))
                bant = t.crop(kutu)
                maske = Image.new("L", bant.size, 0)
                for i in range(bant.height):
                    maske.paste(round(255 * (1 - abs(i - bant.height / 2) / (bant.height / 2))), (0, i, g, i + 1))
                t.paste(Image.composite(bant.filter(ImageFilter.GaussianBlur(40)), bant, maske), kutu[:2])
        return t
    return buyut(im.rotate(90, expand=True), 1 / oran, yontem, yer).rotate(-90, expand=True)


def main():
    cikti = os.path.join(KOK, "medya", "duvar")
    os.makedirs(cikti, exist_ok=True)
    liste, sayac = [], {}
    for slug, tip, kaynak, mx, my, yontem, yer in L:
        im = Image.open(P + kaynak)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            z = Image.new("RGBA", im.size, "#0b1020")
            im = Image.alpha_composite(z, im)
        im = im.convert("RGB")
        hedef = TEL if tip == "tel" else MASA
        if tip == "masa" and im.width >= 2560:
            hedef = (2560, 1440)
        if slug == "dugum" and tip == "tel":  # tahta bütünüyle görünsün
            g = 1900
            im = im.crop(((im.width - g) // 2, 0, (im.width + g) // 2, im.height))
        if yontem:
            im = buyut(im, hedef[0] / hedef[1], yontem, yer)
        im = ImageOps.fit(im, hedef, Image.LANCZOS, centering=(mx, my))
        sayac[(slug, tip)] = n = sayac.get((slug, tip), 0) + 1
        ad = f"{slug}-{'phone' if tip == 'tel' else 'desktop'}-{n}"
        im.save(os.path.join(cikti, ad + ".jpg"), quality=88, optimize=True, progressive=True)
        k = im.copy()
        k.thumbnail((360, 780) if tip == "tel" else (640, 360), Image.LANCZOS)
        k.save(os.path.join(cikti, ad + ".webp"), quality=80, method=6)
        liste.append({"oyun": slug, "tip": tip, "ad": ad, "boyut": list(hedef)})
    json.dump(liste, open(os.path.join(KOK, "veri", "duvar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(liste), "duvar kâğıdı")


if __name__ == "__main__":
    main()
