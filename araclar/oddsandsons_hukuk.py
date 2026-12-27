#!/usr/bin/env python3
"""Odds & Sons (Oran Ustası) gizlilik ve destek sayfalarını oyunun iki dilinde üretir (oddsandsons/privacy/, oddsandsons/support/).

Oyun yalnız iOS'ta ve Türkçe + İngilizce; dil eklenirse G, T ve sayfalar birlikte büyür. Oyun henüz App Store'da değil:
veri/oyunlar.json'a eklenmedi, ana sayfada kart yok. İlerleme yalnız cihazda durur; iCloud ya da Game Center oyuna eklenirse "İlerleme" maddesi değişir.
Menü adları oyunun yerelleştirme tablosundan (menu.settings, store.title, store.restore, store.privacy).
Çalıştır: python3 araclar/oddsandsons_hukuk.py
"""
import html, os, sys
from urllib.parse import quote

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAIL = "sekoylmz14@gmail.com"
WEB = '<a href="https://brick-bloom.github.io">brick-bloom.github.io</a>'
LINKS = ('<a href="https://policies.google.com/privacy">Google (AdMob, Firebase)</a> · <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Ads</a> · '
         '<a href="https://www.revenuecat.com/privacy-policy">RevenueCat</a> · <a href="https://www.apple.com/legal/privacy/">Apple</a>')

# dil: ad, ayarlar, dükkân, geri yükle, gizlilik tercihleri, iOS takip yolu, yerel dil adı
G = {
    "tr": ("Oran Ustası", "Ayarlar", "Dükkân", "Satın alımları geri yükle", "Gizlilik tercihleri", "iPhone Ayarlar › Gizlilik ve Güvenlik › Takip", "Türkçe"),
    "en": ("Odds & Sons", "Settings", "Store", "Restore purchases", "Privacy choices", "iPhone Settings › Privacy & Security › Tracking", "English"),
}

