#!/usr/bin/env python3
"""Kibble Ranch (Mama Çiftliği) gizlilik ve destek sayfalarını 15 dilde üretir (kibbleranch/privacy/, kibbleranch/support/).

Kittogether'daki gibi tek sayfa, her dil bir <section id="<dil>"> (üstte dil bağlantıları, #tr, #en, #ja ...).
Politika iOS ve Android sürümlerini birlikte anlatır (2026-12-24, ~/Projeler/barinak/docs/android.md); Saklama maddesindeki
"Veri silme isteği" paragrafı Google Play Veri güvenliği formundaki silme adresinin karşılığıdır, kaldırılmaz.
Oyun henüz App Store'da değil: veri/oyunlar.json'a eklenmedi, ana sayfada kart yok.
Menü adları oyunun kendi yerelleştirme dosyalarından (settings.title / settings.support / settings.restore / settings.ad_privacy / settings.report_ad; paket adları shop.noads / shop.vip / shop.starter).
Çalıştır: python3 araclar/kibbleranch_hukuk.py
"""
import html, os
from urllib.parse import quote

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = "sekoylmz14@gmail.com"
SITE = "https://brick-bloom.github.io"
TARIH = "26-12-2026"

# dil: ad, ayarlar, destek, geri yükle, reklam gizlilik tercihleri, reklamı bildir, iOS takip yolu, reklam kaldıran paketler, yerel dil adı
G = {
 "tr": ("Mama Çiftliği", "Ayarlar", "Destek", "Satın alımları geri yükle", "Reklam gizlilik tercihleri", "Reklamı bildir", "iPhone Ayarlar › Gizlilik ve Güvenlik › Takip", "Reklamsız, VIP Barınak ve Başlangıç Paketi", "Türkçe"),
 "en": ("Kibble Ranch", "Settings", "Support", "Restore purchases", "Ad privacy choices", "Report an ad", "iPhone Settings › Privacy & Security › Tracking", "No Ads, VIP Shelter and Starter Pack", "English"),
 "de": ("Kibble Ranch", "Einstellungen", "Hilfe", "Käufe wiederherstellen", "Datenschutz bei Werbung", "Werbung melden", "iPhone-Einstellungen › Datenschutz & Sicherheit › Tracking", "Ohne Werbung, VIP-Tierheim und Starterpaket", "Deutsch"),
 "es": ("Kibble Ranch", "Ajustes", "Soporte", "Restaurar compras", "Privacidad de anuncios", "Reportar un anuncio", "Ajustes del iPhone › Privacidad y seguridad › Rastreo", "Sin anuncios, Refugio VIP y Pack inicial", "Español"),
 "fr": ("Kibble Ranch", "Réglages", "Assistance", "Restaurer les achats", "Choix de confidentialité des pubs", "Signaler une pub", "Réglages de l’iPhone › Confidentialité et sécurité › Suivi", "Sans pub, Refuge VIP et Pack de départ", "Français"),
 "it": ("Kibble Ranch", "Impostazioni", "Assistenza", "Ripristina acquisti", "Privacy pubblicità", "Segnala una pubblicità", "Impostazioni iPhone › Privacy e sicurezza › Tracciamento", "Niente pubblicità, Rifugio VIP e Pacchetto base", "Italiano"),
 "pt": ("Kibble Ranch", "Configurações", "Suporte", "Restaurar compras", "Privacidade dos anúncios", "Denunciar um anúncio", "Ajustes do iPhone › Privacidade e Segurança › Rastreamento", "Sem anúncios, Abrigo VIP e Pacote inicial", "Português"),
 "nl": ("Kibble Ranch", "Instellingen", "Support", "Aankopen herstellen", "Advertentieprivacy", "Advertentie melden", "iPhone-instellingen › Privacy en beveiliging › Tracking", "Geen reclame, VIP-asiel en Startpakket", "Nederlands"),
 "pl": ("Kibble Ranch", "Ustawienia", "Pomoc", "Przywróć zakupy", "Prywatność reklam", "Zgłoś reklamę", "Ustawienia iPhone’a › Prywatność i ochrona › Śledzenie", "Bez reklam, Schronisko VIP i Pakiet startowy", "Polski"),
 "ru": ("Kibble Ranch", "Настройки", "Поддержка", "Восстановить покупки", "Конфиденциальность рекламы", "Пожаловаться на рекламу", "Настройки iPhone › Конфиденциальность и безопасность › Трекинг", "Без рекламы, VIP-приют и Стартовый набор", "Русский"),
 "id": ("Kibble Ranch", "Pengaturan", "Bantuan", "Pulihkan pembelian", "Pilihan privasi iklan", "Laporkan iklan", "Pengaturan iPhone › Privasi & Keamanan › Pelacakan", "Tanpa Iklan, Penampungan VIP, dan Paket Pemula", "Bahasa Indonesia"),
 "vi": ("Kibble Ranch", "Cài đặt", "Hỗ trợ", "Khôi phục giao dịch mua", "Quyền riêng tư quảng cáo", "Báo cáo quảng cáo", "Cài đặt iPhone › Quyền riêng tư & Bảo mật › Theo dõi", "Không quảng cáo, Trạm cứu hộ VIP và Gói khởi đầu", "Tiếng Việt"),
 "ja": ("Kibble Ranch", "設定", "サポート", "購入を復元", "広告のプライバシー設定", "広告を報告", "iPhoneの設定 › プライバシーとセキュリティ › トラッキング", "広告なし、VIPシェルター、スターターパック", "日本語"),
 "ko": ("Kibble Ranch", "설정", "고객 지원", "구매 복원", "광고 개인정보 설정", "광고 신고", "iPhone 설정 › 개인정보 보호 및 보안 › 추적", "광고 제거, VIP 보호소, 스타터 팩", "한국어"),
 "zh": ("Kibble Ranch", "设置", "支持", "恢复购买", "广告隐私选项", "举报广告", "iPhone 设置 › 隐私与安全性 › 跟踪", "去广告、VIP收容所和新手礼包", "简体中文"),
}

# Her dil: başlık gizlilik, başlık destek, tarih satırı, gizlilik [(başlık, metin)]x11, destek [(başlık, metin)]x6
# Metinlerde {n} oyun adı, {m}/{ms} e-posta bağlantısı, {s} Ayarlar, {d} Destek, {r} geri yükle, {a} reklam gizlilik tercihleri, {b} reklamı bildir, {k} reklam kaldıran paketler, {t} iOS takip yolu, {p} gizlilik bağlantısı
T = {}
WEB = "<a href=\"https://brick-bloom.github.io\">brick-bloom.github.io</a>"
LINKS = "<a href=\"https://policies.google.com/privacy\">Google (AdMob, Firebase, Google Play)</a> · <a href=\"https://unity.com/legal/game-player-and-app-user-privacy-policy\">Unity Ads</a> · <a href=\"https://www.revenuecat.com/privacy-policy\">RevenueCat</a> · <a href=\"https://www.apple.com/legal/privacy/\">Apple</a>"
LINKS_ZH = LINKS.replace("(AdMob, Firebase, Google Play)", "（AdMob、Firebase、Google Play）")
LINKS_JA = LINKS_ZH

T["tr"] = ("Gizlilik Politikası", "Destek", "Yürürlük ve son güncelleme: 24 Aralık 2026", [
 ("Biz kimiz", "Bu politika, BrickBloom adıyla bireysel bir geliştirici tarafından yayımlanan <strong>{n}</strong> oyununun (“Oyun”) iOS (App Store) ve Android (Google Play) sürümlerini kapsar; veri sorumlusu bu geliştiricidir. İletişim: {m} · {w}"),
 ("Hesap yok", "Hesap ve kayıt yoktur. Adınızı, e-posta adresinizi veya telefon numaranızı hiç istemeyiz."),
 ("İlerleme ve yedek", "Oyun ilerlemesi cihazınızda saklanır. <strong>iOS:</strong> Yedek bir kopya Apple iCloud anahtar-değer depolamasına gönderilir; böylece aynı Apple Hesabıyla yeni bir cihazda geri gelebilir. <strong>Android:</strong> iCloud kullanılmaz. Android’in otomatik yedeklemesi açıksa kayıt Google hesabınıza yedeklenir; Oyunu yeniden kurduğunuzda ya da yeni telefona geçtiğinizde geri gelebilir. Yedeği Android ayarlarından kapatabilirsiniz. Sahiplendirme kartı paylaşırsanız kart yalnızca sistemin paylaşım penceresinde seçtiğiniz uygulamaya gider. Brick Bloom bu verileri görmez; sunucumuz yoktur."),
 ("Game Center (iOS)", "iOS’ta Game Center ile iki sıralama tablosu (toplam sahiplendirme ve barınak yıldızı) ve başarımlar sunulur. Bu, Apple’ın hizmetidir ve Apple’ın gizlilik politikasına tabidir. Android sürümünde şu anda sıralama tablosu ya da başarım hizmeti yoktur; Google Play Games kullanılmaz."),
 ("Bildirimler", "Bildirimler yalnızca cihazınızda yerel olarak planlanan hatırlatmalardır; izin, ilk sahiplendirmeden sonra bir kez sorulur. Sunucuya hiçbir şey gönderilmez. iOS’ta ve Android’de aynı biçimde çalışır; Android bu izni 13. sürümden itibaren sorar."),
 ("Reklamlar", "Oyun, Google AdMob ve uyumlulaştırma üzerinden Unity Ads reklamları gösterir. Reklam kimliğiniz (IDFA) yalnızca iOS izin penceresinde izin verirseniz kullanılır; vermezseniz kişiselleştirilmemiş reklam gösterilir. Android’de takip izni penceresi yoktur; Google AdMob, Unity Ads ve Firebase Android reklam kimliğini (AD_ID izni) okuyabilir. Bu kimliği Android Ayarlar › Gizlilik › Reklamlar bölümünden sıfırlayabilir ya da silebilirsiniz (yol cihaza göre değişebilir). AEA, Birleşik Krallık ve İsviçre’de Google’ın onay formu (UMP) gösterilir; tercihinizi Oyunda {s} › {a} bölümünden değiştirebilirsiniz. Reklamlar isteğe bağlı ödüllü reklamlar (ör. bağışı ikiye katlama, daha hızlı yürüme, nadir bir hayvan çağırma, anında açma, çevrimdışı kazancı ikiye katlama) ve yeni bölgeler açıldıktan sonra sınırlı sayıda geçiş reklamıdır; {k} satın alımları geçiş reklamlarını kaldırır, isteğe bağlı ödüllü reklamlar kalır."),
 ("Satın almalar", "Satın almalar iOS’ta Apple (App Store), Android’de Google Play Faturalandırma üzerinden yapılır. RevenueCat, satın aldığınızı doğrulamak için anonim bir uygulama kullanıcı kimliğini ve satın alma makbuzunu işler. Ödeme bilgilerinizi hiç görmeyiz."),
 ("Kullanım istatistikleri", "Google Firebase Analytics ile anonim kullanım istatistikleri (ör. bir hayvanın sahiplendirilmesi veya yeni bir bölgenin açılması) toplanabilir."),
 ("Çocuklar", "Oyun çocuklara yönelik değildir, ancak içeriği herkese uygundur. Reklam içerik sınırı en düşük düzeye (G) ayarlıdır."),
 ("Seçenekleriniz", "Takip (iOS): {t}. Reklam kimliği (Android): Android Ayarlar › Gizlilik › Reklamlar. Reklamlar: Oyunda {s} › {a}. Soru ve talepler: {m}."),
 ("Üçüncü taraf gizlilik politikaları", "{l}"),
], [
 ("Bize ulaşın", "Doğrudan {ms} adresine yazabilirsiniz ya da Oyunda {s} › {d} düğmesine dokunabilirsiniz."),
 ("Bir hayvanı nasıl kurtarırım?", "Elinizde mama varken sahipsiz bir hayvanın yanına yürüyün ve güven halkası dolana kadar orada durun. Hayvan sizi veterinere kadar takip eder."),
 ("Yokken bağışlarım nerede?", "Siz yokken bağışlar bir sınıra kadar birikir. Geri döndüğünüzde toplayabilirsiniz."),
 ("Satın alımlarımı geri yükleme", "{s} › {r} düğmesine dokunun. Satın alımlar aynı Apple hesabıyla her cihazda geri gelir."),
 ("Reklam tercihleri", "Oyunda {s} › {a} (onay gereken bölgelerde görünür) ve {t}. Bir reklam gösterildikten sonra {s} içinde {b} düğmesi de belirir."),
 ("Gizlilik", "{p}"),
])

T["en"] = ("Privacy Policy", "Support", "Effective date and last updated: 24 December 2026", [
 ("Who we are", "This policy covers the game <strong>{n}</strong> (the “Game”) on iOS (App Store) and Android (Google Play), published as BrickBloom by an individual developer, who is the data controller. Contact: {m} · {w}"),
 ("No accounts", "No accounts and no sign-up. We never ask for your name, e-mail address or phone number."),
 ("Progress and backup", "Your progress is saved on your device. <strong>iOS:</strong> a backup copy goes to Apple iCloud key-value storage, so it can come back on a new device with the same Apple Account. <strong>Android:</strong> iCloud is not used. If Android’s automatic backup is on, your save is backed up to your Google account and can come back when you reinstall the Game or move to a new phone. You can turn backup off in Android Settings. If you share an adoption card, it goes only to the app you choose in the system share sheet. Brick Bloom cannot see this data; we run no servers."),
 ("Game Center (iOS)", "On iOS, Game Center provides two leaderboards (total adoptions and shelter stars) and achievements. It is an Apple service under Apple’s privacy policy. The Android version currently has no leaderboard or achievement service; Google Play Games is not used."),
 ("Notifications", "Reminders are local notifications scheduled on your device; the permission is asked once, after your first adoption. Nothing is sent to a server. This works the same way on iOS and Android; Android asks for this permission from version 13 on."),
 ("Ads", "The Game shows ads from Google AdMob, and from Unity Ads through mediation. Your advertising identifier (IDFA) is used only if you allow it in the iOS tracking prompt; otherwise non-personalized ads are shown. There is no tracking prompt on Android; Google AdMob, Unity Ads and Firebase may read the Android advertising ID (AD_ID permission). You can reset or delete it in Android Settings › Privacy › Ads (the path may vary by device). In the EEA, the UK and Switzerland, Google’s consent form (UMP) is shown, and you can change your choice in the Game under {s} › {a}. Ads are optional rewarded ads (for example double donations, faster walking, calling a rare animal, instant unlock or double offline earnings) and a limited number of interstitials after opening new areas; the {k} purchases remove the interstitials, while optional rewarded ads stay."),
 ("Purchases", "Purchases are handled by Apple (App Store) on iOS and by Google Play Billing on Android. RevenueCat processes an anonymous app user ID and the purchase receipt to verify what you bought. We never see your payment details."),
 ("Usage statistics", "Google Firebase Analytics may collect anonymous usage statistics (for example, an animal adopted or a new area opened)."),
 ("Children", "The Game is not directed at children, but its content is suitable for everyone. The ad content rating is set to the lowest level (G)."),
 ("Your choices", "Tracking (iOS): {t}. Advertising ID (Android): Android Settings › Privacy › Ads. Ads: {s} › {a} in the Game. Questions or requests: {m}."),
 ("Third-party privacy policies", "{l}"),
], [
 ("Contact us", "Write to {ms} any time, or tap {s} › {d} in the Game."),
 ("How do I rescue an animal?", "Walk close to a stray animal while carrying kibble, and stay there until the trust ring fills. Then it follows you to the vet."),
 ("I was away, where are my donations?", "Donations pile up while you are away, up to a limit. Collect them when you come back."),
 ("Restoring purchases", "Tap {s} › {r}. Purchases come back on any device with the same Apple Account."),
 ("Ad preferences", "In the Game: {s} › {a} (shown where consent is required), and {t}. After an ad has been shown, {b} also appears in {s}."),
 ("Privacy", "{p}"),
])

