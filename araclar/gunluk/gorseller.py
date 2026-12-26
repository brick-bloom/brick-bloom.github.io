#!/usr/bin/env python3
"""Günlük vakaların kullandığı mekân, eşya ve portre görsellerini Casebound'dan küçültüp siteye alır,
oda renklerini (oyundaki BoardView.RoomTint) vaka verisine ekler.  python3 gorseller.py <veri klasörü> <casebound deposu> [hedef klasör]
Hedef verilmezse günlük vakalar (casebound/daily/veri) yazılır; ör. casebound/practice/veri. Var olan görsellere dokunulmaz."""
import glob, json, os, re, shutil, sys
from PIL import Image

veri, depo = sys.argv[1], os.path.expanduser(sys.argv[2])
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SANAT = os.path.join(depo, "Unity/Assets/Resources/Art")
HEDEF = os.path.join(KOK, "casebound/medya/vaka")
kod = open(os.path.join(depo, "Unity/Assets/Casebound/Game/BoardView.cs"), encoding="utf-8").read()
TON = {ad: renk for renk, adlar in re.findall(r"Set\(Pal\.Hex\(0x([0-9A-F]{6})\),([^)]*)\)", kod) for ad in re.findall(r'"(\w+)"', adlar)}
YEDEK = ["E8D3B0", "C9DDBF", "BFD3E6", "E7C3B4", "D6C8E8", "EADFA8", "B8DDD6", "E8C6D3"]
HEDEF_VERI = sys.argv[3] if len(sys.argv) > 3 else "casebound/daily/veri"
yapilan, tonsuz = {}, set()


def al(kaynak, hedef, boy, kalite):
    if hedef in yapilan or os.path.exists(os.path.join(HEDEF, hedef)):
        return
    im = Image.open(os.path.join(SANAT, kaynak)).convert("RGBA")
    im.thumbnail((boy, boy), Image.LANCZOS)
    if im.getextrema()[3][0] == 255:
        im = im.convert("RGB")
    yol = os.path.join(HEDEF, hedef)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    im.save(yol, "WEBP", quality=kalite, method=6)
    yapilan[hedef] = os.path.getsize(yol)


for f in glob.glob(os.path.join(veri, "[0-9]*.json")):
    v = json.load(open(f, encoding="utf-8"))
    if isinstance(v, dict) and "oda" not in v:
        continue  # haftalık klasördeki vaka olmayan bulmacalar
    for p in v if isinstance(v, list) else [v]:
        renk = []
        for i, o in enumerate(p["odalar"]):
            if o not in TON:
                tonsuz.add(o)
            h = TON.get(o, YEDEK[i % 8])
            k = 0.62 * (1, 0.9, 1.1)[i % 3]
            renk.append("#" + "".join("%02x" % round(int(h[j:j + 2], 16) * k) for j in (0, 2, 4)))
            if os.path.exists(os.path.join(SANAT, p["t"], f"floor_{o}.png")):
                al(f"{p['t']}/floor_{o}.png", f"{p['t']}/floor_{o}.webp", 256, 80)
            else:
                print("zemin yok", p["t"], o)
        p["renk"] = renk
        for e in p["esya"]:
            al(f"{p['t']}/{e[0]}.png", f"{p['t']}/{e[0]}.webp", 448, 84)
        for k in p["kisi"]:
            al(f"portraits/{k}.png", f"portre/{k}.webp", 256, 82)
    json.dump(v, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
hedef = os.path.join(KOK, HEDEF_VERI)
shutil.rmtree(hedef, ignore_errors=True)
shutil.copytree(veri, hedef, ignore=shutil.ignore_patterns("arayuz.json"))
if os.path.exists(os.path.join(veri, "arayuz.json")):
    shutil.copy(os.path.join(veri, "arayuz.json"), os.path.join(KOK, "veri/gunluk-arayuz.json"))
print(len(yapilan), "görsel,", sum(yapilan.values()) // 1024, "KB; tonsuz oda:", sorted(tonsuz))