T = {}
T["tr"] = ("Gizlilik Politikası", "Destek", "Yürürlük ve son güncelleme: 27 Aralık 2026", [
    ("Biz kimiz", "Bu politika, BrickBloom adıyla bireysel bir geliştirici tarafından yayımlanan <strong>{n}</strong> oyununun (“Oyun”) iOS (App Store) sürümünü kapsar; veri sorumlusu bu geliştiricidir. İletişim: {m} · {w}"),
    ("Gerçek bahis yok", "Oyun bir işletme benzetimidir: bir bahis bürosunu yönetirsiniz. Oyundaki para hayalidir. Gerçek parayla bahis oynanmaz, ödül kazanılmaz ve oyun parası satılmaz."),
    ("Hesap yok", "Hesap ve kayıt yoktur. Adınızı, e-posta adresinizi veya telefon numaranızı hiç istemeyiz."),
    ("İlerleme", "Oyun ilerlemesi yalnızca cihazınızda saklanır. Sunucumuz yoktur. Bir oyun kodunu arkadaşınıza gönderirseniz kod yalnızca paylaşım penceresinde seçtiğiniz uygulamaya gider; içinde kişisel bilgi yoktur."),
    ("Bildirimler", "Bildirimler yalnızca cihazınızda planlanan hatırlatmalardır ve izniniz olmadan gönderilmez. Sunucuya hiçbir şey gönderilmez. İstediğiniz zaman {s} sayfasından kapatabilirsiniz."),
    ("Reklamlar", "Oyun, Google AdMob ve onun aracılığıyla Unity Ads reklamları gösterebilir. Reklam kimliğiniz (IDFA) yalnızca iOS izin penceresinde izin verirseniz kullanılır; vermezseniz kişiselleştirilmemiş reklam gösterilir. Reklam sağlayıcıları reklam göstermek, ölçmek ve kötüye kullanımı önlemek için IP adresi, cihaz bilgisi, yaklaşık konum ve reklam etkileşimi gibi verileri işleyebilir. Onay gereken bölgelerde seçiminiz önce sorulur."),
    ("Satın almalar", "Satın almalar Apple (App Store) üzerinden yapılır. RevenueCat, ne satın aldığınızı doğrulamak için anonim bir kullanıcı kimliğini ve satın alma makbuzunu işler. Ödeme bilgilerinizi hiç görmeyiz."),
    ("Kullanım istatistikleri", "Google Firebase Analytics ile takma adlı kullanım istatistikleri (ör. bir günün bitmesi veya bir sayfanın açılması) toplanabilir. Bunlar rastgele bir uygulama kimliğine bağlıdır, adınıza bağlı değildir."),
    ("Çocuklar", "Oyun yetişkinlere yönelik bir konuyu işler ve çocuklara yönelik değildir. Çocuklardan bilerek veri toplamayız."),
    ("Saklama ve silme", "Cihazdaki veriler Oyunu silene kadar saklanır. Reklam, analitik ve RevenueCat verileri ilgili sağlayıcının politikasına göre saklanır.</p>\n<p><strong>Veri silme isteği:</strong> {m} adresine “{n}: veri silme” konusuyla yazın. Satın alma yaptıysanız sipariş numarasını ve tarihini ekleyin. RevenueCat’teki anonim kimliğinizi ve satın alma geçmişinizi sileriz; isteğinizi 30 gün içinde yanıtlarız. Apple kendi satın alma kayıtlarını kendi politikasına göre tutar."),
    ("Uluslararası aktarım", "Sağlayıcılar (Google, Unity, RevenueCat, Apple) verileri ülkeniz dışında, ABD dahil, standart sözleşme maddeleri (GDPR) ve KVKK madde 9 gibi güvencelerle işleyebilir."),
    ("Haklarınız", "GDPR kapsamında (AB/AEA, Birleşik Krallık) erişim, düzeltme, silme, kısıtlama, taşınabilirlik, itiraz ve onayı geri çekme haklarına sahipsiniz; veri koruma otoritenize şikâyet edebilirsiniz. Türkiye’deki kullanıcılar KVKK madde 11’deki haklara sahiptir. Talepleriniz için: {m}."),
    ("Seçenekleriniz", "Takip: {t}. Reklam onayı: Oyunda {s} › {g} (onay gereken bölgelerde görünür). Bildirimler: Oyunda {s}."),
    ("Üçüncü taraf gizlilik politikaları", "{l}"),
], [
    ("Bize ulaşın", "{ms} adresine yazabilirsiniz."),
    ("Oyunda ne yapacağımı anlamadım", "Sayfalardaki “?” işaretine dokunun; o sayfanın ne işe yaradığını adım adım anlatır. Bütün anlatımı baştan görmek için {s} sayfasında Dersler satırındaki Yeniden düğmesine dokunun."),
    ("Gerçek parayla bahis oynanıyor mu?", "Hayır. Oyundaki para hayalidir. Gerçek para, ödül ya da bahis yoktur."),
    ("Satın alımlarımı geri yükleme", "Oyunda {d} › {r} düğmesine dokunun. Satın alımlar aynı Apple Hesabıyla her cihazda geri gelir."),
    ("İlerlemem nerede saklanıyor?", "Yalnızca cihazınızda. Oyunu silerseniz ilerleme de silinir."),
    ("Gizlilik", "{p}"),
])