T["de"] = ("Datenschutzerklärung", "Support", "Gültig ab und zuletzt aktualisiert: 24. Dezember 2026", [
 ("Wer wir sind", "Diese Erklärung gilt für das Spiel <strong>{n}</strong> („Spiel“) unter iOS (App Store) und Android (Google Play), das unter dem Namen BrickBloom von einem Einzelentwickler veröffentlicht wird; dieser ist Verantwortlicher. Kontakt: {m} · {w}"),
 ("Keine Konten", "Keine Konten, keine Registrierung. Wir fragen nie nach Name, E-Mail-Adresse oder Telefonnummer."),
 ("Fortschritt und Sicherung", "Dein Fortschritt wird auf deinem Gerät gespeichert. <strong>iOS:</strong> Eine Sicherungskopie liegt im Schlüssel-Wert-Speicher von Apple iCloud, damit sie mit demselben Apple-Account auf einem neuen Gerät zurückkommen kann. <strong>Android:</strong> iCloud wird nicht verwendet. Ist die automatische Sicherung von Android eingeschaltet, wird dein Spielstand in deinem Google-Konto gesichert und kann nach einer Neuinstallation oder auf einem neuen Telefon zurückkommen. Die Sicherung kannst du in den Android-Einstellungen ausschalten. Wenn du eine Adoptionskarte teilst, geht sie nur an die App, die du im Teilen-Menü des Systems auswählst. Brick Bloom sieht diese Daten nicht; wir betreiben keine Server."),
 ("Game Center (iOS)", "Unter iOS bietet Game Center zwei Bestenlisten (Adoptionen insgesamt und Tierheim-Sterne) und Erfolge. Es ist ein Dienst von Apple, für den die Datenschutzerklärung von Apple gilt. Die Android-Version hat derzeit keinen Bestenlisten- oder Erfolgsdienst; Google Play Games wird nicht verwendet."),
 ("Mitteilungen", "Erinnerungen sind lokale Mitteilungen, die auf deinem Gerät geplant werden; die Erlaubnis wird einmal erfragt, nach deiner ersten Adoption. Es wird nichts an einen Server gesendet. Das funktioniert unter iOS und Android gleich; Android fragt diese Erlaubnis ab Version 13 ab."),
 ("Werbung", "Das Spiel zeigt Werbung von Google AdMob und über die Vermittlung von Unity Ads. Deine Werbe-ID (IDFA) wird nur verwendet, wenn du in der iOS-Abfrage zum Tracking zustimmst; sonst wird nicht personalisierte Werbung gezeigt. Unter Android gibt es keine Tracking-Abfrage; Google AdMob, Unity Ads und Firebase können die Android-Werbe-ID (Berechtigung AD_ID) auslesen. Du kannst sie unter Android-Einstellungen › Datenschutz › Werbung zurücksetzen oder löschen (der Pfad kann je nach Gerät abweichen). Im EWR, im Vereinigten Königreich und in der Schweiz erscheint das Einwilligungsformular von Google (UMP); deine Wahl kannst du im Spiel unter {s} › {a} ändern. Es gibt freiwillige Prämienvideos (z. B. doppelte Spenden, schnelleres Laufen, ein seltenes Tier rufen, sofort freischalten, doppelter Offline-Ertrag) und eine begrenzte Zahl von Zwischenanzeigen nach dem Öffnen neuer Bereiche; die Käufe {k} blenden die Zwischenanzeigen aus, die freiwilligen Prämienvideos bleiben."),
 ("Käufe", "Käufe laufen unter iOS über Apple (App Store) und unter Android über Google Play Billing. RevenueCat verarbeitet eine anonyme App-Nutzer-ID und den Kaufbeleg, um deinen Kauf zu prüfen. Deine Zahlungsdaten sehen wir nie."),
 ("Nutzungsstatistik", "Mit Google Firebase Analytics können anonyme Nutzungsstatistiken erfasst werden (z. B. ein adoptiertes Tier oder ein geöffneter neuer Bereich)."),
 ("Kinder", "Das Spiel richtet sich nicht an Kinder, ist inhaltlich aber für alle geeignet. Die Altersfreigabe für Werbeinhalte ist auf die niedrigste Stufe (G) gesetzt."),
 ("Deine Optionen", "Tracking (iOS): {t}. Werbe-ID (Android): Android-Einstellungen › Datenschutz › Werbung. Werbung: {s} › {a} im Spiel. Fragen oder Anliegen: {m}."),
 ("Datenschutzerklärungen Dritter", "{l}"),
], [
 ("Kontakt", "Schreib uns jederzeit an {ms} oder tippe im Spiel auf {s} › {d}."),
 ("Wie rette ich ein Tier?", "Geh mit Futter in der Hand nah an ein streunendes Tier heran und bleib dort, bis sich der Vertrauensring füllt. Dann folgt es dir zum Tierarzt."),
 ("Ich war weg, wo sind meine Spenden?", "Spenden sammeln sich an, während du weg bist, bis zu einer Obergrenze. Hol sie dir ab, wenn du zurückkommst."),
 ("Käufe wiederherstellen", "Tippe auf {s} › {r}. Käufe kehren mit demselben Apple-Account auf jedem Gerät zurück."),
 ("Werbeeinstellungen", "Im Spiel: {s} › {a} (wird angezeigt, wo eine Einwilligung nötig ist) sowie {t}. Nachdem eine Werbung gezeigt wurde, erscheint in {s} auch {b}."),
 ("Datenschutz", "{p}"),
])

T["es"] = ("Política de privacidad", "Soporte", "Fecha de entrada en vigor y última actualización: 24 de diciembre de 2026", [
 ("Quiénes somos", "Esta política cubre el juego <strong>{n}</strong> (el «Juego») en iOS (App Store) y Android (Google Play), publicado como BrickBloom por un desarrollador individual, que es el responsable del tratamiento. Contacto: {m} · {w}"),
 ("Sin cuentas", "No hay cuentas ni registro. Nunca pedimos tu nombre, correo electrónico ni teléfono."),
 ("Progreso y copia de seguridad", "Tu progreso se guarda en tu dispositivo. <strong>iOS:</strong> una copia de seguridad va al almacenamiento de clave-valor de Apple iCloud, para que pueda volver a un dispositivo nuevo con la misma cuenta de Apple. <strong>Android:</strong> no se usa iCloud. Si la copia de seguridad automática de Android está activada, tu partida se guarda en tu cuenta de Google y puede volver al reinstalar el Juego o al cambiar de teléfono. Puedes desactivar la copia en los Ajustes de Android. Si compartes una tarjeta de adopción, solo va a la app que elijas en el menú de compartir del sistema. Brick Bloom no ve estos datos; no tenemos servidores."),
 ("Game Center (iOS)", "En iOS, Game Center ofrece dos clasificaciones (adopciones totales y estrellas del refugio) y logros. Es un servicio de Apple sujeto a su política de privacidad. La versión de Android no tiene por ahora ningún servicio de clasificación ni de logros; no se usa Google Play Games."),
 ("Notificaciones", "Los recordatorios son notificaciones locales programadas en tu dispositivo; el permiso se pide una sola vez, tras tu primera adopción. No se envía nada a ningún servidor. Funciona igual en iOS y Android; Android pide este permiso a partir de la versión 13."),
 ("Anuncios", "El Juego muestra anuncios de Google AdMob y, mediante mediación, de Unity Ads. Tu identificador de publicidad (IDFA) solo se usa si lo permites en el aviso de seguimiento de iOS; si no, se muestran anuncios no personalizados. En Android no hay aviso de seguimiento; Google AdMob, Unity Ads y Firebase pueden leer el ID de publicidad de Android (permiso AD_ID). Puedes restablecerlo o eliminarlo en Ajustes de Android › Privacidad › Anuncios (la ruta puede variar según el dispositivo). En el EEE, el Reino Unido y Suiza se muestra el formulario de consentimiento de Google (UMP) y puedes cambiar tu elección en el Juego, en {s} › {a}. Los anuncios son recompensados y opcionales (por ejemplo, donaciones dobles, caminar más rápido, llamar a un animal raro, desbloqueo inmediato o el doble de ganancias sin conexión), más un número limitado de anuncios intersticiales tras abrir nuevas zonas; las compras {k} eliminan los intersticiales, y los anuncios recompensados opcionales se mantienen."),
 ("Compras", "Las compras las gestiona Apple (App Store) en iOS y Google Play Billing en Android. RevenueCat procesa un ID de usuario anónimo de la app y el recibo de compra para verificar lo que compraste. Nunca vemos tus datos de pago."),
 ("Estadísticas de uso", "Google Firebase Analytics puede recoger estadísticas de uso anónimas (por ejemplo, un animal adoptado o una zona nueva abierta)."),
 ("Menores", "El Juego no está dirigido a menores, pero su contenido es apto para todos. La clasificación de contenido de los anuncios está en el nivel más bajo (G)."),
 ("Tus opciones", "Seguimiento (iOS): {t}. ID de publicidad (Android): Ajustes de Android › Privacidad › Anuncios. Anuncios: {s} › {a} en el Juego. Preguntas o solicitudes: {m}."),
 ("Políticas de privacidad de terceros", "{l}"),
], [
 ("Contacto", "Escríbenos cuando quieras a {ms} o toca {s} › {d} en el Juego."),
 ("¿Cómo rescato a un animal?", "Acércate a un animal callejero llevando comida y quédate hasta que se llene el anillo de confianza. Entonces te seguirá hasta el veterinario."),
 ("He estado fuera, ¿dónde están mis donaciones?", "Las donaciones se acumulan mientras no estás, hasta un límite. Recógelas cuando vuelvas."),
 ("Restaurar compras", "Toca {s} › {r}. Las compras vuelven en cualquier dispositivo con la misma cuenta de Apple."),
 ("Preferencias de anuncios", "En el Juego: {s} › {a} (aparece donde se requiere consentimiento), y {t}. Después de mostrarse un anuncio, también aparece {b} en {s}."),
 ("Privacidad", "{p}"),
])

T["fr"] = ("Politique de confidentialité", "Assistance", "Date d’entrée en vigueur et dernière mise à jour : 24 décembre 2026", [
 ("Qui sommes-nous", "Cette politique couvre le jeu <strong>{n}</strong> (le « Jeu ») sur iOS (App Store) et Android (Google Play), publié sous le nom BrickBloom par un développeur indépendant, responsable du traitement. Contact : {m} · {w}"),
 ("Aucun compte", "Pas de compte ni d’inscription. Nous ne demandons jamais ton nom, ton e-mail ou ton numéro de téléphone."),
 ("Progression et sauvegarde", "Ta progression est enregistrée sur ton appareil. <strong>iOS :</strong> une copie de sauvegarde est envoyée vers le stockage clé-valeur d’Apple iCloud, pour pouvoir revenir sur un nouvel appareil avec le même compte Apple. <strong>Android :</strong> iCloud n’est pas utilisé. Si la sauvegarde automatique d’Android est activée, ta partie est sauvegardée dans ton compte Google et peut revenir quand tu réinstalles le Jeu ou changes de téléphone. Tu peux désactiver la sauvegarde dans les Paramètres Android. Si tu partages une carte d’adoption, elle va uniquement à l’app que tu choisis dans la fenêtre de partage du système. Brick Bloom ne voit pas ces données ; nous n’avons aucun serveur."),
 ("Game Center (iOS)", "Sur iOS, Game Center propose deux classements (adoptions au total et étoiles du refuge) et des succès. C’est un service d’Apple soumis à la politique de confidentialité d’Apple. La version Android n’a pour l’instant aucun service de classement ni de succès ; Google Play Jeux n’est pas utilisé."),
 ("Notifications", "Les rappels sont des notifications locales programmées sur ton appareil ; l’autorisation est demandée une seule fois, après ta première adoption. Rien n’est envoyé à un serveur. Cela fonctionne de la même façon sur iOS et Android ; Android demande cette autorisation à partir de la version 13."),
 ("Publicités", "Le Jeu affiche des publicités de Google AdMob et, par médiation, d’Unity Ads. Ton identifiant publicitaire (IDFA) n’est utilisé que si tu l’autorises dans la fenêtre de suivi d’iOS ; sinon, des publicités non personnalisées s’affichent. Sur Android, il n’y a pas de fenêtre de suivi ; Google AdMob, Unity Ads et Firebase peuvent lire l’identifiant publicitaire Android (autorisation AD_ID). Tu peux le réinitialiser ou le supprimer dans Paramètres Android › Confidentialité › Annonces (le chemin peut varier selon l’appareil). Dans l’EEE, au Royaume-Uni et en Suisse, le formulaire de consentement de Google (UMP) s’affiche, et tu peux changer ton choix dans le Jeu via {s} › {a}. Les publicités sont des vidéos récompensées facultatives (par exemple dons doublés, marche plus rapide, appel d’un animal rare, déblocage immédiat ou gains hors ligne doublés) et un nombre limité d’interstitielles après l’ouverture de nouvelles zones ; les achats {k} suppriment les interstitielles, les vidéos récompensées facultatives restent."),
 ("Achats", "Les achats passent par Apple (App Store) sur iOS et par Google Play Billing sur Android. RevenueCat traite un identifiant utilisateur anonyme et le reçu d’achat pour vérifier ce que tu as acheté. Nous ne voyons jamais tes informations de paiement."),
 ("Statistiques d’usage", "Google Firebase Analytics peut collecter des statistiques d’usage anonymes (par exemple, un animal adopté ou une nouvelle zone ouverte)."),
 ("Enfants", "Le Jeu ne s’adresse pas aux enfants, mais son contenu convient à tous. Le niveau de contenu publicitaire est réglé au minimum (G)."),
 ("Tes choix", "Suivi (iOS) : {t}. Identifiant publicitaire (Android) : Paramètres Android › Confidentialité › Annonces. Publicités : {s} › {a} dans le Jeu. Questions ou demandes : {m}."),
 ("Politiques de confidentialité des tiers", "{l}"),
], [
 ("Nous contacter", "Écris-nous à {ms} quand tu veux, ou touche {s} › {d} dans le Jeu."),
 ("Comment sauver un animal ?", "Approche-toi d’un animal errant avec de la nourriture et reste là jusqu’à ce que l’anneau de confiance se remplisse. Il te suivra alors jusque chez le vétérinaire."),
 ("J’étais absent, où sont mes dons ?", "Les dons s’accumulent pendant ton absence, jusqu’à une limite. Récupère-les à ton retour."),
 ("Restaurer les achats", "Touche {s} › {r}. Les achats reviennent sur tout appareil avec le même compte Apple."),
 ("Préférences publicitaires", "Dans le Jeu : {s} › {a} (affiché là où le consentement est requis), et {t}. Une fois qu’une pub a été affichée, {b} apparaît aussi dans {s}."),
 ("Confidentialité", "{p}"),
])

