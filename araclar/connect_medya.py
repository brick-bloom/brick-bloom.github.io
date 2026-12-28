#!/usr/bin/env python3
"""App Store Connect'teki en yeni sürümün (taslak ya da incelemede olabilir) ekran görüntülerini ve önizleme
videolarını dil dil siteye alır: <oyun>/medya/<dil>/ekran-N.webp, <oyun>/medya/oynanis-<dil>.mp4 ve .jpg

Kullanım:  python3 araclar/connect_medya.py <oyun> [<oyun> ...] [--bak | --ekran | --video]
  --bak    hiçbir şey yazmaz; mağazadaki kare ve video sayısını, sitedekiyle farkını gösterir
Yalnız okur (GET). Kimlik bu depoda durmaz; ajanlar deposundaki duo_durum.py okur (pyjwt, pillow, ffmpeg gerekir).
Ardından: paylasim_gorseli.py <oyun> ve olustur.py. Oyun mağazada açılınca kareleri günlük iş (magaza_verisi.py) izler.
"""
import io, json, os, re, subprocess, sys, tempfile, time, urllib.request
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageStat

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.environ.get("ASC_ARAC", os.path.expanduser("~/Projeler/ajanlar/duo-denetcisi/scripts")))
import duo_durum as asc

V = json.load(open(os.path.join(KOK, "veri", "oyunlar.json"), encoding="utf-8"))
YEREL = {"tr": "tr", "en-US": "en", "de-DE": "de", "fr-FR": "fr", "es-ES": "es", "it": "it", "pt-BR": "pt", "ja": "ja", "ko": "ko",
         "zh-Hans": "zh", "ru": "ru", "pl": "pl", "nl-NL": "nl", "id": "id", "vi": "vi"}
GECICI = tempfile.mkdtemp(prefix="connect-medya-")
BAK, EKRAN, VIDEO = "--bak" in sys.argv, "--video" not in sys.argv, "--ekran" not in sys.argv


def al(u):
    for i in range(4):
        try:
            return urllib.request.urlopen(u, timeout=40).read()
        except OSError:
            if i == 3:
                raise
            time.sleep(2 + 3 * i)


def sure(yol):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", yol], capture_output=True, text=True).stdout.strip() or 0)


def kaynak_video(url, hedef):
    """Yayın listesinden siteye yetecek en küçük boyun tek parça mp4'ünü indirir, saniyesini döndürür."""
    boylar = [(min(map(int, re.search(r"RESOLUTION=(\d+)x(\d+)", x).groups())), int(re.search(r"BANDWIDTH=(\d+)", x).group(1)), u)
              for x, u in re.findall(r"#EXT-X-STREAM-INF:([^\n]+)\n(\S+)", al(url).decode())]
    alt = urljoin(url, min((x for x in boylar if x[0] >= 480), default=max(boylar))[2])
    liste = al(alt).decode()
    dosyalar = set(re.findall(r"^(?!#)(\S+)$", liste, re.M))
    assert len(dosyalar) == 1, f"beklenmeyen yayın listesi: {len(dosyalar)} dosya"
    with open(hedef, "wb") as f:
        f.write(al(urljoin(alt, dosyalar.pop())))
    return sum(float(x) for x in re.findall(r"#EXTINF:([\d.]+)", liste))


def fark(a, b):
    a, b = (x.convert("RGB").resize((64, 64)) for x in (a, b))
    return round(sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3, 1)


def sirali(d):
    return sorted((f for f in os.listdir(d) if f.startswith("ekran-")), key=lambda f: int(re.search(r"\d+", f).group())) if os.path.isdir(d) else []


