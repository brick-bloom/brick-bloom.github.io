#!/usr/bin/env python3
"""Griddle Road gizlilik ve destek sayfalarını üretir (griddleroad/privacy/, griddleroad/support/), oyunun dillerinde.
Oyun henüz mağazada değil: veri/oyunlar.json'a eklenmedi, ana sayfada kart yok.
Menü adları oyunun yerelleştirme dosyasından (set.title, set.support, iap.restore, set.adprivacy).
Çalıştır: python3 araclar/griddleroad_hukuk.py"""
import html, os
from urllib.parse import quote
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL, AD = "sekoylmz14@gmail.com", "Griddle Road"
WEB = '<a href="https://brick-bloom.github.io">brick-bloom.github.io</a>'
LINKS = ('<a href="https://policies.google.com/privacy">Google (AdMob, Firebase, Google Play)</a> · <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Ads</a> · '
         '<a href="https://www.revenuecat.com/privacy-policy">RevenueCat</a> · <a href="https://www.apple.com/legal/privacy/">Apple</a>')
# dil: yerel ad, gizlilik başlığı, destek başlığı, tarih, gizlilik bölümleri, destek bölümleri
T = {
"en": ("English", "Privacy Policy", "Support", "Effective and last updated: December 23, 2026", [
 ("Who we are", "This policy covers the game <strong>{n}</strong> for iOS and Android (the “Game”), published under the name BrickBloom by an individual developer, who is the data controller. Contact: {m} · {w}"),
 ("No account", "There is no account and no sign-up. We never ask for your name, email address or phone number."),
 ("Progress and backup", "Your progress is stored on your device. On Apple devices a backup copy goes to your own iCloud key-value storage; on Android it can be included in your own Google device backup. We cannot see this data and we have no server. Names you type for your own recipes stay in this save."),
 ("Game Center and Google Play Games", "Leaderboards and achievements are optional and run by Apple or Google under their own privacy policies."),
 ("Notifications", "The evening reminder is off until you turn it on in the Game. It is scheduled on your device; nothing is sent to a server."),
 ("Ads", "The Game has no forced ads. If you choose to watch a rewarded video, it is served by Google AdMob or, through mediation, Unity Ads. On iOS your advertising identifier (IDFA) is used only if you allow it in the system prompt. On Android the advertising ID may be used; you can reset or delete it in your device settings. In the EEA, the UK and Switzerland, Google’s consent form is shown first where required, and you can change your choice in the Game under <strong>Settings</strong> › <strong>Ad privacy choices</strong>."),
 ("Purchases", "Purchases are made through Apple or Google. RevenueCat processes an anonymous app user ID and the purchase receipt to confirm what you bought. We never see your payment details."),
 ("Usage statistics", "Google Firebase Analytics may collect usage statistics that are not linked to your name, such as a day being finished, together with general device information and an app instance ID. Firebase is linked to Google AdMob, so these statistics, including purchase events, may be used to measure ads and make them more relevant, subject to the choices you make in the system and consent prompts."),
 ("Children", "The Game is not directed at children. The ad content rating is limited to the lowest level (G)."),
 ("Retention", "Data on your device and in your own backup is kept until you delete it: delete the Game, and remove its iCloud or Google backup in your device settings. Data held by the providers is kept under their own policies."),
 ("International transfers", "The providers (Google, Unity, RevenueCat, Apple) may process data outside your country, including in the United States, with safeguards such as standard contractual clauses (GDPR) and Article 9 of Türkiye’s KVKK."),
 ("Your rights", "Under the GDPR (EU/EEA, UK) you have the right to access, correct, delete, restrict and port your data, to object and to withdraw consent, and you may complain to your data protection authority. Residents of some US states have similar rights, including opting out of targeted advertising, which you can do with the choices above. Users in Türkiye have the rights in Article 11 of the KVKK. We have no accounts or servers, so we hold no data tied to your identity; for data held by the providers, write to {m} and we will answer within 30 days."),
 ("Providers’ privacy policies", "{l}"),
], [
 ("Contact us", "Write to {ms}, or tap <strong>Settings</strong> › <strong>Support</strong> in the Game. Tell us your device and what you were cooking."),
 ("My progress is missing on a new device", "On Apple devices, sign in with the same Apple Account, make sure iCloud Drive is on, and open the Game while online. On Android, restore your Google device backup while setting up the phone. Android and iOS do not share progress."),
 ("Restoring purchases", "Tap <strong>Settings</strong> › <strong>Restore purchases</strong>. The Road Club returns on every device with the same Apple or Google account. Cash packs are used once and cannot be restored."),
 ("I am in a hurry, the customers are not patient", "Turn on <strong>Settings</strong> › <strong>Relaxed mode</strong>. Nobody runs out of patience and your score does not count the wait."),
 ("Why do I see no ad button?", "Rewarded videos appear only when one is ready to play. Without one, or offline, the Game simply hides the option. Nothing else changes."),
 ("Refunds", "Refunds are handled by the store you bought from: Apple at reportaproblem.apple.com, Google in the Play Store order history."),
 ("Privacy", "Read the {p}."),
]),
"tr": ("Türkçe", "Gizlilik Politikası", "Destek", "Yürürlük ve son güncelleme: 23 Aralık 2026", [
 ("Biz kimiz", "Bu politika, BrickBloom adıyla bireysel bir geliştirici tarafından yayımlanan iOS ve Android oyunu <strong>{n}</strong>’u (“Oyun”) kapsar; veri sorumlusu bu geliştiricidir. İletişim: {m} · {w}"),
 ("Hesap yok", "Hesap ve kayıt yoktur. Adınızı, e-posta adresinizi veya telefon numaranızı hiç istemeyiz."),
 ("İlerleme ve yedek", "İlerlemeniz cihazınızda saklanır. Apple cihazlarında bir yedek kopya kendi iCloud anahtar-değer depolamanıza gider; Android’de kendi Google cihaz yedeğinize girebilir. Bu verileri göremeyiz, sunucumuz yoktur. Kendi tariflerinize verdiğiniz adlar da bu kayıtta kalır."),
 ("Game Center ve Google Play Games", "Sıralamalar ve başarımlar isteğe bağlıdır; Apple ya da Google tarafından kendi gizlilik politikalarıyla sunulur."),
 ("Bildirimler", "Akşam hatırlatması, siz Oyunda açana kadar kapalıdır. Cihazınızda planlanır; sunucuya hiçbir şey gönderilmez."),
 ("Reklamlar", "Oyunda zorla çıkan reklam yoktur. Ödüllü bir video izlemeyi seçerseniz video Google AdMob ya da uyumlulaştırma üzerinden Unity Ads tarafından sunulur. iOS’ta reklam kimliğiniz (IDFA) yalnızca sistem penceresinde izin verirseniz kullanılır. Android’de reklam kimliği kullanılabilir; cihaz ayarlarından sıfırlayabilir ya da silebilirsiniz. AEA, Birleşik Krallık ve İsviçre’de gerektiğinde önce Google’ın onay formu gösterilir; tercihinizi Oyunda <strong>Ayarlar</strong> › <strong>Reklam gizlilik tercihleri</strong> bölümünden değiştirebilirsiniz."),
 ("Satın almalar", "Satın almalar Apple ya da Google üzerinden yapılır. RevenueCat, ne aldığınızı doğrulamak için anonim bir uygulama kullanıcı kimliğini ve satın alma makbuzunu işler. Ödeme bilgilerinizi hiç görmeyiz."),
 ("Kullanım istatistikleri", "Google Firebase Analytics, adınızla ilişkilendirilmeyen kullanım istatistiklerini (ör. bir günün bitirilmesi) genel cihaz bilgisi ve uygulama örneği kimliğiyle birlikte toplayabilir. Firebase, Google AdMob’a bağlıdır; satın alma olayları dahil bu istatistikler, sistem ve onay pencerelerindeki seçimlerinize bağlı olarak reklamları ölçmek ve daha ilgili hâle getirmek için kullanılabilir."),
 ("Çocuklar", "Oyun çocuklara yönelik değildir. Reklam içerik sınırı en düşük düzeye (G) ayarlıdır."),
 ("Saklama", "Cihazınızdaki ve kendi yedeğinizdeki veriler siz silene kadar kalır: Oyunu silin, iCloud ya da Google yedeğini cihaz ayarlarından kaldırın. Sağlayıcılardaki veriler kendi politikalarına göre saklanır."),
 ("Yurt dışına aktarım", "Sağlayıcılar (Google, Unity, RevenueCat, Apple), standart sözleşme maddeleri (GDPR) ve KVKK 9. madde gibi güvencelerle, verileri ABD dahil ülkeniz dışında işleyebilir."),
 ("Haklarınız", "KVKK 11. madde ve GDPR kapsamında verilerinize erişme, düzeltme, silme, işlemeyi kısıtlama, taşıma, itiraz etme ve onayı geri çekme haklarınız vardır; veri koruma kurumuna şikâyette bulunabilirsiniz. Hesap ve sunucumuz olmadığından kimliğinize bağlı veri tutmayız; sağlayıcılardaki veriler için {m} adresine yazın, 30 gün içinde yanıtlarız."),
 ("Sağlayıcıların gizlilik politikaları", "{l}"),
], [
 ("Bize ulaşın", "{ms} adresine yazın ya da Oyunda <strong>Ayarlar</strong> › <strong>Destek</strong> satırına dokunun. Cihazınızı ve o sırada ne pişirdiğinizi yazın."),
 ("Yeni cihazda ilerlemem görünmüyor", "Apple cihazlarında aynı Apple Hesabıyla giriş yapın, iCloud Drive’ın açık olduğundan emin olun ve Oyunu internete bağlıyken açın. Android’de telefonu kurarken Google cihaz yedeğinizi geri yükleyin. Android ile iOS arasında ilerleme taşınmaz."),
 ("Satın alımları geri yükleme", "<strong>Ayarlar</strong> › <strong>Satın alımları geri yükle</strong> satırına dokunun. Yol Kulübü aynı Apple ya da Google hesabıyla her cihazda geri gelir. Para paketleri tek kullanımlıktır, geri yüklenmez."),
 ("Müşteriler çok sabırsız", "<strong>Ayarlar</strong> › <strong>Rahat mod</strong>’u açın. Kimsenin sabrı tükenmez ve puanınıza bekleme katılmaz."),
 ("Neden reklam düğmesi görmüyorum?", "Ödüllü videolar yalnızca izlenmeye hazır olduğunda görünür. Hazır video ya da internet yoksa Oyun bu seçeneği gizler. Başka hiçbir şey değişmez."),
 ("İade", "İadeleri satın aldığınız mağaza yapar: Apple için reportaproblem.apple.com, Google için Play Store sipariş geçmişi."),
 ("Gizlilik", "{p} sayfasını okuyun."),
])}
e = html.escape
CSS = "body{font-family:-apple-system,system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 20px;line-height:1.6;color:#1b2033}"
def doldur(s, d):
    m = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    return s.format(n=e(AD), m=m, ms=f'<a href="mailto:{MAIL}?subject={quote(AD)}">{MAIL}</a>', w=WEB, l=LINKS, p=f'<a href="../privacy/#{d}">{e(T[d][1])}</a>')
for tur in ("privacy", "support"):
    nav = " · ".join(f'<a href="#{d}">{e(T[d][0])}</a>' for d in T); bol = []
    for d, (_, giz, des, tarih, p, s) in T.items():
        if tur == "privacy": ic = f"<h1>{AD} — {e(giz)}</h1>\n<p>{e(tarih)}</p>\n" + "".join(f"\n<h2>{i}. {e(h)}</h2>\n<p>{doldur(x, d)}</p>" for i, (h, x) in enumerate(p, 1))
        else: ic = f"<h1>{AD} — {e(des)}</h1>\n" + "".join(f"\n<h2>{e(h)}</h2>\n<p>{doldur(x, d)}</p>" for h, x in s)
        bol.append(f'<section id="{d}" lang="{d}">\n{ic}\n</section>')
    yol = os.path.join(KOK, "griddleroad", tur, "index.html"); os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8").write(f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{AD} — {T["en"][1 if tur == "privacy" else 2]}</title>\n<style>{CSS}</style>\n</head>\n<body>\n<nav>{nav}</nav>\n\n' + "\n".join(bol) + "\n</body>\n</html>\n")
    __import__("hukuk_tasarim").uygula(yol); print("yazıldı:", yol)