T["it"] = ("Informativa sulla privacy", "Assistenza", "In vigore e ultimo aggiornamento: 24 dicembre 2026", [
 ("Chi siamo", "Questa informativa riguarda il gioco <strong>{n}</strong> (il «Gioco») su iOS (App Store) e Android (Google Play), pubblicato come BrickBloom da uno sviluppatore indipendente, titolare del trattamento. Contatto: {m} · {w}"),
 ("Nessun account", "Nessun account e nessuna registrazione. Non chiediamo mai nome, e-mail o numero di telefono."),
 ("Progressi e backup", "I tuoi progressi sono salvati sul dispositivo. <strong>iOS:</strong> una copia di backup va nell’archivio chiave-valore di Apple iCloud, così può tornare su un nuovo dispositivo con lo stesso account Apple. <strong>Android:</strong> iCloud non viene usato. Se il backup automatico di Android è attivo, il salvataggio viene copiato nel tuo account Google e può tornare quando reinstalli il Gioco o passi a un nuovo telefono. Puoi disattivare il backup nelle Impostazioni Android. Se condividi una scheda di adozione, va solo all’app che scegli nel menu di condivisione del sistema. Brick Bloom non vede questi dati; non abbiamo server."),
 ("Game Center (iOS)", "Su iOS, Game Center offre due classifiche (adozioni totali e stelle del rifugio) e gli obiettivi. È un servizio Apple soggetto all’informativa sulla privacy di Apple. La versione Android al momento non ha alcun servizio di classifica o obiettivi; Google Play Giochi non viene usato."),
 ("Notifiche", "I promemoria sono notifiche locali programmate sul dispositivo; il permesso viene chiesto una sola volta, dopo la prima adozione. Non viene inviato nulla a un server. Funziona allo stesso modo su iOS e Android; Android chiede questo permesso dalla versione 13 in poi."),
 ("Pubblicità", "Il Gioco mostra annunci di Google AdMob e, tramite mediazione, di Unity Ads. L’identificatore pubblicitario (IDFA) è usato solo se lo consenti nella richiesta di tracciamento di iOS; altrimenti vengono mostrati annunci non personalizzati. Su Android non c’è alcuna richiesta di tracciamento; Google AdMob, Unity Ads e Firebase possono leggere l’ID pubblicità di Android (permesso AD_ID). Puoi reimpostarlo o eliminarlo in Impostazioni Android › Privacy › Annunci (il percorso può variare a seconda del dispositivo). Nello SEE, nel Regno Unito e in Svizzera compare il modulo di consenso di Google (UMP) e puoi cambiare la scelta nel Gioco in {s} › {a}. Gli annunci sono video con premio facoltativi (ad esempio donazioni doppie, camminata più veloce, richiamo di un animale raro, sblocco immediato o guadagni offline doppi) e un numero limitato di intersiziali dopo l’apertura di nuove aree; gli acquisti {k} rimuovono gli intersiziali, mentre i video con premio facoltativi restano."),
 ("Acquisti", "Gli acquisti sono gestiti da Apple (App Store) su iOS e da Google Play Billing su Android. RevenueCat elabora un ID utente anonimo dell’app e la ricevuta d’acquisto per verificare ciò che hai comprato. Non vediamo mai i tuoi dati di pagamento."),
 ("Statistiche d’uso", "Google Firebase Analytics può raccogliere statistiche d’uso anonime (ad esempio un animale adottato o una nuova area aperta)."),
 ("Minori", "Il Gioco non è rivolto ai bambini, ma i contenuti sono adatti a tutti. La classificazione dei contenuti pubblicitari è impostata al livello più basso (G)."),
 ("Le tue scelte", "Tracciamento (iOS): {t}. ID pubblicità (Android): Impostazioni Android › Privacy › Annunci. Pubblicità: {s} › {a} nel Gioco. Domande o richieste: {m}."),
 ("Informative di terze parti", "{l}"),
], [
 ("Contattaci", "Scrivici quando vuoi a {ms} o tocca {s} › {d} nel Gioco."),
 ("Come salvo un animale?", "Avvicinati a un animale randagio portando le crocchette e resta lì finché l’anello della fiducia non si riempie. Poi ti seguirà dal veterinario."),
 ("Ero via, dove sono le mie donazioni?", "Le donazioni si accumulano mentre sei via, fino a un limite. Raccoglile quando torni."),
 ("Ripristinare gli acquisti", "Tocca {s} › {r}. Gli acquisti tornano su qualsiasi dispositivo con lo stesso account Apple."),
 ("Preferenze pubblicità", "Nel Gioco: {s} › {a} (visibile dove serve il consenso), e {t}. Dopo che è stata mostrata una pubblicità, in {s} compare anche {b}."),
 ("Privacy", "{p}"),
])

T["pt"] = ("Política de Privacidade", "Suporte", "Data de vigência e última atualização: 24 de dezembro de 2026", [
 ("Quem somos", "Esta política cobre o jogo <strong>{n}</strong> (o “Jogo”) no iOS (App Store) e no Android (Google Play), publicado como BrickBloom por um desenvolvedor individual, que é o controlador dos dados. Contato: {m} · {w}"),
 ("Sem contas", "Sem contas e sem cadastro. Nunca pedimos seu nome, e-mail ou telefone."),
 ("Progresso e backup", "Seu progresso fica salvo no seu aparelho. <strong>iOS:</strong> uma cópia de backup vai para o armazenamento de chave-valor do Apple iCloud, para poder voltar em um aparelho novo com o mesmo ID Apple. <strong>Android:</strong> o iCloud não é usado. Se o backup automático do Android estiver ativado, seu progresso é salvo na sua conta Google e pode voltar quando você reinstalar o Jogo ou trocar de celular. Você pode desativar o backup nas Configurações do Android. Se você compartilhar um cartão de adoção, ele vai apenas para o app que você escolher no menu de compartilhamento do sistema. A Brick Bloom não vê esses dados; não temos servidores."),
 ("Game Center (iOS)", "No iOS, o Game Center oferece dois rankings (total de adoções e estrelas do abrigo) e conquistas. É um serviço da Apple sujeito à política de privacidade da Apple. A versão para Android não tem, por enquanto, nenhum serviço de ranking ou conquistas; o Google Play Games não é usado."),
 ("Notificações", "Os lembretes são notificações locais agendadas no seu aparelho; a permissão é pedida uma única vez, após a sua primeira adoção. Nada é enviado a um servidor. Funciona da mesma forma no iOS e no Android; o Android pede essa permissão a partir da versão 13."),
 ("Anúncios", "O Jogo exibe anúncios do Google AdMob e, por mediação, do Unity Ads. Seu identificador de publicidade (IDFA) só é usado se você permitir no aviso de rastreamento do iOS; caso contrário, são exibidos anúncios não personalizados. No Android não há aviso de rastreamento; o Google AdMob, o Unity Ads e o Firebase podem ler o ID de publicidade do Android (permissão AD_ID). Você pode redefini-lo ou excluí-lo em Configurações do Android › Privacidade › Anúncios (o caminho pode variar conforme o aparelho). No EEE, no Reino Unido e na Suíça, aparece o formulário de consentimento do Google (UMP), e você pode mudar a escolha no Jogo em {s} › {a}. Os anúncios são recompensados e opcionais (por exemplo, doações em dobro, andar mais rápido, chamar um animal raro, desbloqueio instantâneo ou ganhos offline em dobro), mais um número limitado de intersticiais após abrir novas áreas; as compras {k} removem os intersticiais, e os anúncios recompensados opcionais continuam."),
 ("Compras", "As compras são feitas pela Apple (App Store) no iOS e pelo Google Play Billing no Android. A RevenueCat processa um ID de usuário anônimo do app e o recibo de compra para verificar o que você comprou. Nunca vemos seus dados de pagamento."),
 ("Estatísticas de uso", "O Google Firebase Analytics pode coletar estatísticas de uso anônimas (por exemplo, um animal adotado ou uma nova área aberta)."),
 ("Crianças", "O Jogo não é voltado a crianças, mas seu conteúdo é adequado a todos. A classificação de conteúdo dos anúncios está no nível mais baixo (G)."),
 ("Suas escolhas", "Rastreamento (iOS): {t}. ID de publicidade (Android): Configurações do Android › Privacidade › Anúncios. Anúncios: {s} › {a} no Jogo. Dúvidas ou pedidos: {m}."),
 ("Políticas de privacidade de terceiros", "{l}"),
], [
 ("Fale conosco", "Escreva para {ms} quando quiser, ou toque em {s} › {d} no Jogo."),
 ("Como resgato um animal?", "Chegue perto de um animal de rua carregando ração e fique ali até o círculo de confiança encher. Aí ele segue você até o veterinário."),
 ("Fiquei fora, onde estão minhas doações?", "As doações se acumulam enquanto você está fora, até um limite. Colete-as quando voltar."),
 ("Restaurar compras", "Toque em {s} › {r}. As compras voltam em qualquer aparelho com o mesmo ID Apple."),
 ("Preferências de anúncios", "No Jogo: {s} › {a} (aparece onde o consentimento é exigido) e {t}. Depois que um anúncio é exibido, {b} também aparece em {s}."),
 ("Privacidade", "{p}"),
])

T["nl"] = ("Privacybeleid", "Ondersteuning", "Ingangsdatum en laatst bijgewerkt: 24 december 2026", [
 ("Wie wij zijn", "Dit beleid geldt voor de game <strong>{n}</strong> (de “Game”) op iOS (App Store) en Android (Google Play), uitgebracht als BrickBloom door een individuele ontwikkelaar, die de verwerkingsverantwoordelijke is. Contact: {m} · {w}"),
 ("Geen accounts", "Geen accounts en geen registratie. We vragen nooit om je naam, e-mailadres of telefoonnummer."),
 ("Voortgang en back-up", "Je voortgang wordt op je apparaat opgeslagen. <strong>iOS:</strong> een back-up gaat naar de key-value-opslag van Apple iCloud, zodat die met hetzelfde Apple-account op een nieuw apparaat kan terugkomen. <strong>Android:</strong> iCloud wordt niet gebruikt. Als de automatische back-up van Android aanstaat, wordt je voortgang in je Google-account opgeslagen en kan die terugkomen als je de Game opnieuw installeert of overstapt op een nieuwe telefoon. Je kunt de back-up uitzetten in de Android-instellingen. Als je een adoptiekaart deelt, gaat die alleen naar de app die je in het deelmenu van het systeem kiest. Brick Bloom ziet deze gegevens niet; we hebben geen servers."),
 ("Game Center (iOS)", "Op iOS biedt Game Center twee ranglijsten (totaal aantal adopties en asielsterren) en prestaties. Het is een dienst van Apple die onder het privacybeleid van Apple valt. De Android-versie heeft op dit moment geen ranglijst- of prestatiedienst; Google Play Games wordt niet gebruikt."),
 ("Meldingen", "Herinneringen zijn lokale meldingen die op je apparaat worden gepland; de toestemming wordt één keer gevraagd, na je eerste adoptie. Er wordt niets naar een server gestuurd. Dit werkt op iOS en Android hetzelfde; Android vraagt deze toestemming vanaf versie 13."),
 ("Advertenties", "De Game toont advertenties van Google AdMob en via bemiddeling van Unity Ads. Je advertentie-ID (IDFA) wordt alleen gebruikt als je dat toestaat in het iOS-trackingverzoek; anders zie je niet-gepersonaliseerde advertenties. Op Android is er geen trackingverzoek; Google AdMob, Unity Ads en Firebase kunnen de advertentie-ID van Android lezen (toestemming AD_ID). Je kunt die resetten of verwijderen via Android-instellingen › Privacy › Advertenties (het pad kan per apparaat verschillen). In de EER, het Verenigd Koninkrijk en Zwitserland verschijnt het toestemmingsformulier van Google (UMP); je kunt je keuze in de Game wijzigen onder {s} › {a}. Het zijn optionele beloningsadvertenties (bijvoorbeeld dubbele donaties, sneller lopen, een zeldzaam dier oproepen, direct ontgrendelen of dubbele offline-opbrengst) en een beperkt aantal tussenadvertenties na het openen van nieuwe gebieden; de aankopen {k} halen de tussenadvertenties weg, de optionele beloningsadvertenties blijven."),
 ("Aankopen", "Aankopen lopen op iOS via Apple (App Store) en op Android via Google Play Billing. RevenueCat verwerkt een anonieme app-gebruikers-ID en het aankoopbewijs om te controleren wat je hebt gekocht. We zien nooit je betaalgegevens."),
 ("Gebruiksstatistieken", "Google Firebase Analytics kan anonieme gebruiksstatistieken verzamelen (bijvoorbeeld een geadopteerd dier of een geopend nieuw gebied)."),
 ("Kinderen", "De Game is niet gericht op kinderen, maar de inhoud is geschikt voor iedereen. De inhoudsclassificatie voor advertenties staat op het laagste niveau (G)."),
 ("Jouw keuzes", "Tracking (iOS): {t}. Advertentie-ID (Android): Android-instellingen › Privacy › Advertenties. Advertenties: {s} › {a} in de Game. Vragen of verzoeken: {m}."),
 ("Privacybeleid van derden", "{l}"),
], [
 ("Contact", "Mail ons altijd via {ms}, of tik in de Game op {s} › {d}."),
 ("Hoe red ik een dier?", "Loop met brokjes in je hand naar een zwerfdier toe en blijf staan tot de vertrouwensring vol is. Dan volgt het je naar de dierenarts."),
 ("Ik was weg, waar zijn mijn donaties?", "Donaties stapelen zich op terwijl je weg bent, tot een limiet. Haal ze op als je terugkomt."),
 ("Aankopen herstellen", "Tik op {s} › {r}. Aankopen komen terug op elk apparaat met hetzelfde Apple-account."),
 ("Advertentievoorkeuren", "In de Game: {s} › {a} (zichtbaar waar toestemming vereist is), en {t}. Nadat een advertentie is getoond, verschijnt ook {b} in {s}."),
 ("Privacy", "{p}"),
])

