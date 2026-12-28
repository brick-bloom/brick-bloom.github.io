#!/usr/bin/env python3
"""Yayındaki her oyun için App Store'dan desteklenen dilleri ve o dillerdeki adı, türü, açıklamayı,
puanı ve ekran görüntülerini çeker. Sonuç: veri/magaza/<oyun>.json ve <oyun>/medya/<dil>/ekran-N.jpg

Kullanım:  pip install pillow  &&  python3 araclar/magaza_verisi.py [--ekranlar]
Ekran görüntüleri ve ikon mağazada değişince kendiliğinden yeniden indirilir; --ekranlar hepsini zorla indirir.
Yeni sürüm ya da yeni dil yayına girince yeniden çalıştır, ardından paylasim_gorseli.py ve olustur.py.
Mağazaya çıkmamış oyunun kareleri ve bütün oyunların videoları için: connect_medya.py

Her gün .github/workflows/gunluk-magaza.yml de çalıştırır. Mağaza yanıt vermezse eldeki veri korunur:
bir dil okunamazsa eski kaydı, puan ya da yorum boş gelirse eski puanı/yorumları kalır.
İncelemedeki oyun ("inceleme_id") App Store'da, Google Play sayfası ("play" paket adı) mağazada açılınca veri/oyunlar.json'u kendisi günceller:
kimlik "appstore_id"ye taşınır, "play_yayinda": true yazılır; olustur.py indirme düğmelerini, QR'ları ve yönlendirmeleri o gün üretir.
Yorumlar önce Apple'ın RSS beslemesinden, boşsa App Store sayfasından okunur.
"""
import hashlib, io, json, os, re, sys, time, urllib.request
from PIL import Image, ImageChops, ImageStat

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
    istek = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    for n in range(3):
        try:
            return urllib.request.urlopen(istek, timeout=30).read()
        except OSError as h:
            if n == 2 or getattr(h, "code", None) == 404:
                raise
            time.sleep(3 * (n + 1))


def lookup(aid, ulke, dil):
    r = json.loads(getir(f"https://itunes.apple.com/lookup?id={aid}&country={ulke}&lang={dil}"))["results"]
    return r[0] if r else None


_YORUM = {}


def _rss_yorumlari(aid, ulke):
    g = json.loads(getir(f"https://itunes.apple.com/{ulke}/rss/customerreviews/id={aid}/sortBy=mostRecent/json"))
    liste = g["feed"].get("entry", [])
    return [{"yazar": x["author"]["name"]["label"], "puan": int(x["im:rating"]["label"]),
             "baslik": x["title"]["label"], "metin": x["content"]["label"].strip()}
            for x in ([liste] if isinstance(liste, dict) else liste) if "im:rating" in x]


