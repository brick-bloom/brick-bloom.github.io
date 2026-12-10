#!/usr/bin/env python3
"""Yayındaki her oyun için App Store'dan desteklenen dilleri ve o dillerdeki adı, türü, açıklamayı,
puanı ve ekran görüntülerini çeker. Sonuç: veri/magaza/<oyun>.json ve <oyun>/medya/<dil>/ekran-N.jpg

Kullanım:  pip install pillow  &&  python3 araclar/magaza_verisi.py [--ekranlar]
Ekran görüntüleri yalnız eksikse indirilir; mağazada değiştiyse --ekranlar ile hepsini yeniden indir.
Yeni sürüm ya da yeni dil yayına girince yeniden çalıştır, ardından paylasim_gorseli.py ve olustur.py.
"""
import io, json, os, re, sys, urllib.request
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(os.path.join(KOK, "veri", "oyunlar.json"), encoding="utf-8"))

# dil -> denenecek (ülke, dil parametresi) çiftleri
MAGAZA = {
    "tr": [("tr", "tr_tr")], "en": [("us", "en_us")], "de": [("de", "de_de")], "fr": [("fr", "fr_fr")],
    "es": [("es", "es_es")], "it": [("it", "it_it")], "pt": [("br", "pt_br"), ("pt", "pt_pt")],
    "ja": [("jp", "ja_jp")], "ko": [("kr", "ko_kr")], "zh": [("cn", "zh_cn"), ("sg", "zh_cn"), ("tw", "zh_tw")],
    "ru": [("ru", "ru_ru"), ("kz", "ru_ru")], "pl": [("pl", "pl_pl")], "nl": [("nl", "nl_nl")],
    "id": [("id", "id_id")], "vi": [("vn", "vi_vn")],
}
EKRAN_SAYISI = 5
MADDE_SAYISI = 6
YENIDEN = "--ekranlar" in sys.argv


def getir(u):
    return urllib.request.urlopen(u, timeout=60).read()


def lookup(aid, ulke, dil):
    r = json.loads(getir(f"https://itunes.apple.com/lookup?id={aid}&country={ulke}&lang={dil}"))["results"]
    return r[0] if r else None


_YORUM = {}


def yorumlar(aid, ulke):
    """Mağazadaki 4-5 yıldızlı yazılı yorumlardan en fazla 3 kısa olanı."""
    if (aid, ulke) not in _YORUM:
        try:
            g = json.loads(getir(f"https://itunes.apple.com/{ulke}/rss/customerreviews/id={aid}/sortBy=mostRecent/json"))
            liste = g["feed"].get("entry", [])
            liste = [x for x in ([liste] if isinstance(liste, dict) else liste) if "im:rating" in x]
        except Exception:
            liste = []
        _YORUM[(aid, ulke)] = [
            {"yazar": x["author"]["name"]["label"], "puan": int(x["im:rating"]["label"]),
             "baslik": x["title"]["label"], "metin": x["content"]["label"].strip()}
            for x in liste if int(x["im:rating"]["label"]) >= 4 and len(x["content"]["label"]) <= 300][:3]
    return _YORUM[(aid, ulke)]


def bolumle(aciklama):
    paragraflar = [p.strip() for p in re.split(r"\n\s*\n", aciklama) if p.strip()]
    kisa = paragraflar[0]
    uzun, toplam = [], 0
    for p in paragraflar[1:]:
        if p.startswith(("•", "-", "–", "*")) or "•" in p or toplam > 420:
            break
        uzun.append(p)
        toplam += len(p)
    return kisa, uzun


def maddeler(aciklama):
    m = []
    for satir in re.split(r"\n|\s(?=•\s)", aciklama):
        satir = satir.strip()
        if satir[:1] in "•-–*" and len(satir) > 3:
            m.append(satir.lstrip("•-–* ").strip())
    return m[:MADDE_SAYISI]


def ekranlari_indir(slug, dil, urller):
    d = os.path.join(KOK, slug, "medya", dil)
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        if f.startswith("ekran-"):
            os.remove(os.path.join(d, f))
    adlar = []
    for i, u in enumerate(urller[:EKRAN_SAYISI], 1):
        im = Image.open(io.BytesIO(getir(re.sub(r"/[^/]+$", "/1290x0w.jpg", u)))).convert("RGB")
        im.thumbnail((1080 if im.width > im.height else 540, 10000))
        ad = f"ekran-{i}.webp"
        im.save(os.path.join(d, ad), "WEBP", quality=80, method=6)
        adlar.append(ad)
    return adlar


def main():
    os.makedirs(os.path.join(KOK, "veri", "magaza"), exist_ok=True)
    for o in V["oyunlar"]:
        if not o.get("appstore_id"):
            continue
        aid = o["appstore_id"]
        temel = lookup(aid, "us", "en_us")
        diller = sorted({c.lower() for c in temel["languageCodesISO2A"]} & set(MAGAZA))
        cikti, gorulen = {}, {}
        for dil in diller:
            r = None
            for ulke, prm in MAGAZA[dil]:
                r = lookup(aid, ulke, prm)
                if r:
                    break
            if not r:
                print(f"  {o['slug']} {dil}: mağazada bulunamadı, atlandı")
                continue
            kisa, uzun = bolumle(r["description"])
            anahtar = tuple(r.get("screenshotUrls", [])[:EKRAN_SAYISI])
            if anahtar in gorulen:
                ekran_dili = gorulen[anahtar]
            else:
                d = os.path.join(KOK, o["slug"], "medya", dil)
                if YENIDEN or not (os.path.isdir(d) and any(f.startswith("ekran-") for f in os.listdir(d))):
                    ekranlari_indir(o["slug"], dil, list(anahtar))
                gorulen[anahtar] = ekran_dili = dil
            cikti[dil] = {
                "ad": r["trackName"], "tur": (r.get("genres") or ["", ""])[1] if len(r.get("genres", [])) > 1 else r.get("genres", [""])[0],
                "kisa": kisa, "uzun": uzun, "maddeler": maddeler(r["description"]),
                "puan": round(r.get("averageUserRating") or 0, 1), "puan_sayisi": r.get("userRatingCount") or 0,
                "ulke": ulke, "ekran_dili": ekran_dili,
                "surum": r.get("version"), "surum_tarihi": (r.get("currentVersionReleaseDate") or "")[:10],
                "surum_notu": (r.get("releaseNotes") or "").strip(), "ucretsiz": not r.get("price"),
                "ios": r.get("minimumOsVersion"), "ipad": any(d.startswith("iPad") for d in r.get("supportedDevices", [])),
                "boyut_mb": round(int(r.get("fileSizeBytes") or 0) / 1048576), "yas": r.get("contentAdvisoryRating"),
                "dil_sayisi": len(temel["languageCodesISO2A"]), "yorumlar": yorumlar(aid, ulke),
                "ekranlar": sorted(f for f in os.listdir(os.path.join(KOK, o["slug"], "medya", ekran_dili)) if f.startswith("ekran-")),
            }
        with open(os.path.join(KOK, "veri", "magaza", o["slug"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(cikti, f, ensure_ascii=False, indent=1)
        print(o["slug"], ", ".join(f"{k}{'' if v['ekran_dili'] == k else '→' + v['ekran_dili']}" for k, v in cikti.items()))


if __name__ == "__main__":
    main()