T["pl"] = ("Polityka prywatności", "Pomoc", "Data wejścia w życie i ostatniej aktualizacji: 24 grudnia 2026", [
 ("Kim jesteśmy", "Polityka dotyczy gry <strong>{n}</strong> („Gra”) na iOS (App Store) i Androida (Google Play), wydawanej jako BrickBloom przez indywidualnego dewelopera, który jest administratorem danych. Kontakt: {m} · {w}"),
 ("Bez kont", "Bez kont i rejestracji. Nigdy nie prosimy o imię, adres e-mail ani numer telefonu."),
 ("Postępy i kopia zapasowa", "Twoje postępy są zapisywane na urządzeniu. <strong>iOS:</strong> kopia zapasowa trafia do magazynu klucz-wartość Apple iCloud, dzięki czemu może wrócić na nowym urządzeniu z tym samym kontem Apple. <strong>Android:</strong> iCloud nie jest używany. Jeśli automatyczna kopia zapasowa Androida jest włączona, zapis gry trafia na Twoje konto Google i może wrócić po ponownej instalacji Gry lub na nowym telefonie. Kopię zapasową możesz wyłączyć w Ustawieniach Androida. Jeśli udostępnisz kartę adopcji, trafi ona tylko do aplikacji wybranej w systemowym oknie udostępniania. Brick Bloom nie widzi tych danych; nie mamy serwerów."),
 ("Game Center (iOS)", "Na iOS Game Center udostępnia dwie tabele wyników (łączna liczba adopcji i gwiazdki schroniska) i osiągnięcia. To usługa Apple objęta polityką prywatności Apple. Wersja na Androida nie ma obecnie usługi tabel wyników ani osiągnięć; Google Play Games nie jest używane."),
 ("Powiadomienia", "Przypomnienia to powiadomienia lokalne planowane na urządzeniu; zgoda jest pytana raz, po pierwszej adopcji. Nic nie jest wysyłane na serwer. Na iOS i Androidzie działa to tak samo; Android pyta o tę zgodę od wersji 13."),
 ("Reklamy", "Gra wyświetla reklamy Google AdMob oraz, przez mediację, Unity Ads. Identyfikator reklamowy (IDFA) jest używany tylko wtedy, gdy zezwolisz w oknie śledzenia iOS; w przeciwnym razie pokazujemy reklamy niespersonalizowane. Na Androidzie nie ma okna śledzenia; Google AdMob, Unity Ads i Firebase mogą odczytywać identyfikator wyświetlania reklam Androida (uprawnienie AD_ID). Możesz go zresetować lub usunąć w Ustawienia Androida › Prywatność › Reklamy (ścieżka może się różnić zależnie od urządzenia). W EOG, Wielkiej Brytanii i Szwajcarii wyświetlany jest formularz zgody Google (UMP), a wybór możesz zmienić w Grze w {s} › {a}. To opcjonalne reklamy z nagrodą (np. podwójne darowizny, szybszy chód, przywołanie rzadkiego zwierzaka, natychmiastowe odblokowanie, podwójne zyski offline) oraz ograniczona liczba reklam pełnoekranowych po otwarciu nowych obszarów; zakupy {k} usuwają reklamy pełnoekranowe, a opcjonalne reklamy z nagrodą zostają."),
 ("Zakupy", "Zakupy obsługuje Apple (App Store) na iOS i Google Play Billing na Androidzie. RevenueCat przetwarza anonimowy identyfikator użytkownika aplikacji i potwierdzenie zakupu, by zweryfikować, co kupiono. Nigdy nie widzimy Twoich danych płatniczych."),
 ("Statystyki użycia", "Google Firebase Analytics może zbierać anonimowe statystyki użycia (np. adopcję zwierzaka lub otwarcie nowego obszaru)."),
 ("Dzieci", "Gra nie jest skierowana do dzieci, ale jej treść jest odpowiednia dla wszystkich. Ocena treści reklam jest ustawiona na najniższy poziom (G)."),
 ("Twoje wybory", "Śledzenie (iOS): {t}. Identyfikator reklamowy (Android): Ustawienia Androida › Prywatność › Reklamy. Reklamy: {s} › {a} w Grze. Pytania lub prośby: {m}."),
 ("Polityki prywatności stron trzecich", "{l}"),
], [
 ("Kontakt", "Pisz do nas w każdej chwili: {ms}, albo wybierz w Grze {s} › {d}."),
 ("Jak uratować zwierzaka?", "Podejdź do bezdomnego zwierzaka z karmą w ręku i zostań przy nim, aż wypełni się krąg zaufania. Wtedy pójdzie za Tobą do weterynarza."),
 ("Mnie nie było, gdzie są moje darowizny?", "Darowizny gromadzą się, gdy Cię nie ma, do pewnego limitu. Odbierz je po powrocie."),
 ("Przywracanie zakupów", "Wybierz {s} › {r}. Zakupy wracają na każdym urządzeniu z tym samym kontem Apple."),
 ("Ustawienia reklam", "W Grze: {s} › {a} (widoczne tam, gdzie wymagana jest zgoda) oraz {t}. Gdy wyświetli się reklama, w {s} pojawia się też {b}."),
 ("Prywatność", "{p}"),
])

T["ru"] = ("Политика конфиденциальности", "Поддержка", "Дата вступления в силу и последнего обновления: 24 декабря 2026 г.", [
 ("Кто мы", "Эта политика относится к игре <strong>{n}</strong> («Игра») для iOS (App Store) и Android (Google Play), которую под именем BrickBloom издаёт независимый разработчик; он является оператором данных. Контакты: {m} · {w}"),
 ("Без аккаунтов", "Нет ни аккаунтов, ни регистрации. Мы никогда не спрашиваем имя, e-mail или номер телефона."),
 ("Прогресс и резервная копия", "Прогресс хранится на вашем устройстве. <strong>iOS:</strong> резервная копия отправляется в хранилище «ключ-значение» Apple iCloud, чтобы вернуться на новом устройстве с тем же Apple ID. <strong>Android:</strong> iCloud не используется. Если включено автоматическое резервное копирование Android, сохранение копируется в ваш аккаунт Google и может вернуться после переустановки Игры или на новом телефоне. Резервное копирование можно отключить в настройках Android. Если вы делитесь карточкой о пристроенном животном, она отправляется только в приложение, выбранное вами в системном меню «Поделиться». Brick Bloom не видит эти данные; у нас нет серверов."),
 ("Game Center (iOS)", "На iOS Game Center даёт две таблицы лидеров (всего пристроено животных и звёзды приюта) и достижения. Это сервис Apple, на который распространяется политика конфиденциальности Apple. В версии для Android сейчас нет сервиса таблиц лидеров и достижений; Google Play Игры не используются."),
 ("Уведомления", "Напоминания — это локальные уведомления, которые планируются на устройстве; разрешение спрашивается один раз, после первого пристроенного животного. Ничего не отправляется на сервер. На iOS и Android это работает одинаково; Android спрашивает это разрешение начиная с версии 13."),
 ("Реклама", "В Игре показывается реклама Google AdMob и, через медиацию, Unity Ads. Рекламный идентификатор (IDFA) используется, только если вы разрешите это в запросе iOS на отслеживание; иначе показывается неперсонализированная реклама. На Android нет запроса на отслеживание; Google AdMob, Unity Ads и Firebase могут считывать рекламный идентификатор Android (разрешение AD_ID). Его можно сбросить или удалить: Настройки Android › Конфиденциальность › Реклама (путь зависит от устройства). В ЕЭЗ, Великобритании и Швейцарии отображается форма согласия Google (UMP); выбор можно изменить в Игре: {s} › {a}. Это необязательная реклама за награду (например, двойные пожертвования, быстрая ходьба, вызов редкого животного, мгновенное открытие, двойной доход офлайн) и ограниченное число межстраничных объявлений после открытия новых зон; покупки {k} убирают межстраничную рекламу, необязательная реклама за награду остаётся."),
 ("Покупки", "Покупки проводит Apple (App Store) на iOS и Google Play Billing на Android. RevenueCat обрабатывает анонимный идентификатор пользователя приложения и чек покупки, чтобы подтвердить, что вы купили. Платёжные данные мы не видим."),
 ("Статистика использования", "Google Firebase Analytics может собирать анонимную статистику использования (например, что животное нашло дом или открылась новая зона)."),
 ("Дети", "Игра не предназначена для детей, но её содержание подходит всем. Рейтинг рекламного контента установлен на самый низкий уровень (G)."),
 ("Ваш выбор", "Отслеживание (iOS): {t}. Рекламный идентификатор (Android): Настройки Android › Конфиденциальность › Реклама. Реклама: {s} › {a} в Игре. Вопросы и запросы: {m}."),
 ("Политики конфиденциальности третьих сторон", "{l}"),
], [
 ("Связаться с нами", "Пишите нам в любое время: {ms}, или нажмите в Игре «{s} › {d}»."),
 ("Как спасти животное?", "Подойдите к бездомному животному с кормом в руках и оставайтесь рядом, пока не заполнится кольцо доверия. Тогда оно пойдёт за вами к ветеринару."),
 ("Меня не было, где мои пожертвования?", "Пока вас нет, пожертвования копятся до определённого предела. Заберите их, когда вернётесь."),
 ("Восстановление покупок", "Нажмите «{s} › {r}». Покупки возвращаются на любом устройстве с тем же Apple ID."),
 ("Настройки рекламы", "В Игре: {s} › {a} (показывается там, где требуется согласие), а также {t}. После показа рекламы в разделе «{s}» появляется и «{b}»."),
 ("Конфиденциальность", "{p}"),
])

T["id"] = ("Kebijakan Privasi", "Dukungan", "Berlaku dan terakhir diperbarui: 24 Desember 2026", [
 ("Siapa kami", "Kebijakan ini berlaku untuk game <strong>{n}</strong> (“Game”) di iOS (App Store) dan Android (Google Play), diterbitkan sebagai BrickBloom oleh pengembang individu yang menjadi pengendali data. Kontak: {m} · {w}"),
 ("Tanpa akun", "Tanpa akun dan tanpa pendaftaran. Kami tidak pernah meminta nama, e-mail, atau nomor teleponmu."),
 ("Progres dan cadangan", "Progresmu disimpan di perangkat. <strong>iOS:</strong> salinan cadangan dikirim ke penyimpanan key-value Apple iCloud, sehingga bisa kembali di perangkat baru dengan Akun Apple yang sama. <strong>Android:</strong> iCloud tidak digunakan. Jika pencadangan otomatis Android aktif, progresmu dicadangkan ke akun Google-mu dan bisa kembali saat kamu memasang ulang Game atau pindah ke ponsel baru. Pencadangan bisa dimatikan di Setelan Android. Jika kamu membagikan kartu adopsi, kartu itu hanya dikirim ke aplikasi yang kamu pilih di menu berbagi sistem. Brick Bloom tidak bisa melihat data ini; kami tidak punya server."),
 ("Game Center (iOS)", "Di iOS, Game Center menyediakan dua papan peringkat (total adopsi dan bintang penampungan) dan pencapaian. Ini layanan Apple yang tunduk pada kebijakan privasi Apple. Versi Android saat ini tidak memiliki layanan papan peringkat atau pencapaian; Google Play Games tidak digunakan."),
 ("Notifikasi", "Pengingat adalah notifikasi lokal yang dijadwalkan di perangkatmu; izinnya ditanyakan satu kali, setelah adopsi pertamamu. Tidak ada yang dikirim ke server. Cara kerjanya sama di iOS dan Android; Android meminta izin ini mulai versi 13."),
 ("Iklan", "Game menampilkan iklan dari Google AdMob dan, lewat mediasi, Unity Ads. ID iklan (IDFA) hanya dipakai jika kamu mengizinkannya di permintaan pelacakan iOS; jika tidak, iklan yang ditampilkan tidak dipersonalisasi. Di Android tidak ada permintaan pelacakan; Google AdMob, Unity Ads, dan Firebase dapat membaca ID iklan Android (izin AD_ID). Kamu bisa mereset atau menghapusnya di Setelan Android › Privasi › Iklan (jalurnya bisa berbeda tergantung perangkat). Di EEA, Inggris, dan Swiss, formulir persetujuan Google (UMP) ditampilkan, dan pilihanmu bisa diubah di Game lewat {s} › {a}. Iklan berupa iklan berhadiah yang opsional (misalnya donasi dua kali lipat, berjalan lebih cepat, memanggil hewan langka, buka kunci instan, atau pendapatan offline dua kali lipat) dan sejumlah terbatas iklan sela setelah membuka area baru; pembelian {k} menghapus iklan sela, sedangkan iklan berhadiah yang opsional tetap ada."),
 ("Pembelian", "Pembelian diproses oleh Apple (App Store) di iOS dan oleh Google Play Billing di Android. RevenueCat memproses ID pengguna aplikasi anonim dan bukti pembelian untuk memverifikasi apa yang kamu beli. Kami tidak pernah melihat data pembayaranmu."),
 ("Statistik penggunaan", "Google Firebase Analytics dapat mengumpulkan statistik penggunaan anonim (misalnya hewan yang diadopsi atau area baru yang dibuka)."),
 ("Anak-anak", "Game ini tidak ditujukan untuk anak-anak, tetapi isinya cocok untuk semua orang. Peringkat konten iklan diatur ke tingkat terendah (G)."),
 ("Pilihanmu", "Pelacakan (iOS): {t}. ID iklan (Android): Setelan Android › Privasi › Iklan. Iklan: {s} › {a} di Game. Pertanyaan atau permintaan: {m}."),
 ("Kebijakan privasi pihak ketiga", "{l}"),
], [
 ("Hubungi kami", "Tulis ke {ms} kapan saja, atau ketuk {s} › {d} di Game."),
 ("Bagaimana menyelamatkan hewan?", "Dekati hewan terlantar sambil membawa makanan, lalu tetaplah di dekatnya sampai lingkaran kepercayaan penuh. Setelah itu ia akan mengikutimu ke dokter hewan."),
 ("Saya pergi, di mana donasi saya?", "Donasi menumpuk selama kamu pergi, sampai batas tertentu. Ambil saat kamu kembali."),
 ("Memulihkan pembelian", "Ketuk {s} › {r}. Pembelian kembali di perangkat mana pun dengan Akun Apple yang sama."),
 ("Preferensi iklan", "Di Game: {s} › {a} (muncul di wilayah yang memerlukan persetujuan), dan {t}. Setelah sebuah iklan ditampilkan, {b} juga muncul di {s}."),
 ("Privasi", "{p}"),
])

