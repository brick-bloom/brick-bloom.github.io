"""Yapboz ve kart hazırlama sayfalarının kare görselleri: medya/duvar'daki temiz çizimlerden kesilir.
Çıktı: medya/kare/<ad>.webp (1080x1080), <ad>-k.webp (240x240), veri/kare.json. Çalıştırma: python araclar/kare_gorsel.py"""
import json, os
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ad, duvar kâğıdı, sol, üst, kenar (kaynak piksel), yapbozda kullanılsın mı (düz zeminli resimlerde parçalar ayırt edilemez)
KESIM = [
    ("koko-ciftlik", "kokofactory-phone-1", 0, 30, 1080, 1), ("griddle-senlik", "griddleroad-desktop-1", 420, 0, 1080, 1),
    ("aslan-park", "kacakaslan-phone-1", 0, 640, 1080, 1), ("inkozupi-camasir", "inkozupi-phone-2", 0, 150, 1080, 1),
    ("griddle-kasaba", "griddleroad-desktop-3", 60, 0, 1080, 1), ("brick-ev", "brickwright-phone-1", 0, 640, 1080, 1),
    ("koko-harita", "kokofactory-desktop-1", 330, 0, 1080, 1), ("fifth-sokak", "fifthchair-desktop-1", 120, 0, 1080, 1),
    ("griddle-kar", "griddleroad-desktop-4", 420, 0, 1080, 1), ("koko-sef", "kokofactory-desktop-2", 800, 0, 1080, 1),
    ("inkozupi-rihtim", "inkozupi-phone-1", 0, 260, 1080, 1), ("griddle-liman", "griddleroad-desktop-2", 0, 0, 1080, 1),
    ("casebound-plan", "casebound-phone-2", 0, 420, 1080, 1), ("barinak-ev", "kibbleranch-phone-1", 0, 760, 1080, 1),
    ("griddle-gece", "griddleroad-phone-2", 0, 760, 1080, 0), ("barinak-kedi", "kibbleranch-phone-2", 0, 760, 1080, 0),
    ("kitto-kedi", "kittogether-phone-1", 0, 480, 1080, 0), ("casebound-dedektif", "casebound-phone-1", 0, 0, 1080, 0),
]


def main():
    hedef, liste, kucuk = os.path.join(KOK, "medya", "kare"), [], []
    os.makedirs(hedef, exist_ok=True)
    for ad, kaynak, x, y, k, yapboz in KESIM:
        im = Image.open(os.path.join(KOK, "medya", "duvar", kaynak + ".jpg")).convert("RGB").crop((x, y, x + k, y + k))
        im.save(os.path.join(hedef, ad + ".webp"), quality=80, method=6)
        im.resize((240, 240), Image.LANCZOS).save(os.path.join(hedef, ad + "-k.webp"), quality=78, method=6)
        liste.append({"ad": ad, "oyun": kaynak.split("-")[0], "yapboz": yapboz})
        kucuk.append(im.resize((300, 300), Image.LANCZOS))
    kapak = Image.new("RGB", (1200, 630), "#fbf6ea")
    for i, n in enumerate((0, 1, 16, 3, 13, 5, 8, 9)):
        kapak.paste(kucuk[n].crop((4, 0, 296, 300)), (8 + (i % 4) * 298, 11 + (i // 4) * 308))
    kapak.save(os.path.join(hedef, "paylasim.jpg"), quality=84)
    json.dump(liste, open(os.path.join(KOK, "veri", "kare.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