T["en"] = ("Privacy Policy", "Support", "Effective date and last updated: 27 December 2026", [
    ("Who we are", "This policy covers the iOS (App Store) version of the game <strong>{n}</strong> (the “Game”), published as BrickBloom by an individual developer, who is the data controller. Contact: {m} · {w}"),
    ("No real betting", "The Game is a business simulation: you run a betting shop. All money in it is imaginary. There is no real-money betting, there are no prizes, and in-game money is not sold."),
    ("No accounts", "No accounts and no sign-up. We never ask for your name, e-mail address or phone number."),
    ("Progress", "Your progress is saved only on your device. We run no servers. If you send a game code to a friend, it goes only to the app you pick in the share sheet, and it contains no personal information."),
    ("Notifications", "Reminders are local notifications scheduled on your device, and only with your permission. Nothing is sent to a server. You can turn them off in {s} at any time."),
    ("Ads", "The Game may show ads from Google AdMob and, through it, Unity Ads. Your advertising identifier (IDFA) is used only if you allow it in the iOS tracking prompt; otherwise non-personalized ads are shown. Ad providers may process data such as IP address, device information, approximate location and ad interactions to show ads, measure them and prevent abuse. Where consent is required, you are asked first."),
    ("Purchases", "Purchases are handled by Apple (App Store). RevenueCat processes an anonymous user ID and the purchase receipt to verify what you bought. We never see your payment details."),
    ("Usage statistics", "Google Firebase Analytics may collect pseudonymous usage statistics (for example, a day finished or a page opened). They are tied to a random app identifier, not to your name."),
    ("Children", "The Game deals with a subject meant for adults and is not directed at children. We do not knowingly collect data from children."),
    ("Retention and deletion", "Data on your device is kept until you delete the Game. Ad, analytics and RevenueCat data is kept according to the respective provider’s policy.</p>\n<p><strong>Requesting data deletion:</strong> e-mail {m} with the subject “{n}: data deletion”. If you made a purchase, add the order number and date. We delete your anonymous ID and purchase history in RevenueCat, and we answer within 30 days. Apple keeps its own purchase records under its own policy."),
    ("International transfers", "Providers (Google, Unity, RevenueCat, Apple) may process data outside your country, including in the United States, under safeguards such as standard contractual clauses (GDPR) and Article 9 of Turkey’s KVKK."),
    ("Your rights", "Under the GDPR (EU/EEA, UK) you have the rights of access, rectification, erasure, restriction, portability, objection and withdrawal of consent, and you may complain to your data protection authority. Users in Turkey have the rights in Article 11 of the KVKK. For requests: {m}."),
    ("Your choices", "Tracking: {t}. Ad consent: {s} › {g} in the Game (shown where consent is required). Notifications: {s} in the Game."),
    ("Third-party privacy policies", "{l}"),
], [
    ("Contact us", "Write to {ms}."),
    ("I do not understand what to do", "Tap the “?” on any page. It explains step by step what that page is for. To see everything from the start, tap Again in the Lessons row in {s}."),
    ("Is there real-money betting?", "No. All money in the Game is imaginary. There is no real money, no prize and no betting."),
    ("Restoring purchases", "In the Game, tap {d} › {r}. Purchases come back on any device with the same Apple Account."),
    ("Where is my progress saved?", "Only on your device. If you delete the Game, your progress is deleted too."),
    ("Privacy", "{p}"),
])
assert list(T) == list(G) and len({len(v[3]) for v in T.values()}) == 1 and len({len(v[4]) for v in T.values()}) == 1
e = html.escape


def doldur(s, dil):
    ad, ayar, dukkan, geri, gizli, takip, _ = G[dil]; kalin = lambda x: f"<strong>{e(x)}</strong>"
    return s.format(n=e(ad), m=f'<a href="mailto:{MAIL}">{MAIL}</a>', ms=f'<a href="mailto:{MAIL}?subject={quote(ad)}">{MAIL}</a>', s=kalin(ayar), d=kalin(dukkan), r=kalin(geri), g=kalin(gizli),
                    t=e(takip), l=LINKS, w=WEB, p=f'<a href="../privacy/#{dil}">{e(T[dil][0])}</a>')


def sayfa(tur):
    bol = []
    for dil in G:
        ad = G[dil][0]; baslik, destek, tarih, gizlilik, ss = T[dil]
        if tur == "privacy":
            ic = f"<h1>{e(ad)} — {e(baslik)}</h1>\n<p>{e(tarih)}</p>\n" + "".join(f"\n<h2>{i}. {e(h)}</h2>\n<p>{doldur(p, dil)}</p>" for i, (h, p) in enumerate(gizlilik, 1))
        else:
            ic = f"<h1>{e(ad)} — {e(destek)}</h1>\n" + "".join(f"\n<h2>{e(h)}</h2>\n<p>{doldur(p, dil)}</p>" for h, p in ss)
        bol.append(f'<section id="{dil}" lang="{dil}">\n{ic}\n</section>')
    nav = " · ".join(f'<a href="#{d}">{e(G[d][6])}</a>' for d in G); nl = "\n"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Odds &amp; Sons — {T["en"][0 if tur == "privacy" else 1]}</title>
</head>
<body>
<nav>{nav}</nav>

{nl.join(bol)}
</body>
</html>
"""


for tur in ("privacy", "support"):
    yol = os.path.join(KOK, "oddsandsons", tur, "index.html")
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8").write(sayfa(tur))
    __import__("hukuk_tasarim").uygula(yol)  # site tasarımı
    print("yazıldı:", yol)