T["vi"] = ("Chính sách quyền riêng tư", "Hỗ trợ", "Có hiệu lực và cập nhật lần cuối: 24 tháng 12, 2026", [
 ("Chúng tôi là ai", "Chính sách này áp dụng cho game <strong>{n}</strong> (“Game”) trên iOS (App Store) và Android (Google Play), được phát hành dưới tên BrickBloom bởi một nhà phát triển cá nhân, là bên kiểm soát dữ liệu. Liên hệ: {m} · {w}"),
 ("Không có tài khoản", "Không có tài khoản, không cần đăng ký. Chúng tôi không bao giờ hỏi tên, e-mail hay số điện thoại của bạn."),
 ("Tiến trình và sao lưu", "Tiến trình của bạn được lưu trên thiết bị. <strong>iOS:</strong> một bản sao lưu được gửi tới bộ nhớ khóa-giá trị của Apple iCloud, nhờ đó có thể quay lại trên thiết bị mới với cùng Tài khoản Apple. <strong>Android:</strong> không dùng iCloud. Nếu tính năng tự động sao lưu của Android đang bật, tiến trình được sao lưu vào tài khoản Google của bạn và có thể quay lại khi bạn cài lại Game hoặc chuyển sang điện thoại mới. Bạn có thể tắt sao lưu trong Cài đặt Android. Nếu bạn chia sẻ thẻ nhận nuôi, thẻ chỉ được gửi tới ứng dụng bạn chọn trong bảng chia sẻ của hệ thống. Brick Bloom không thấy dữ liệu này; chúng tôi không có máy chủ."),
 ("Game Center (iOS)", "Trên iOS, Game Center cung cấp hai bảng xếp hạng (tổng số lần nhận nuôi và sao của trại) và thành tích. Đây là dịch vụ của Apple theo chính sách quyền riêng tư của Apple. Phiên bản Android hiện chưa có dịch vụ bảng xếp hạng hay thành tích; Google Play Games không được sử dụng."),
 ("Thông báo", "Lời nhắc là thông báo cục bộ được lên lịch ngay trên thiết bị; quyền chỉ được hỏi một lần, sau lần nhận nuôi đầu tiên. Không có gì được gửi lên máy chủ. Cách hoạt động giống nhau trên iOS và Android; Android hỏi quyền này từ phiên bản 13 trở lên."),
 ("Quảng cáo", "Game hiển thị quảng cáo từ Google AdMob và qua trung gian là Unity Ads. Mã định danh quảng cáo (IDFA) chỉ được dùng nếu bạn cho phép trong hộp thoại theo dõi của iOS; nếu không, quảng cáo sẽ không được cá nhân hóa. Trên Android không có hộp thoại theo dõi; Google AdMob, Unity Ads và Firebase có thể đọc mã nhận dạng quảng cáo của Android (quyền AD_ID). Bạn có thể đặt lại hoặc xóa mã này trong Cài đặt Android › Quyền riêng tư › Quảng cáo (đường dẫn có thể khác tùy thiết bị). Tại EEA, Vương quốc Anh và Thụy Sĩ, biểu mẫu đồng ý của Google (UMP) sẽ hiện ra, và bạn có thể đổi lựa chọn trong Game ở {s} › {a}. Quảng cáo gồm quảng cáo nhận thưởng tùy chọn (ví dụ: nhân đôi quyên góp, đi nhanh hơn, gọi một con vật hiếm, mở khóa ngay, nhân đôi thu nhập ngoại tuyến) và một số ít quảng cáo xen kẽ sau khi mở khu vực mới; các gói mua {k} sẽ bỏ quảng cáo xen kẽ, còn quảng cáo nhận thưởng tùy chọn vẫn giữ nguyên."),
 ("Giao dịch mua", "Giao dịch mua do Apple (App Store) xử lý trên iOS và Google Play Billing xử lý trên Android. RevenueCat xử lý một ID người dùng ẩn danh và biên nhận mua hàng để xác minh bạn đã mua gì. Chúng tôi không bao giờ thấy thông tin thanh toán của bạn."),
 ("Thống kê sử dụng", "Google Firebase Analytics có thể thu thập thống kê sử dụng ẩn danh (ví dụ: một con vật được nhận nuôi hoặc một khu vực mới được mở)."),
 ("Trẻ em", "Game không hướng đến trẻ em nhưng nội dung phù hợp với mọi người. Mức nội dung quảng cáo được đặt thấp nhất (G)."),
 ("Lựa chọn của bạn", "Theo dõi (iOS): {t}. Mã nhận dạng quảng cáo (Android): Cài đặt Android › Quyền riêng tư › Quảng cáo. Quảng cáo: {s} › {a} trong Game. Câu hỏi hoặc yêu cầu: {m}."),
 ("Chính sách quyền riêng tư của bên thứ ba", "{l}"),
], [
 ("Liên hệ", "Hãy viết cho chúng tôi bất cứ lúc nào tại {ms}, hoặc chạm {s} › {d} trong Game."),
 ("Làm sao để cứu một con vật?", "Hãy mang thức ăn đến gần một con vật bị bỏ rơi và đứng đó cho đến khi vòng tin cậy đầy. Sau đó nó sẽ đi theo bạn đến chỗ bác sĩ thú y."),
 ("Tôi vắng mặt, quyên góp của tôi ở đâu?", "Quyên góp sẽ tích lũy khi bạn vắng mặt, đến một giới hạn nhất định. Hãy thu về khi bạn quay lại."),
 ("Khôi phục giao dịch mua", "Chạm {s} › {r}. Giao dịch mua sẽ trở lại trên mọi thiết bị dùng cùng tài khoản Apple."),
 ("Tùy chọn quảng cáo", "Trong Game: {s} › {a} (hiện ở nơi cần có sự đồng ý), và {t}. Sau khi một quảng cáo đã được hiển thị, {b} cũng xuất hiện trong {s}."),
 ("Quyền riêng tư", "{p}"),
])

T["ja"] = ("プライバシーポリシー", "サポート", "施行日・最終更新日：2026年12月24日", [
 ("運営者", "本ポリシーは、個人開発者がBrickBloomの名義で公開するゲーム<strong>{n}</strong>（以下「本ゲーム」）のiOS版（App Store）とAndroid版（Google Play）に適用されます。この開発者がデータ管理者です。連絡先：{m} · {w}"),
 ("アカウントなし", "アカウント登録は不要です。お名前、メールアドレス、電話番号をお尋ねすることはありません。"),
 ("進行状況とバックアップ", "進行状況は端末に保存されます。<strong>iOS：</strong>バックアップのコピーがAppleのiCloudキー・バリュー・ストレージに保存され、同じApple Accountなら新しい端末で復元できます。<strong>Android：</strong>iCloudは使用しません。Androidの自動バックアップがオンの場合、セーブデータはGoogleアカウントにバックアップされ、本ゲームを再インストールしたときや新しいスマートフォンに移行したときに復元できます。バックアップはAndroidの設定でオフにできます。里親決定カードを共有した場合、カードはシステムの共有画面で選んだアプリにのみ送られます。Brick Bloomはこれらのデータを見ることができず、当方のサーバーはありません。"),
 ("Game Center（iOS）", "iOSのGame Centerでは、ランキング2つ（累計の里親決定数とシェルターの星）と実績を提供します。これはAppleのサービスで、Appleのプライバシーポリシーに従います。Android版には現在、ランキングや実績のサービスはなく、Google Play Gamesは使用していません。"),
 ("通知", "通知は端末内でスケジュールされるローカル通知のみで、許可の確認は最初に里親が決まったあとに一度だけ行われます。サーバーには何も送信されません。iOSとAndroidで同じように動作します。Androidではバージョン13以降でこの許可を確認します。"),
 ("広告", "本ゲームはGoogle AdMobと、メディエーション経由のUnity Adsの広告を表示します。広告識別子（IDFA）は、iOSのトラッキング許可画面で許可した場合のみ使用され、許可しない場合はパーソナライズされない広告が表示されます。Androidにはトラッキング許可画面がなく、Google AdMob、Unity Ads、FirebaseがAndroidの広告ID（AD_ID権限）を読み取ることがあります。広告IDはAndroidの設定 › プライバシー › 広告でリセットまたは削除できます（端末によって場所が異なる場合があります）。EEA・英国・スイスではGoogleの同意フォーム（UMP）が表示され、選択はゲーム内の{s} › {a}で変更できます。広告は任意のリワード広告（例：寄付を2倍、歩く速さアップ、珍しい動物を呼ぶ、すぐに解放、オフライン収入を2倍）と、新しいエリアを開いた後に入る限られた回数のインタースティシャル広告です。{k}の購入でインタースティシャル広告は表示されなくなりますが、任意のリワード広告は残ります。"),
 ("購入", "購入は、iOSではApple（App Store）、AndroidではGoogle Play Billingを通じて行われます。RevenueCatは、購入内容を確認するために匿名のアプリユーザーIDと購入レシートを処理します。お支払い情報は当方では一切確認できません。"),
 ("利用統計", "Google Firebase Analyticsにより、匿名の利用統計（例：動物の里親決定や新しいエリアの開放）が収集されることがあります。"),
 ("お子様", "本ゲームはお子様向けではありませんが、どなたでも楽しめる内容です。広告のコンテンツ制限は最も低いレベル（G）に設定されています。"),
 ("選択できること", "トラッキング（iOS）：{t}。広告ID（Android）：Androidの設定 › プライバシー › 広告。広告：ゲーム内の{s} › {a}。ご質問・ご要望：{m}。"),
 ("第三者のプライバシーポリシー", "{l}"),
], [
 ("お問い合わせ", "いつでも{ms}までご連絡ください。ゲーム内の{s} › {d}からもご利用いただけます。"),
 ("動物を保護するには？", "フードを持って野良の動物のそばに歩み寄り、信頼のリングがいっぱいになるまでそこにとどまります。すると動物は動物病院までついてきます。"),
 ("留守にしていた間の寄付はどこ？", "留守の間も寄付は上限までたまります。戻ってきたら受け取ってください。"),
 ("購入の復元", "{s} › {r}をタップしてください。同じApple Accountなら、どの端末でも購入内容が戻ります。"),
 ("広告の設定", "ゲーム内：{s} › {a}（同意が必要な地域で表示）、および{t}。広告が一度表示されると、{s}に{b}も表示されます。"),
 ("プライバシー", "{p}"),
])

T["ko"] = ("개인정보 처리방침", "지원", "시행일 및 최종 업데이트: 2026년 12월 24일", [
 ("운영자", "이 방침은 개인 개발자가 BrickBloom 이름으로 배포하는 게임 <strong>{n}</strong>(이하 “게임”)의 iOS 버전(App Store)과 Android 버전(Google Play)에 적용되며, 이 개발자가 개인정보 처리자입니다. 문의: {m} · {w}"),
 ("계정 없음", "계정이나 가입 절차가 없습니다. 이름, 이메일, 전화번호를 요구하지 않습니다."),
 ("진행 상황과 백업", "진행 상황은 기기에 저장됩니다. <strong>iOS:</strong> 백업 사본은 Apple iCloud 키-값 저장소에 보관되어, 같은 Apple 계정이면 새 기기에서 복원할 수 있습니다. <strong>Android:</strong> iCloud는 사용하지 않습니다. Android 자동 백업이 켜져 있으면 저장 데이터가 Google 계정에 백업되어, 게임을 다시 설치하거나 새 휴대전화로 옮길 때 복원할 수 있습니다. 백업은 Android 설정에서 끌 수 있습니다. 입양 카드를 공유하면 카드는 시스템 공유 창에서 선택한 앱으로만 전달됩니다. Brick Bloom은 이 데이터를 볼 수 없으며 별도의 서버도 없습니다."),
 ("Game Center(iOS)", "iOS에서는 Game Center로 순위표 두 개(총 입양 수, 보호소 별)와 업적을 제공합니다. 이는 Apple의 서비스이며 Apple의 개인정보 처리방침이 적용됩니다. Android 버전에는 현재 순위표나 업적 서비스가 없으며, Google Play 게임을 사용하지 않습니다."),
 ("알림", "알림은 기기 안에서 예약되는 로컬 알림뿐이며, 권한은 첫 입양 후 한 번만 묻습니다. 서버로 아무것도 전송되지 않습니다. iOS와 Android에서 같은 방식으로 작동하며, Android는 버전 13부터 이 권한을 묻습니다."),
 ("광고", "게임은 Google AdMob과, 미디에이션을 통한 Unity Ads의 광고를 표시합니다. 광고 식별자(IDFA)는 iOS 추적 허용 창에서 허용한 경우에만 사용되며, 허용하지 않으면 맞춤 설정이 아닌 광고가 표시됩니다. Android에는 추적 허용 창이 없으며, Google AdMob, Unity Ads, Firebase가 Android 광고 ID(AD_ID 권한)를 읽을 수 있습니다. 광고 ID는 Android 설정 › 개인정보 보호 › 광고에서 재설정하거나 삭제할 수 있습니다(기기에 따라 경로가 다를 수 있음). EEA, 영국, 스위스에서는 Google 동의 양식(UMP)이 표시되고, 선택은 게임 안의 {s} › {a}에서 바꿀 수 있습니다. 광고는 선택형 보상 광고(예: 기부금 2배, 더 빠른 걸음, 희귀 동물 부르기, 즉시 잠금 해제, 오프라인 수익 2배)와 새 구역을 연 뒤 제한된 횟수로 나오는 전면 광고입니다. {k} 구매를 하면 전면 광고가 사라지고, 선택형 보상 광고는 그대로 남습니다."),
 ("구매", "구매는 iOS에서는 Apple(App Store), Android에서는 Google Play 결제를 통해 처리됩니다. RevenueCat은 구매 내역을 확인하기 위해 익명의 앱 사용자 ID와 구매 영수증을 처리합니다. 결제 정보는 저희가 볼 수 없습니다."),
 ("이용 통계", "Google Firebase Analytics로 익명의 이용 통계(예: 동물 입양, 새 구역 열기)가 수집될 수 있습니다."),
 ("어린이", "게임은 어린이를 대상으로 하지 않지만 누구나 즐길 수 있는 내용입니다. 광고 콘텐츠 등급은 가장 낮은 수준(G)으로 설정되어 있습니다."),
 ("선택 사항", "추적(iOS): {t}. 광고 ID(Android): Android 설정 › 개인정보 보호 › 광고. 광고: 게임 안의 {s} › {a}. 문의 및 요청: {m}."),
 ("제3자 개인정보 처리방침", "{l}"),
], [
 ("문의하기", "언제든지 {ms}(으)로 보내 주시거나, 게임 안의 {s} › {d}을(를) 눌러 주세요."),
 ("동물은 어떻게 구조하나요?", "사료를 들고 길 잃은 동물 가까이 다가가 신뢰 링이 가득 찰 때까지 곁에 머무르세요. 그러면 동물이 수의사에게 가는 길을 따라옵니다."),
 ("자리를 비웠는데 기부금은 어디 있나요?", "자리를 비운 동안에도 기부금은 한도까지 쌓입니다. 돌아와서 받아 가세요."),
 ("구매 복원", "{s} › {r}을(를) 누르세요. 같은 Apple 계정이면 어느 기기에서나 구매 내역이 돌아옵니다."),
 ("광고 설정", "게임 안: {s} › {a}(동의가 필요한 지역에서 표시), 그리고 {t}. 광고가 한 번 표시된 뒤에는 {s}에 {b}도 나타납니다."),
 ("개인정보", "{p}"),
])

