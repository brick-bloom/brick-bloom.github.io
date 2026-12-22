#!/usr/bin/env python3
"""Yazdırılabilir sayfaların verisi: veri/yazdir.json. Küçük baskı görselleri: casebound/medya/baski.
python3 yazdir_hazirla.py <Program.cs yazdir çıktısı> <casebound deposu>"""
import json, os, sys
from PIL import Image

veri, depo = sys.argv[1], os.path.expanduser(sys.argv[2])
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SANAT, HEDEF = os.path.join(depo, "Unity/Assets/Resources/Art"), os.path.join(KOK, "casebound/medya/baski")
oku = lambda *y: json.load(open(os.path.join(veri, *y), encoding="utf-8"))


def al(kaynak, hedef, boy):
    yol = os.path.join(HEDEF, hedef)
    if not os.path.exists(yol):
        im = Image.open(os.path.join(SANAT, kaynak)).convert("RGBA")
        im.thumbnail((boy, boy), Image.LANCZOS)
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        im = im.quantize(48, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).convert("RGBA")  # az renk: PDF küçülür
        im.save(yol, "WEBP", lossless=True, method=6)


vaka = oku("0.json")
for p in vaka:
    for x in p["esya"]:
        al(f"{p['t']}/{x[0]}.png", f"{p['t']}-{x[0]}.webp", 128 * max(x[3], x[4]))
    for k in p["kisi"]:
        al(f"portraits/{k}.png", f"{k}.webp", 96)
diller = sorted(d for d in os.listdir(veri) if os.path.isdir(os.path.join(veri, d)))
json.dump({"tac": oku("tac.json"), "nono": oku("nono.json"), "vaka": vaka, "metin": {d: oku(d, "0.json") for d in diller}},
          open(os.path.join(KOK, "veri/yazdir.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
