#!/usr/bin/env python3
"""Yeni ya da değişen sayfaları IndexNow ile Bing, Yandex ve diğer katılımcı arama motorlarına bildirir.

Siteyi GitHub'a gönderip yayına girdiğini gördükten SONRA çalıştır (arama motoru sayfayı o an okur):
    python3 araclar/indexnow.py            # yalnız değişenler
    python3 araclar/indexnow.py --hepsi    # sitemap'teki her adres

Anahtar: veri/oyunlar.json -> indexnow_anahtar; kökte <anahtar>.txt dosyası olarak yayında olmalı.
Hangi sayfanın hangi içerikle bildirildiği veri/indexnow-gonderilen.json'da tutulur.
"""
import hashlib, json, os, re, sys, urllib.request
from urllib.parse import urlparse

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(os.path.join(KOK, "veri", "oyunlar.json"), encoding="utf-8"))
SITE = V["site"].rstrip("/")
ANAHTAR = V["indexnow_anahtar"]
KAYIT = os.path.join(KOK, "veri", "indexnow-gonderilen.json")


def dosya(url):
    yol = url[len(SITE):].lstrip("/")
    return os.path.join(KOK, yol + "index.html" if (yol == "" or yol.endswith("/")) else yol)


def main():
    harita = open(os.path.join(KOK, "sitemap.xml"), encoding="utf-8").read()
    urller = re.findall(r"<loc>([^<]+)</loc>", harita)
    eski = json.load(open(KAYIT)) if os.path.exists(KAYIT) else {}
    yeni, gonder = {}, []
    for u in urller:
        f = dosya(u)
        if not os.path.exists(f):
            continue
        ozet = hashlib.sha256(open(f, "rb").read()).hexdigest()[:16]
        yeni[u] = ozet
        if "--hepsi" in sys.argv or eski.get(u) != ozet:
            gonder.append(u)
    if not gonder:
        print("değişen sayfa yok")
        return
    # Anahtar dosyası yayında mı?
    canli = urllib.request.urlopen(f"{SITE}/{ANAHTAR}.txt", timeout=30).read().decode().strip()
    if canli != ANAHTAR:
        sys.exit("anahtar dosyası yayında değil ya da farklı; önce siteyi gönder")
    govde = json.dumps({"host": urlparse(SITE).netloc, "key": ANAHTAR,
                        "keyLocation": f"{SITE}/{ANAHTAR}.txt", "urlList": gonder}).encode()
    istek = urllib.request.Request("https://api.indexnow.org/indexnow", data=govde,
                                   headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(istek, timeout=60) as y:
        print("IndexNow yanıtı:", y.status, "·", len(gonder), "adres bildirildi")
    eski.update(yeni)
    with open(KAYIT, "w", encoding="utf-8") as f:
        json.dump(eski, f, ensure_ascii=False, indent=0, sort_keys=True)


if __name__ == "__main__":
    main()