T["zh"] = ("隐私政策", "支持", "生效日期及最后更新：2026年12月24日", [
 ("我们是谁", "本政策适用于由个人开发者以 BrickBloom 名义发行的游戏 <strong>{n}</strong>（“游戏”）的 iOS 版（App Store）和 Android 版（Google Play），该开发者为数据控制者。联系方式：{m} · {w}"),
 ("没有账号", "没有账号，也无需注册。我们从不索取你的姓名、邮箱或电话号码。"),
 ("进度与备份", "你的游戏进度保存在设备上。<strong>iOS：</strong>备份副本会存入 Apple iCloud 键值存储，因此使用同一 Apple 账户可在新设备上恢复。<strong>Android：</strong>不使用 iCloud。如果开启了 Android 自动备份，存档会备份到你的 Google 账户，重新安装游戏或更换新手机时可以恢复。你可以在 Android 设置中关闭备份。如果你分享领养卡片，卡片只会发送到你在系统分享面板中选择的应用。Brick Bloom 看不到这些数据，我们也没有服务器。"),
 ("Game Center（iOS）", "在 iOS 上，Game Center 提供两个排行榜（领养总数和收容所星星）和成就。这是 Apple 的服务，受 Apple 隐私政策约束。Android 版本目前没有排行榜或成就服务，也不使用 Google Play 游戏。"),
 ("通知", "提醒仅为在你的设备上本地安排的通知；权限只会在首次领养后询问一次。不会向任何服务器发送内容。iOS 和 Android 上的方式相同；Android 从 13 版起会询问此权限。"),
 ("广告", "游戏展示来自 Google AdMob 的广告，以及通过聚合接入的 Unity Ads 广告。仅当你在 iOS 跟踪提示中允许时才会使用广告标识符（IDFA）；否则展示非个性化广告。Android 上没有跟踪提示；Google AdMob、Unity Ads 和 Firebase 可能会读取 Android 广告 ID（AD_ID 权限）。你可以在 Android 设置 › 隐私 › 广告 中重置或删除该 ID（路径可能因设备而异）。在欧洲经济区、英国和瑞士会显示 Google 的同意表单（UMP），你可以在游戏的 {s} › {a} 中更改选择。广告包括可选的激励广告（例如捐款翻倍、走得更快、召唤稀有动物、立即解锁、离线收益翻倍），以及开启新区域后数量有限的插屏广告；购买{k}后将不再出现插屏广告，可选的激励广告仍会保留。"),
 ("购买", "购买在 iOS 上由 Apple（App Store）处理，在 Android 上由 Google Play 结算处理。RevenueCat 会处理一个匿名的应用用户 ID 和购买凭据，用于核实你购买的内容。我们不会看到你的支付信息。"),
 ("使用统计", "Google Firebase Analytics 可能收集匿名的使用统计（例如某只动物被领养或开启了新区域）。"),
 ("儿童", "本游戏并非面向儿童，但内容适合所有人。广告内容分级已设为最低级别（G）。"),
 ("你的选择", "跟踪（iOS）：{t}。广告 ID（Android）：Android 设置 › 隐私 › 广告。广告：游戏内的 {s} › {a}。问题或请求：{m}。"),
 ("第三方隐私政策", "{l}"),
], [
 ("联系我们", "欢迎随时写信至 {ms}，也可以在游戏中点按 {s} › {d}。"),
 ("如何救助一只动物？", "带着动物粮走近一只流浪动物，并停留在它身边，直到信任圈充满。之后它就会跟着你去兽医那里。"),
 ("我不在线时，捐款在哪里？", "你不在时捐款会不断累积，直到上限。回来后就可以领取。"),
 ("恢复购买", "点按 {s} › {r}。使用同一个 Apple 账户，购买内容会在任何设备上恢复。"),
 ("广告偏好", "游戏内：{s} › {a}（仅在需要同意的地区显示），以及 {t}。展示过广告之后，{s} 中还会出现“{b}”。"),
 ("隐私", "{p}"),
])