def kareler(slug, dil, lid, t):
    s = asc.getir(f"/appStoreVersionLocalizations/{lid}/appScreenshotSets?filter[screenshotDisplayType]=APP_IPHONE_67", t)
    if not s:
        return "kare yok"
    liste = [x["attributes"]["imageAsset"] for x in asc.getir(f"/appScreenshotSets/{s[0]['id']}/appScreenshots?limit=10", t)]
    d = os.path.join(KOK, slug, "medya", dil)
    yeni = []
    for a in liste:
        en = 1080 if a["width"] > a["height"] else 540
        w = 160 if BAK else en
        im = Image.open(io.BytesIO(al(a["templateUrl"].replace("{w}x{h}bb.{f}", f"{w}x{round(w * a['height'] / a['width'])}bb.png")))).convert("RGB")
        yeni.append(im)
    eski = sirali(d)
    f = [fark(im, Image.open(os.path.join(d, e))) for im, e in zip(yeni, eski)]
    if not BAK:
        os.makedirs(d, exist_ok=True)
        for e in eski:
            os.remove(os.path.join(d, e))
        for i, im in enumerate(yeni, 1):
            im.save(os.path.join(d, f"ekran-{i}.webp"), "WEBP", quality=80, method=6)
    return f"{len(yeni)} kare (sitede {len(eski)}, fark {max(f, default='-')})"


def film(slug, dil, lid, t):
    s = asc.getir(f"/appStoreVersionLocalizations/{lid}/appPreviewSets?filter[previewType]=IPHONE_67", t)
    v = asc.getir(f"/appPreviewSets/{s[0]['id']}/appPreviews?limit=1", t) if s else []
    m = os.path.join(KOK, slug, "medya", f"oynanis-{dil}")
    if not v or not v[0]["attributes"].get("videoUrl"):
        return "video yok"
    if BAK:
        return "video var" + ("" if os.path.exists(m + ".mp4") else " (sitede yok)")
    a = v[0]["attributes"]
    boy = "if(gt(iw,ih),960,444)", "if(gt(iw,ih),444,960)"
    ham = os.path.join(GECICI, f"{slug}-{dil}.mp4")
    sn = kaynak_video(a["videoUrl"], ham)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ham, "-an", "-vf", f"scale='{boy[0]}':'{boy[1]}':flags=lanczos,fps=30", "-c:v", "libx264",
                    "-preset", "slow", "-crf", "29", "-maxrate", "700k", "-bufsize", "1400k", "-pix_fmt", "yuv420p", "-movflags", "+faststart", m + ".mp4"], check=True)
    assert abs(sure(m + ".mp4") - sn) < 0.5, f"{slug} {dil}: süre tutmuyor {sure(m + '.mp4')} / {sn}"
    p = a.get("previewImage") or {}
    kapak = Image.open(io.BytesIO(al(p["templateUrl"].replace("{w}x{h}bb.{f}", f"{p['width']}x{p['height']}bb.png")))).convert("RGB")
    kapak.thumbnail((960, 960), Image.LANCZOS)
    kapak.save(m + ".jpg", quality=82, optimize=True, progressive=True)
    os.remove(ham)
    return f"video {sn:.0f} sn, {os.path.getsize(m + '.mp4') // 1024} KB"


def main():
    t = asc.belirtec()
    for slug in [a for a in sys.argv[1:] if not a.startswith("--")]:
        o = next(o for o in V["oyunlar"] if o["slug"] == slug)
        aid = o.get("appstore_id") or o.get("inceleme_id") or o["connect_id"]
        s = asc.getir(f"/apps/{aid}/appStoreVersions?limit=1&filter[platform]=IOS", t)[0]
        print(slug, s["attributes"]["versionString"], s["attributes"]["appVersionState"], flush=True)
        yer = [(YEREL[l["attributes"]["locale"]], l["id"]) for l in asc.getir(f"/appStoreVersions/{s['id']}/appStoreVersionLocalizations?limit=50", t) if l["attributes"]["locale"] in YEREL]

        def dil_al(x):
            return x[0], *([kareler(slug, *x, t)] if EKRAN else []), *([film(slug, *x, t)] if VIDEO else [])
        with ThreadPoolExecutor(5) as p:
            for r in p.map(dil_al, yer):
                print("  ", *r, flush=True)


main()