def _sayfa_yorumlari(aid, ulke):
    s = getir(f"https://apps.apple.com/{ulke}/app/id{aid}?see-all=reviews").decode("utf-8")
    veri = json.loads(re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', s, re.S).group(1))
    bulunan = {}

    def gez(x):
        if isinstance(x, dict):
            if x.get("$kind") == "Review" and "reviewerName" in x:
                bulunan[x["id"]] = x
            for y in x.values():
                gez(y)
        elif isinstance(x, list):
            for y in x:
                gez(y)

    gez(veri)
    return [{"yazar": x["reviewerName"], "puan": int(x["rating"]), "baslik": x["title"], "metin": x["contents"].strip()}
            for x in sorted(bulunan.values(), key=lambda x: x["date"], reverse=True)]


def yorumlar(aid, ulke):
    """Mağazadaki 4-5 yıldızlı yazılı yorumlardan en yeni, en fazla 6 kısa olanı. Hiç yorum okunamadıysa None."""
    if (aid, ulke) not in _YORUM:
        hepsi = []
        for kaynak in (_rss_yorumlari, _sayfa_yorumlari):
            try:
                hepsi = kaynak(aid, ulke)
            except Exception as h:
                print(f"  {aid} {ulke}: {kaynak.__name__} okunamadı ({type(h).__name__})")
            if hepsi:
                break
        _YORUM[(aid, ulke)] = [y for y in hepsi if y["puan"] >= 4 and len(y["metin"]) <= 300][:6] if hepsi else None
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


def ikonu_yenile(slug, url):
    """Mağazadaki ikon sitedekinden gözle görülür farklıysa yenisini yazar (köşeler hariç karşılaştırılır)."""
    yol = os.path.join(KOK, slug, "medya", "ikon.png")
    try:
        yeni = Image.open(io.BytesIO(getir(url))).convert("RGB").resize((256, 256), Image.LANCZOS)
    except Exception as h:
        print(f"  {slug}: ikon okunamadı ({type(h).__name__})")
        return
    ic = (40, 40, 216, 216)
    eski = Image.open(yol).convert("RGB").resize((256, 256)).crop(ic) if os.path.exists(yol) else None
    if eski is None or sum(ImageStat.Stat(ImageChops.difference(yeni.crop(ic), eski)).mean) / 3 > 4:
        yeni.save(yol, optimize=True)
        print(f"{slug}: ikon yenilendi")


def play_acildi_mi(paket):
    """Google Play sayfası herkese açık mı? Açılmamış oyunda 404 döner; ağ hatasında karar verilmez."""
    try:
        return paket.encode() in getir(f"https://play.google.com/store/apps/details?id={paket}&hl=en&gl=US")
    except OSError as h:
        if getattr(h, "code", None) != 404:
            print(f"  {paket}: Google Play okunamadı ({type(h).__name__})")
        return False


def durumu_yaz():
    with open(os.path.join(KOK, "veri", "oyunlar.json"), "w", encoding="utf-8") as f:
        json.dump(V, f, ensure_ascii=False, indent=2)


def main():
    os.makedirs(os.path.join(KOK, "veri", "magaza"), exist_ok=True)
    for o in V["oyunlar"]:
        if o.get("play") and not o.get("play_yayinda") and play_acildi_mi(o["play"]):
            o["play_yayinda"] = True
            durumu_yaz()
            print(f"{o['slug']}: Google Play'de açıldı")
    for o in V["oyunlar"]:
        aid = o.get("appstore_id") or o.get("inceleme_id")
        if not aid:
            continue
        yol = os.path.join(KOK, "veri", "magaza", o["slug"] + ".json")
        eski = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
        temel = lookup(aid, "us", "en_us")
        if not temel and o.get("inceleme_id"):
            print(f"{o['slug']}: App Store incelemesinde, henüz açılmadı")
            continue
        if not temel:
            print(f"{o['slug']}: mağazada bulunamadı, eldeki veri korundu")
            continue
        diller = sorted({c.lower() for c in temel["languageCodesISO2A"]} & set(MAGAZA))
        ikonu_yenile(o["slug"], temel["artworkUrl512"])
        cikti, gorulen = {}, {}
        for dil in diller:
            r = None
            for ulke, prm in MAGAZA[dil]:
                r = lookup(aid, ulke, prm)
                if r:
                    break
            if not r:
                print(f"  {o['slug']} {dil}: mağazada bulunamadı" + (", eldeki veri korundu" if dil in eski else ", atlandı"))
                if dil in eski:
                    cikti[dil] = eski[dil]
                continue
            kisa, uzun = bolumle(r["description"])
            anahtar = tuple(r.get("screenshotUrls", [])[:EKRAN_SAYISI])
            if anahtar in gorulen:
                ekran_dili = gorulen[anahtar]
            else:
                d = os.path.join(KOK, o["slug"], "medya", dil)
                kimlik = hashlib.sha1("|".join(anahtar).encode()).hexdigest()[:12]
                degisti = eski.get(dil, {}).get("ekran_kimlik") not in (None, kimlik) and eski[dil].get("ekran_dili") == dil
                if YENIDEN or degisti or not (os.path.isdir(d) and any(f.startswith("ekran-") for f in os.listdir(d))):
                    ekranlari_indir(o["slug"], dil, list(anahtar))
                gorulen[anahtar] = ekran_dili = dil
            once = eski.get(dil, {}) if eski.get(dil, {}).get("ulke") == ulke else {}
            yeni_yorum = yorumlar(aid, ulke)
            puan = (round(r.get("averageUserRating") or 0, 1), r.get("userRatingCount") or 0)
            if not puan[1] and once.get("puan_sayisi"):
                puan = (once["puan"], once["puan_sayisi"])
            cikti[dil] = {
                "ad": r["trackName"], "tur": (r.get("genres") or ["", ""])[1] if len(r.get("genres", [])) > 1 else r.get("genres", [""])[0],
                "kisa": kisa, "uzun": uzun, "maddeler": maddeler(r["description"]),
                "puan": puan[0], "puan_sayisi": puan[1],
                "ulke": ulke, "ekran_dili": ekran_dili, "ekran_kimlik": hashlib.sha1("|".join(anahtar).encode()).hexdigest()[:12],
                "surum": r.get("version"), "surum_tarihi": (r.get("currentVersionReleaseDate") or "")[:10],
                "surum_notu": (r.get("releaseNotes") or "").strip(), "ucretsiz": not r.get("price"),
                "ios": r.get("minimumOsVersion"), "ipad": any(d.startswith("iPad") for d in r.get("supportedDevices", [])),
                "boyut_mb": round(int(r.get("fileSizeBytes") or 0) / 1048576), "yas": r.get("contentAdvisoryRating"),
                "dil_sayisi": len(temel["languageCodesISO2A"]), "yorumlar": once.get("yorumlar", []) if yeni_yorum is None else yeni_yorum,
                "ekranlar": sorted((f for f in os.listdir(os.path.join(KOK, o["slug"], "medya", ekran_dili)) if f.startswith("ekran-")), key=lambda f: int(re.search(r"\d+", f).group())),
            }
        with open(yol, "w", encoding="utf-8") as f:
            json.dump(cikti, f, ensure_ascii=False, indent=1)
        if cikti and o.pop("inceleme_id", None):  # ilk kez açıldı: veri yazıldıktan sonra yayına al
            o["appstore_id"] = aid
            durumu_yaz()
            print(f"{o['slug']}: App Store'da açıldı")
        print(o["slug"], ", ".join(f"{k}{'' if v['ekran_dili'] == k else '→' + v['ekran_dili']}" for k, v in cikti.items()))


if __name__ == "__main__":
    main()