# Saklama, uluslararası aktarım, haklar (Casebound'dan uyarlandı; gizlilik sayfasında "Seçenekleriniz"den sonra, üçüncü taraf bağlantılarından önce)
EK = {
 "tr": [("Saklama", "Cihazdaki veriler Oyunu silene kadar saklanır. <strong>iOS:</strong> iCloud kopyasını iOS Ayarlar › Apple Hesabı › iCloud › Depolama Alanını Yönet bölümünden silin. <strong>Android:</strong> Google hesabınızdaki yedek, siz Google yedekleme ayarlarından silene ya da Google kaldırana kadar kalır. Reklam, analitik ve RevenueCat verileri ilgili sağlayıcının politikasına göre saklanır. Sunucumuz yoktur.</p>\n<p><strong>Veri silme isteği:</strong> {m} adresine “{n}: veri silme” konusuyla yazın. Satın alma yaptıysanız kaydı bulabilmemiz için sipariş numarasını ve satın alma tarihini ekleyin. <strong>Silinenler:</strong> RevenueCat’teki anonim kullanıcı kimliğiniz ve satın alma geçmişiniz ile bizimle yazışmanız; isteğinizi 30 gün içinde yanıtlayıp tamamlarız. <strong>Saklananlar:</strong> Apple’ın ve Google’ın kendi satın alma kayıtları; bunları vergi ve muhasebe kurallarının gerektirdiği süre boyunca kendi politikalarına göre tutarlar. Analitik ve reklam verileri yalnızca rastgele kimliklerle tutulduğu için onları adınızla ya da e-postanızla bulamayız: kullanıcı düzeyindeki analitik verileri en geç 14 ay sonra kendiliğinden silinir, reklam verileri sağlayıcının süresine tabidir. Oyunu silmek yeni veri toplanmasını durdurur."),
  ("Uluslararası aktarım", "Sağlayıcılar (Google, Unity, RevenueCat, Apple) verileri ülkeniz dışında, ABD dahil, standart sözleşme maddeleri (GDPR) ve KVKK madde 9 gibi güvencelerle işleyebilir."),
  ("Haklarınız", "GDPR kapsamında (AB/AEA, Birleşik Krallık) erişim, düzeltme, silme, kısıtlama, taşınabilirlik, itiraz ve onayı geri çekme haklarına sahipsiniz; veri koruma otoritenize şikâyet edebilirsiniz. Türkiye'deki kullanıcılar KVKK madde 11'deki haklara sahiptir. Hesap ve sunucumuz olmadığından elimizde kimliğinizle bağlı veri yoktur; sağlayıcılardaki veriler için {m} adresine yazın, 30 gün içinde yanıtlarız.")],
 "en": [("Retention", "Data on your device is kept until you delete the Game. <strong>iOS:</strong> remove the iCloud copy in iOS Settings › Apple Account › iCloud › Manage Storage. <strong>Android:</strong> the backup in your Google account stays until you delete it in your Google backup settings or Google removes it. Ad, analytics and RevenueCat data is kept according to the respective provider’s policy. We run no servers.</p>\n<p><strong>Requesting data deletion:</strong> e-mail {m} with the subject “{n}: data deletion”. If you made a purchase, add the order number and the purchase date so we can find the record. <strong>Deleted:</strong> your anonymous user ID and purchase history in RevenueCat, and your correspondence with us; we answer and complete the request within 30 days. <strong>Kept:</strong> Apple’s and Google’s own purchase records, which they hold under their policies for as long as tax and accounting rules require. Analytics and ad data is held only under random identifiers, so we cannot find it by your name or e-mail: user-level analytics data is deleted automatically after 14 months at the latest, and ad data follows the provider’s retention period. Deleting the Game stops any new collection."),
  ("International transfers", "Providers (Google, Unity, RevenueCat, Apple) may process data outside your country, including in the United States, under safeguards such as standard contractual clauses (GDPR) and Article 9 of Turkey’s KVKK."),
  ("Your rights", "Under the GDPR (EU/EEA, UK) you have the rights of access, rectification, erasure, restriction, portability, objection and withdrawal of consent, and you may complain to your data protection authority. Users in Turkey have the rights in Article 11 of the KVKK. We have no accounts or servers, so we hold no data linked to your identity; for data held by providers, e-mail {m} and we will answer within 30 days.")],
 "de": [("Speicherdauer", "Daten auf deinem Gerät bleiben gespeichert, bis du das Spiel löschst. <strong>iOS:</strong> Die iCloud-Kopie entfernst du in den iOS-Einstellungen › Apple-Account › iCloud › Speicher verwalten. <strong>Android:</strong> Die Sicherung in deinem Google-Konto bleibt, bis du sie in den Google-Sicherungseinstellungen löschst oder Google sie entfernt. Werbe-, Analyse- und RevenueCat-Daten werden nach der Richtlinie des jeweiligen Anbieters gespeichert. Wir betreiben keine Server.</p>\n<p><strong>Löschung von Daten beantragen:</strong> Schreib an {m} mit dem Betreff „{n}: Datenlöschung“. Falls du etwas gekauft hast, nenne die Bestellnummer und das Kaufdatum, damit wir den Eintrag finden. <strong>Gelöscht werden:</strong> deine anonyme Nutzer-ID und dein Kaufverlauf bei RevenueCat sowie dein Schriftwechsel mit uns; wir beantworten und erledigen die Anfrage innerhalb von 30 Tagen. <strong>Aufbewahrt werden:</strong> die eigenen Kaufunterlagen von Apple und Google, die diese nach ihren Richtlinien so lange behalten, wie es Steuer- und Buchhaltungsregeln verlangen. Analyse- und Werbedaten sind nur mit zufälligen Kennungen gespeichert, daher können wir sie nicht über deinen Namen oder deine E-Mail-Adresse finden: Analysedaten auf Nutzerebene werden spätestens nach 14 Monaten automatisch gelöscht, für Werbedaten gilt die Frist des Anbieters. Wenn du das Spiel löschst, werden keine neuen Daten mehr erfasst."),
  ("Internationale Übermittlung", "Anbieter (Google, Unity, RevenueCat, Apple) können Daten außerhalb deines Landes verarbeiten, auch in den USA, mit Garantien wie Standardvertragsklauseln (DSGVO) und Art. 9 des türkischen KVKK."),
  ("Deine Rechte", "Nach der DSGVO (EU/EWR, UK) hast du Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung, Übertragbarkeit, Widerspruch und Widerruf der Einwilligung und kannst dich bei deiner Datenschutzbehörde beschweren. Nutzer in der Türkei haben die Rechte nach Art. 11 KVKK. Wir haben weder Konten noch Server und speichern keine Daten mit Personenbezug zu dir; für Daten bei Anbietern schreib an {m}, wir antworten innerhalb von 30 Tagen.")],
 "es": [("Conservación", "Los datos de tu dispositivo se conservan hasta que borres el Juego. <strong>iOS:</strong> elimina la copia de iCloud en Ajustes de iOS › Cuenta de Apple › iCloud › Gestionar almacenamiento. <strong>Android:</strong> la copia de tu cuenta de Google permanece hasta que la borres en los ajustes de copia de seguridad de Google o Google la elimine. Los datos de anuncios, analítica y RevenueCat se conservan según la política de cada proveedor. No tenemos servidores.</p>\n<p><strong>Solicitar la eliminación de datos:</strong> escribe a {m} con el asunto «{n}: eliminación de datos». Si hiciste alguna compra, añade el número de pedido y la fecha de compra para que podamos encontrar el registro. <strong>Se elimina:</strong> tu ID de usuario anónimo y tu historial de compras en RevenueCat, y tu correspondencia con nosotros; respondemos y completamos la solicitud en un plazo de 30 días. <strong>Se conserva:</strong> los registros de compra propios de Apple y Google, que ellos guardan según sus políticas durante el tiempo que exijan las normas fiscales y contables. Los datos de analítica y anuncios solo se guardan con identificadores aleatorios, así que no podemos encontrarlos por tu nombre o tu correo: los datos analíticos a nivel de usuario se eliminan automáticamente a los 14 meses como máximo, y los de anuncios siguen el plazo del proveedor. Al borrar el Juego deja de recopilarse información nueva."),
  ("Transferencias internacionales", "Los proveedores (Google, Unity, RevenueCat, Apple) pueden tratar datos fuera de tu país, incluido Estados Unidos, con garantías como las cláusulas contractuales tipo (RGPD) y el artículo 9 de la KVKK turca."),
  ("Tus derechos", "Según el RGPD (UE/EEE, Reino Unido) tienes derecho de acceso, rectificación, supresión, limitación, portabilidad, oposición y retirada del consentimiento, y puedes reclamar ante tu autoridad de protección de datos. Los usuarios en Turquía tienen los derechos del artículo 11 de la KVKK. No tenemos cuentas ni servidores, así que no guardamos datos vinculados a tu identidad; para datos en poder de proveedores, escribe a {m} y responderemos en 30 días.")],
 "fr": [("Conservation", "Les données sur ton appareil sont conservées jusqu’à ce que tu supprimes le Jeu. <strong>iOS :</strong> efface la copie iCloud dans Réglages iOS › Compte Apple › iCloud › Gérer le stockage. <strong>Android :</strong> la sauvegarde de ton compte Google reste jusqu’à ce que tu la supprimes dans les paramètres de sauvegarde Google ou que Google la retire. Les données publicitaires, d’analyse et RevenueCat sont conservées selon la politique de chaque fournisseur. Nous n’avons aucun serveur.</p>\n<p><strong>Demander la suppression de données :</strong> écris à {m} avec pour objet « {n} : suppression de données ». Si tu as fait un achat, ajoute le numéro de commande et la date d’achat pour que nous puissions retrouver l’enregistrement. <strong>Supprimés :</strong> ton identifiant utilisateur anonyme et ton historique d’achats chez RevenueCat, ainsi que ta correspondance avec nous ; nous répondons à la demande et la traitons sous 30 jours. <strong>Conservés :</strong> les propres registres d’achat d’Apple et de Google, qu’ils gardent selon leurs politiques aussi longtemps que les règles fiscales et comptables l’exigent. Les données d’analyse et de publicité ne sont conservées que sous des identifiants aléatoires, nous ne pouvons donc pas les retrouver par ton nom ou ton e-mail : les données d’analyse au niveau utilisateur sont supprimées automatiquement au plus tard après 14 mois, et les données publicitaires suivent la durée du fournisseur. Supprimer le Jeu arrête toute nouvelle collecte."),
  ("Transferts internationaux", "Les fournisseurs (Google, Unity, RevenueCat, Apple) peuvent traiter des données hors de ton pays, notamment aux États-Unis, avec des garanties telles que les clauses contractuelles types (RGPD) et l’article 9 de la KVKK turque."),
  ("Tes droits", "Selon le RGPD (UE/EEE, Royaume-Uni), tu disposes des droits d’accès, de rectification, d’effacement, de limitation, de portabilité, d’opposition et de retrait du consentement, et tu peux saisir ton autorité de protection des données. Les utilisateurs en Turquie ont les droits de l’article 11 de la KVKK. Nous n’avons ni comptes ni serveurs et ne détenons aucune donnée liée à ton identité ; pour les données chez les fournisseurs, écris à {m}, nous répondons sous 30 jours.")],
 "it": [("Conservazione", "I dati sul dispositivo vengono conservati finché non elimini il Gioco. <strong>iOS:</strong> rimuovi la copia iCloud in Impostazioni iOS › Account Apple › iCloud › Gestisci spazio. <strong>Android:</strong> il backup nel tuo account Google resta finché non lo elimini nelle impostazioni di backup di Google o Google non lo rimuove. I dati di pubblicità, analisi e RevenueCat sono conservati secondo la politica di ciascun fornitore. Non abbiamo server.</p>\n<p><strong>Richiedere l’eliminazione dei dati:</strong> scrivi a {m} con oggetto «{n}: eliminazione dati». Se hai fatto un acquisto, aggiungi il numero d’ordine e la data di acquisto così possiamo trovare la registrazione. <strong>Vengono eliminati:</strong> il tuo ID utente anonimo e la cronologia degli acquisti in RevenueCat e la tua corrispondenza con noi; rispondiamo e completiamo la richiesta entro 30 giorni. <strong>Vengono conservati:</strong> i registri di acquisto propri di Apple e Google, che li tengono secondo le loro politiche per il tempo richiesto dalle norme fiscali e contabili. I dati di analisi e pubblicità sono conservati solo con identificatori casuali, quindi non possiamo trovarli tramite il tuo nome o la tua e-mail: i dati di analisi a livello utente vengono eliminati automaticamente al massimo dopo 14 mesi, quelli pubblicitari seguono i tempi del fornitore. Eliminando il Gioco si interrompe ogni nuova raccolta."),
  ("Trasferimenti internazionali", "I fornitori (Google, Unity, RevenueCat, Apple) possono trattare dati fuori dal tuo paese, anche negli Stati Uniti, con garanzie come le clausole contrattuali standard (GDPR) e l’articolo 9 della KVKK turca."),
  ("I tuoi diritti", "Ai sensi del GDPR (UE/SEE, Regno Unito) hai diritto di accesso, rettifica, cancellazione, limitazione, portabilità, opposizione e revoca del consenso, e puoi presentare reclamo alla tua autorità per la protezione dei dati. Gli utenti in Turchia hanno i diritti dell’articolo 11 della KVKK. Non abbiamo account né server e non conserviamo dati collegati alla tua identità; per i dati presso i fornitori scrivi a {m}, risponderemo entro 30 giorni.")],
 "pt": [("Retenção", "Os dados no aparelho são mantidos até você apagar o Jogo. <strong>iOS:</strong> remova a cópia do iCloud em Ajustes do iOS › Conta Apple › iCloud › Gerenciar Armazenamento. <strong>Android:</strong> o backup na sua conta Google permanece até você apagá-lo nas configurações de backup do Google ou o Google removê-lo. Dados de anúncios, análise e RevenueCat são mantidos conforme a política de cada provedor. Não temos servidores.</p>\n<p><strong>Pedir a exclusão de dados:</strong> escreva para {m} com o assunto “{n}: exclusão de dados”. Se você fez uma compra, inclua o número do pedido e a data da compra para que possamos encontrar o registro. <strong>São excluídos:</strong> seu ID de usuário anônimo e seu histórico de compras na RevenueCat, e sua correspondência conosco; respondemos e concluímos o pedido em até 30 dias. <strong>São mantidos:</strong> os registros de compra próprios da Apple e do Google, que eles guardam conforme suas políticas pelo tempo exigido pelas regras fiscais e contábeis. Os dados de análise e de anúncios ficam guardados apenas com identificadores aleatórios, por isso não conseguimos encontrá-los pelo seu nome ou e-mail: os dados de análise em nível de usuário são excluídos automaticamente em no máximo 14 meses, e os de anúncios seguem o prazo do provedor. Apagar o Jogo interrompe qualquer nova coleta."),
  ("Transferências internacionais", "Os provedores (Google, Unity, RevenueCat, Apple) podem tratar dados fora do seu país, inclusive nos Estados Unidos, com garantias como cláusulas contratuais padrão (GDPR) e o artigo 9 da KVKK turca."),
  ("Seus direitos", "Pelo GDPR (UE/EEE, Reino Unido) você tem direito de acesso, retificação, exclusão, limitação, portabilidade, oposição e retirada do consentimento, e pode reclamar à sua autoridade de proteção de dados. Usuários na Turquia têm os direitos do artigo 11 da KVKK. Não temos contas nem servidores e não guardamos dados ligados à sua identidade; para dados em poder dos provedores, escreva para {m} e responderemos em até 30 dias.")],
 "nl": [("Bewaartermijn", "Gegevens op je apparaat blijven bewaard tot je de Game verwijdert. <strong>iOS:</strong> wis de iCloud-kopie via iOS-instellingen › Apple-account › iCloud › Opslag beheren. <strong>Android:</strong> de back-up in je Google-account blijft staan tot je die in de back-upinstellingen van Google verwijdert of Google die weghaalt. Advertentie-, analyse- en RevenueCat-gegevens worden bewaard volgens het beleid van de betreffende aanbieder. We hebben geen servers.</p>\n<p><strong>Verwijdering van gegevens aanvragen:</strong> mail naar {m} met als onderwerp “{n}: gegevens verwijderen”. Heb je iets gekocht, vermeld dan het bestelnummer en de aankoopdatum zodat we de registratie kunnen vinden. <strong>Verwijderd worden:</strong> je anonieme gebruikers-ID en aankoopgeschiedenis bij RevenueCat en je correspondentie met ons; we beantwoorden en voltooien het verzoek binnen 30 dagen. <strong>Bewaard blijven:</strong> de eigen aankoopgegevens van Apple en Google, die zij volgens hun beleid bewaren zolang belasting- en boekhoudregels dat vereisen. Analyse- en advertentiegegevens worden alleen onder willekeurige ID’s bewaard, dus we kunnen ze niet via je naam of e-mailadres vinden: analysegegevens op gebruikersniveau worden uiterlijk na 14 maanden automatisch verwijderd, voor advertentiegegevens geldt de bewaartermijn van de aanbieder. Als je de Game verwijdert, stopt elke nieuwe verzameling."),
  ("Internationale doorgifte", "Aanbieders (Google, Unity, RevenueCat, Apple) kunnen gegevens buiten je land verwerken, onder meer in de Verenigde Staten, met waarborgen zoals standaardcontractbepalingen (AVG) en artikel 9 van de Turkse KVKK."),
  ("Jouw rechten", "Onder de AVG (EU/EER, VK) heb je recht op inzage, rectificatie, wissing, beperking, overdraagbaarheid, bezwaar en intrekking van toestemming, en kun je klagen bij je gegevensbeschermingsautoriteit. Gebruikers in Turkije hebben de rechten uit artikel 11 van de KVKK. We hebben geen accounts of servers en bewaren geen gegevens die aan jouw identiteit gekoppeld zijn; voor gegevens bij aanbieders mail je {m}, we antwoorden binnen 30 dagen.")],
 "pl": [("Przechowywanie", "Dane na urządzeniu są przechowywane, dopóki nie usuniesz Gry. <strong>iOS:</strong> kopię w iCloud usuń w Ustawieniach iOS › Konto Apple › iCloud › Zarządzaj pamięcią. <strong>Android:</strong> kopia na Twoim koncie Google pozostaje, dopóki nie usuniesz jej w ustawieniach kopii zapasowej Google lub nie usunie jej Google. Dane reklamowe, analityczne i RevenueCat są przechowywane zgodnie z polityką danego dostawcy. Nie mamy serwerów.</p>\n<p><strong>Prośba o usunięcie danych:</strong> napisz na adres {m} z tematem „{n}: usunięcie danych”. Jeśli dokonano zakupu, podaj numer zamówienia i datę zakupu, abyśmy mogli znaleźć zapis. <strong>Usuwamy:</strong> Twój anonimowy identyfikator użytkownika i historię zakupów w RevenueCat oraz Twoją korespondencję z nami; odpowiadamy i realizujemy prośbę w ciągu 30 dni. <strong>Zachowywane są:</strong> własne rejestry zakupów Apple i Google, które firmy te przechowują zgodnie ze swoimi zasadami tak długo, jak wymagają tego przepisy podatkowe i księgowe. Dane analityczne i reklamowe są przechowywane wyłącznie pod losowymi identyfikatorami, więc nie możemy ich znaleźć po imieniu ani adresie e-mail: dane analityczne na poziomie użytkownika są usuwane automatycznie najpóźniej po 14 miesiącach, a dane reklamowe podlegają okresowi przechowywania dostawcy. Usunięcie Gry zatrzymuje zbieranie nowych danych."),
  ("Przekazywanie za granicę", "Dostawcy (Google, Unity, RevenueCat, Apple) mogą przetwarzać dane poza Twoim krajem, także w USA, na podstawie zabezpieczeń takich jak standardowe klauzule umowne (RODO) i art. 9 tureckiej KVKK."),
  ("Twoje prawa", "Na podstawie RODO (UE/EOG, Wielka Brytania) masz prawo dostępu, sprostowania, usunięcia, ograniczenia, przenoszenia, sprzeciwu i wycofania zgody oraz możesz złożyć skargę do organu ochrony danych. Użytkownicy w Turcji mają prawa z art. 11 KVKK. Nie mamy kont ani serwerów, więc nie przechowujemy danych powiązanych z Twoją tożsamością; w sprawie danych u dostawców napisz na {m}, odpowiemy w ciągu 30 dni.")],
 "ru": [("Хранение", "Данные на устройстве хранятся, пока вы не удалите Игру. <strong>iOS:</strong> копия в iCloud удаляется в Настройки iOS › Учётная запись Apple › iCloud › Управление хранилищем. <strong>Android:</strong> копия в вашем аккаунте Google хранится, пока вы не удалите её в настройках резервного копирования Google или пока её не удалит Google. Данные рекламы, аналитики и RevenueCat хранятся по правилам соответствующего поставщика. У нас нет серверов.</p>\n<p><strong>Запрос на удаление данных:</strong> напишите на {m} с темой «{n}: удаление данных». Если вы совершали покупку, укажите номер заказа и дату покупки, чтобы мы могли найти запись. <strong>Удаляются:</strong> ваш анонимный идентификатор пользователя и история покупок в RevenueCat, а также ваша переписка с нами; мы отвечаем на запрос и выполняем его в течение 30 дней. <strong>Сохраняются:</strong> собственные записи о покупках Apple и Google, которые они хранят по своим правилам столько, сколько требуют налоговые и бухгалтерские нормы. Данные аналитики и рекламы хранятся только под случайными идентификаторами, поэтому мы не можем найти их по вашему имени или адресу почты: данные аналитики на уровне пользователя автоматически удаляются не позднее чем через 14 месяцев, а для рекламных данных действует срок поставщика. После удаления Игры новые данные не собираются."),
  ("Международная передача", "Поставщики (Google, Unity, RevenueCat, Apple) могут обрабатывать данные за пределами вашей страны, в том числе в США, с гарантиями, такими как стандартные договорные условия (GDPR) и статья 9 турецкого закона KVKK."),
  ("Ваши права", "По GDPR (ЕС/ЕЭЗ, Великобритания) вы вправе получать доступ, исправлять, удалять, ограничивать обработку, переносить данные, возражать и отзывать согласие, а также подать жалобу в орган по защите данных. Пользователи в Турции имеют права по статье 11 KVKK. У нас нет аккаунтов и серверов, поэтому мы не храним данные, связанные с вашей личностью; по данным у поставщиков пишите на {m}, мы ответим в течение 30 дней.")],
 "id": [("Penyimpanan", "Data di perangkat disimpan sampai kamu menghapus Game. <strong>iOS:</strong> hapus salinan iCloud di Pengaturan iOS › Akun Apple › iCloud › Kelola Penyimpanan. <strong>Android:</strong> cadangan di akun Google-mu tetap ada sampai kamu menghapusnya di setelan pencadangan Google atau Google menghapusnya. Data iklan, analitik, dan RevenueCat disimpan sesuai kebijakan masing-masing penyedia. Kami tidak punya server.</p>\n<p><strong>Meminta penghapusan data:</strong> kirim email ke {m} dengan subjek “{n}: penghapusan data”. Jika kamu pernah membeli sesuatu, sertakan nomor pesanan dan tanggal pembelian agar kami bisa menemukan catatannya. <strong>Yang dihapus:</strong> ID pengguna anonim dan riwayat pembelianmu di RevenueCat, serta korespondensimu dengan kami; kami menjawab dan menyelesaikan permintaan dalam 30 hari. <strong>Yang disimpan:</strong> catatan pembelian milik Apple dan Google sendiri, yang mereka simpan sesuai kebijakan mereka selama diwajibkan aturan pajak dan akuntansi. Data analitik dan iklan hanya disimpan dengan pengenal acak, jadi kami tidak bisa menemukannya lewat nama atau emailmu: data analitik tingkat pengguna dihapus otomatis paling lambat setelah 14 bulan, sedangkan data iklan mengikuti masa simpan penyedianya. Menghapus Game menghentikan pengumpulan data baru."),
  ("Transfer internasional", "Penyedia (Google, Unity, RevenueCat, Apple) dapat memproses data di luar negaramu, termasuk di Amerika Serikat, dengan perlindungan seperti klausul kontrak standar (GDPR) dan Pasal 9 KVKK Turki."),
  ("Hakmu", "Berdasarkan GDPR (UE/EEA, Inggris) kamu berhak atas akses, perbaikan, penghapusan, pembatasan, portabilitas, keberatan, dan penarikan persetujuan, serta dapat mengadu ke otoritas perlindungan datamu. Pengguna di Turki memiliki hak menurut Pasal 11 KVKK. Kami tidak punya akun maupun server, jadi tidak menyimpan data yang terkait identitasmu; untuk data di penyedia, kirim e-mail ke {m}, kami jawab dalam 30 hari.")],
 "vi": [("Thời gian lưu trữ", "Dữ liệu trên thiết bị được giữ đến khi bạn xóa Game. <strong>iOS:</strong> xóa bản sao iCloud tại Cài đặt iOS › Tài khoản Apple › iCloud › Quản lý dung lượng. <strong>Android:</strong> bản sao lưu trong tài khoản Google của bạn được giữ đến khi bạn xóa trong phần cài đặt sao lưu của Google hoặc Google gỡ bỏ. Dữ liệu quảng cáo, phân tích và RevenueCat được lưu theo chính sách của từng nhà cung cấp. Chúng tôi không có máy chủ.</p>\n<p><strong>Yêu cầu xóa dữ liệu:</strong> gửi email tới {m} với tiêu đề “{n}: xóa dữ liệu”. Nếu bạn đã mua hàng, hãy ghi thêm số đơn hàng và ngày mua để chúng tôi tìm được bản ghi. <strong>Được xóa:</strong> ID người dùng ẩn danh và lịch sử mua của bạn tại RevenueCat, cùng thư từ của bạn với chúng tôi; chúng tôi trả lời và hoàn tất yêu cầu trong vòng 30 ngày. <strong>Được giữ lại:</strong> hồ sơ mua hàng riêng của Apple và Google, do họ lưu theo chính sách của mình trong thời gian quy định về thuế và kế toán yêu cầu. Dữ liệu phân tích và quảng cáo chỉ được lưu dưới mã định danh ngẫu nhiên nên chúng tôi không thể tìm theo tên hay email của bạn: dữ liệu phân tích ở cấp người dùng tự động bị xóa chậm nhất sau 14 tháng, còn dữ liệu quảng cáo theo thời hạn của nhà cung cấp. Xóa Game sẽ dừng mọi việc thu thập mới."),
  ("Chuyển dữ liệu quốc tế", "Các nhà cung cấp (Google, Unity, RevenueCat, Apple) có thể xử lý dữ liệu ngoài quốc gia của bạn, kể cả tại Hoa Kỳ, với các biện pháp bảo vệ như điều khoản hợp đồng tiêu chuẩn (GDPR) và Điều 9 của KVKK Thổ Nhĩ Kỳ."),
  ("Quyền của bạn", "Theo GDPR (EU/EEA, Anh), bạn có quyền truy cập, chỉnh sửa, xóa, hạn chế, di chuyển dữ liệu, phản đối và rút lại sự đồng ý, và có thể khiếu nại với cơ quan bảo vệ dữ liệu. Người dùng ở Thổ Nhĩ Kỳ có các quyền theo Điều 11 KVKK. Chúng tôi không có tài khoản hay máy chủ nên không giữ dữ liệu gắn với danh tính của bạn; với dữ liệu ở nhà cung cấp, hãy gửi e-mail tới {m}, chúng tôi trả lời trong 30 ngày.")],
 "ja": [("保存期間", "端末上のデータは、本ゲームを削除するまで保存されます。<strong>iOS：</strong>iCloudのコピーはiOSの設定 › Apple Account › iCloud › ストレージを管理 で削除できます。<strong>Android：</strong>Googleアカウント内のバックアップは、お客様がGoogleのバックアップ設定で削除するか、Googleが削除するまで残ります。広告・分析・RevenueCatのデータは各事業者のポリシーに従って保存されます。当方のサーバーはありません。</p>\n<p><strong>データ削除のご依頼：</strong>件名を「{n}：データ削除」として{m}までメールをお送りください。購入された場合は、記録を特定できるよう注文番号と購入日をお書き添えください。<strong>削除されるもの：</strong>RevenueCat上の匿名ユーザーIDと購入履歴、および当方とのやり取り。30日以内に回答し、対応を完了します。<strong>保持されるもの：</strong>AppleとGoogleがそれぞれ保有する購入記録。税務・会計の規則で必要な期間、各社のポリシーに従って保管されます。分析と広告のデータはランダムな識別子でのみ保存されるため、お名前やメールアドレスから特定することはできません。ユーザー単位の分析データは遅くとも14か月後に自動的に削除され、広告データは各事業者の保存期間に従います。本ゲームを削除すると、新たな収集は行われなくなります。"),
  ("国際的なデータ移転", "事業者（Google、Unity、RevenueCat、Apple）は、標準契約条項（GDPR）やトルコKVKK第9条などの保護措置のもと、米国を含むお住まいの国の外でデータを処理することがあります。"),
  ("お客様の権利", "GDPR（EU/EEA、英国）では、アクセス、訂正、削除、制限、ポータビリティ、異議申立て、同意の撤回の権利があり、データ保護当局に苦情を申し立てることもできます。トルコの利用者にはKVKK第11条の権利があります。当方にはアカウントもサーバーもなく、お客様個人に結び付くデータは保有していません。事業者が保有するデータについては{m}までご連絡ください。30日以内に回答します。")],
 "ko": [("보관", "기기의 데이터는 게임을 삭제할 때까지 보관됩니다. <strong>iOS:</strong> iCloud 사본은 iOS 설정 › Apple 계정 › iCloud › 저장 공간 관리에서 삭제하세요. <strong>Android:</strong> Google 계정의 백업은 Google 백업 설정에서 직접 삭제하거나 Google이 삭제할 때까지 남아 있습니다. 광고, 분석, RevenueCat 데이터는 각 제공업체의 정책에 따라 보관됩니다. 저희는 서버가 없습니다.</p>\n<p><strong>데이터 삭제 요청:</strong> 제목을 “{n}: 데이터 삭제”로 하여 {m}으로 이메일을 보내 주세요. 구매한 적이 있다면 기록을 찾을 수 있도록 주문 번호와 구매 날짜를 함께 적어 주세요. <strong>삭제되는 항목:</strong> RevenueCat의 익명 사용자 ID와 구매 내역, 그리고 저희와 주고받은 메일. 30일 안에 답변드리고 처리를 마칩니다. <strong>보관되는 항목:</strong> Apple과 Google이 자체적으로 보유한 구매 기록. 세무 및 회계 규정이 요구하는 기간 동안 각 회사의 정책에 따라 보관됩니다. 분석 및 광고 데이터는 무작위 식별자로만 보관되므로 이름이나 이메일로 찾을 수 없습니다. 사용자 수준의 분석 데이터는 늦어도 14개월 후 자동으로 삭제되며, 광고 데이터는 제공업체의 보관 기간을 따릅니다. 게임을 삭제하면 새로운 수집이 중단됩니다."),
  ("국제 전송", "제공업체(Google, Unity, RevenueCat, Apple)는 표준계약조항(GDPR), 튀르키예 KVKK 제9조 등의 보호 장치 아래 미국을 포함해 거주 국가 밖에서 데이터를 처리할 수 있습니다."),
  ("이용자의 권리", "GDPR(EU/EEA, 영국)에 따라 열람, 정정, 삭제, 처리 제한, 이동, 반대, 동의 철회의 권리가 있으며 데이터 보호 당국에 민원을 제기할 수 있습니다. 튀르키예 이용자는 KVKK 제11조의 권리를 가집니다. 저희는 계정도 서버도 없어 신원과 연결된 데이터를 보유하지 않습니다. 제공업체가 가진 데이터는 {m}으로 문의해 주시면 30일 안에 답변드립니다.")],
 "zh": [("保存期限", "设备上的数据会保存到你删除游戏为止。<strong>iOS：</strong>iCloud 副本请在 iOS 设置 › Apple 账户 › iCloud › 管理储存空间 中删除。<strong>Android：</strong>你的 Google 账户中的备份会一直保留，直到你在 Google 备份设置中将其删除或由 Google 移除。广告、分析和 RevenueCat 的数据按各服务商的政策保存。我们没有服务器。</p>\n<p><strong>请求删除数据：</strong>请发送邮件至 {m}，主题写“{n}：删除数据”。如果你有过购买，请附上订单号和购买日期，以便我们找到记录。<strong>会被删除的内容：</strong>你在 RevenueCat 中的匿名用户 ID 和购买记录，以及你与我们的往来邮件；我们会在 30 天内答复并完成处理。<strong>会被保留的内容：</strong>Apple 和 Google 自己的购买记录，由其按照各自政策在税务和会计规定要求的期限内保存。分析和广告数据仅以随机标识符保存，因此我们无法通过你的姓名或邮箱找到它们：用户级分析数据最迟在 14 个月后自动删除，广告数据按服务商的保存期限处理。删除游戏后将不再收集新的数据。"),
  ("跨境传输", "服务商（Google、Unity、RevenueCat、Apple）可能在你所在国家或地区之外（包括美国）处理数据，并采取标准合同条款（GDPR）和土耳其 KVKK 第 9 条等保障措施。"),
  ("你的权利", "根据 GDPR（欧盟/欧洲经济区、英国），你享有访问、更正、删除、限制处理、可携带、反对和撤回同意的权利，并可向所在地的数据保护机构投诉。土耳其用户享有 KVKK 第 11 条规定的权利。我们没有账号和服务器，不持有与你身份关联的数据；如需处理服务商持有的数据，请发邮件至 {m}，我们会在 30 天内答复。")],
}
assert list(EK) == list(T) and all(len(v) == 3 for v in EK.values())

assert list(T) == list(G) and all(len(v[3]) == 11 and len(v[4]) == 6 for v in T.values())
e = html.escape
CSS = """  body { font-family: -apple-system, system-ui, sans-serif; max-width: 720px; margin: 40px auto; padding: 0 20px; line-height: 1.6; color: #1b2033; }
  h1 { font-size: 1.6em; } h2 { font-size: 1.15em; margin-top: 1.6em; }
  section + section { border-top: 1px solid #ccd; margin-top: 3em; padding-top: 1em; }
"""


def doldur(s, d, dil):
    ad, ayar, destek, geri, reklam, bildir, takip, paketler, _ = G[dil]
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    links = LINKS_ZH if dil in ("zh", "ja") else LINKS
    return s.format(n=e(ad), m=mail, ms=f'<a href="mailto:{MAIL}?subject={quote(ad)}">{MAIL}</a>', s=f"<strong>{e(ayar)}</strong>",
                    d=f"<strong>{e(destek)}</strong>", r=f"<strong>{e(geri)}</strong>", a=f"<strong>{e(reklam)}</strong>",
                    b=f"<strong>{e(bildir)}</strong>", k=e(paketler), t=e(takip), l=links, w=WEB,
                    p=f'<a href="../privacy/#{dil}">{e(T[dil][0])}</a>')


def sayfa(tur):
    nav = " · ".join(f'<a href="#{d}">{e(G[d][8])}</a>' for d in G)
    bol = []
    for dil in G:
        ad = G[dil][0]
        baslik, destek, tarih, gizlilik, ss = T[dil]
        if tur == "privacy":
            ic = f"<h1>{e(ad)} — {e(baslik)}</h1>\n<p>{e(tarih)}</p>\n" + "".join(
                f"\n<h2>{i}. {e(h)}</h2>\n<p>{doldur(p, 0, dil)}</p>" for i, (h, p) in enumerate(gizlilik[:10] + EK[dil] + gizlilik[10:], 1))
        else:
            ic = f"<h1>{e(ad)} — {e(destek)}</h1>\n" + "".join(
                f"\n<h2>{e(h)}</h2>\n<p>{doldur(p, 0, dil)}</p>" for h, p in ss)
        bol.append(f'<section id="{dil}" lang="{dil if dil != "zh" else "zh-Hans"}">\n{ic}\n</section>')
    ana = T["en"][0] if tur == "privacy" else T["en"][1]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kibble Ranch — {ana}</title>
<style>
{CSS}</style>
</head>
<body>
<nav>{nav}</nav>

{chr(10).join(bol)}
</body>
</html>
"""


for tur in ("privacy", "support"):
    yol = os.path.join(KOK, "kibbleranch", tur, "index.html")
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, "w", encoding="utf-8").write(sayfa(tur))
    __import__("hukuk_tasarim").uygula(yol)  # site tasarımı
    print("yazıldı:", yol)
