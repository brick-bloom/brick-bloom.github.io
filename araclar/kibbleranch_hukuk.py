#!/usr/bin/env python3
"""Kibble Ranch (Mama Çiftliği) gizlilik ve destek sayfalarını 15 dilde üretir (kibbleranch/privacy/, kibbleranch/support/).

Kittogether'daki gibi tek sayfa, her dil bir <section id="<dil>"> (üstte dil bağlantıları, #tr, #en, #ja ...).
Oyun henüz App Store'da değil: veri/oyunlar.json'a eklenmedi, ana sayfada kart yok.
Menü adları oyunun kendi yerelleştirme dosyalarından (settings.title / settings.support / settings.restore / settings.ad_privacy / settings.report_ad; paket adları shop.noads / shop.vip / shop.starter).
Çalıştır: python3 araclar/kibbleranch_hukuk.py
"""
import html, os
from urllib.parse import quote

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = "sekoylmz14@gmail.com"
SITE = "https://brick-bloom.github.io"
TARIH = "15-12-2026"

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
LINKS = "<a href=\"https://policies.google.com/privacy\">Google (AdMob, Firebase)</a> · <a href=\"https://unity.com/legal/game-player-and-app-user-privacy-policy\">Unity Ads</a> · <a href=\"https://www.revenuecat.com/privacy-policy\">RevenueCat</a> · <a href=\"https://www.apple.com/legal/privacy/\">Apple</a>"
LINKS_ZH = LINKS.replace("(AdMob, Firebase)", "（AdMob、Firebase）")
LINKS_JA = LINKS_ZH

T["tr"] = ("Gizlilik Politikası", "Destek", "Yürürlük ve son güncelleme: 15 Aralık 2026", [
 ("Biz kimiz", "Bu politika, BrickBloom adıyla bireysel bir geliştirici tarafından yayımlanan <strong>{n}</strong> iOS oyununu (“Oyun”) kapsar; veri sorumlusu bu geliştiricidir. İletişim: {m} · {w}"),
 ("Hesap yok", "Hesap ve kayıt yoktur. Adınızı, e-posta adresinizi veya telefon numaranızı hiç istemeyiz."),
 ("İlerleme ve iCloud", "Oyun ilerlemesi cihazınızda saklanır. Yedek bir kopya Apple iCloud anahtar-değer depolamasına gönderilir; böylece aynı Apple Hesabıyla yeni bir cihazda geri gelebilir. Paylaşım özelliği yoktur. Brick Bloom bu verileri görmez; sunucumuz yoktur."),
 ("Game Center", "Game Center ile tek bir sıralama tablosu (toplam sahiplendirme) ve başarımlar sunulur. Bu, Apple’ın hizmetidir ve Apple’ın gizlilik politikasına tabidir."),
 ("Bildirimler", "Bildirimler yalnızca cihazınızda yerel olarak planlanan hatırlatmalardır; izin, ilk sahiplendirmeden sonra bir kez sorulur. Sunucuya hiçbir şey gönderilmez."),
 ("Reklamlar", "Oyun, Google AdMob ve uyumlulaştırma üzerinden Unity Ads reklamları gösterir. Reklam kimliğiniz (IDFA) yalnızca iOS izin penceresinde izin verirseniz kullanılır; vermezseniz kişiselleştirilmemiş reklam gösterilir. AEA, Birleşik Krallık ve İsviçre’de Google’ın onay formu (UMP) gösterilir; tercihinizi Oyunda {s} › {a} bölümünden değiştirebilirsiniz. Reklamlar isteğe bağlı ödüllü reklamlar (ör. bağışı ikiye katlama, daha hızlı yürüme, nadir bir hayvan çağırma, anında açma, çevrimdışı kazancı ikiye katlama) ve yeni bölgeler açıldıktan sonra sınırlı sayıda geçiş reklamıdır; {k} satın alımları geçiş reklamlarını kaldırır, isteğe bağlı ödüllü reklamlar kalır."),
 ("Satın almalar", "Satın almalar Apple üzerinden yapılır. RevenueCat, satın aldığınızı doğrulamak için anonim bir uygulama kullanıcı kimliğini ve satın alma makbuzunu işler. Ödeme bilgilerinizi hiç görmeyiz."),
 ("Kullanım istatistikleri", "Google Firebase Analytics ile anonim kullanım istatistikleri (ör. bir hayvanın sahiplendirilmesi veya yeni bir bölgenin açılması) toplanabilir."),
 ("Çocuklar", "Oyun çocuklara yönelik değildir, ancak içeriği herkese uygundur. Reklam içerik sınırı en düşük düzeye (G) ayarlıdır."),
 ("Seçenekleriniz", "Takip: {t}. Reklamlar: Oyunda {s} › {a}. Soru ve talepler: {m}."),
 ("Üçüncü taraf gizlilik politikaları", "{l}"),
], [
 ("Bize ulaşın", "Doğrudan {ms} adresine yazabilirsiniz ya da Oyunda {s} › {d} düğmesine dokunabilirsiniz."),
 ("Bir hayvanı nasıl kurtarırım?", "Elinizde mama varken sahipsiz bir hayvanın yanına yürüyün ve güven halkası dolana kadar orada durun. Hayvan sizi veterinere kadar takip eder."),
 ("Yokken bağışlarım nerede?", "Siz yokken bağışlar bir sınıra kadar birikir. Geri döndüğünüzde toplayabilirsiniz."),
 ("Satın alımlarımı geri yükleme", "{s} › {r} düğmesine dokunun. Satın alımlar aynı Apple hesabıyla her cihazda geri gelir."),
 ("Reklam tercihleri", "Oyunda {s} › {a} (onay gereken bölgelerde görünür) ve {t}. Bir reklam gösterildikten sonra {s} içinde {b} düğmesi de belirir."),
 ("Gizlilik", "{p}"),
])

T["en"] = ("Privacy Policy", "Support", "Effective date and last updated: 15 December 2026", [
 ("Who we are", "This policy covers the iOS game <strong>{n}</strong> (the “Game”), published as BrickBloom by an individual developer, who is the data controller. Contact: {m} · {w}"),
 ("No accounts", "No accounts and no sign-up. We never ask for your name, e-mail address or phone number."),
 ("Progress and iCloud", "Your progress is saved on your device. A backup copy goes to Apple iCloud key-value storage, so it can come back on a new device with the same Apple Account. There is no sharing feature. Brick Bloom cannot see this data; we run no servers."),
 ("Game Center", "Game Center provides one leaderboard (total adoptions) and achievements. It is an Apple service under Apple’s privacy policy."),
 ("Notifications", "Reminders are local notifications scheduled on your device; the permission is asked once, after your first adoption. Nothing is sent to a server."),
 ("Ads", "The Game shows ads from Google AdMob, and from Unity Ads through mediation. Your advertising identifier (IDFA) is used only if you allow it in the iOS tracking prompt; otherwise non-personalized ads are shown. In the EEA, the UK and Switzerland, Google’s consent form (UMP) is shown, and you can change your choice in the Game under {s} › {a}. Ads are optional rewarded ads (for example double donations, faster walking, calling a rare animal, instant unlock or double offline earnings) and a limited number of interstitials after opening new areas; the {k} purchases remove the interstitials, while optional rewarded ads stay."),
 ("Purchases", "Purchases are handled by Apple. RevenueCat processes an anonymous app user ID and the purchase receipt to verify what you bought. We never see your payment details."),
 ("Usage statistics", "Google Firebase Analytics may collect anonymous usage statistics (for example, an animal adopted or a new area opened)."),
 ("Children", "The Game is not directed at children, but its content is suitable for everyone. The ad content rating is set to the lowest level (G)."),
 ("Your choices", "Tracking: {t}. Ads: {s} › {a} in the Game. Questions or requests: {m}."),
 ("Third-party privacy policies", "{l}"),
], [
 ("Contact us", "Write to {ms} any time, or tap {s} › {d} in the Game."),
 ("How do I rescue an animal?", "Walk close to a stray animal while carrying kibble, and stay there until the trust ring fills. Then it follows you to the vet."),
 ("I was away, where are my donations?", "Donations pile up while you are away, up to a limit. Collect them when you come back."),
 ("Restoring purchases", "Tap {s} › {r}. Purchases come back on any device with the same Apple Account."),
 ("Ad preferences", "In the Game: {s} › {a} (shown where consent is required), and {t}. After an ad has been shown, {b} also appears in {s}."),
 ("Privacy", "{p}"),
])

T["de"] = ("Datenschutzerklärung", "Support", "Gültig ab und zuletzt aktualisiert: 15. Dezember 2026", [
 ("Wer wir sind", "Diese Erklärung gilt für das iOS-Spiel <strong>{n}</strong> („Spiel“), das unter dem Namen BrickBloom von einem Einzelentwickler veröffentlicht wird; dieser ist Verantwortlicher. Kontakt: {m} · {w}"),
 ("Keine Konten", "Keine Konten, keine Registrierung. Wir fragen nie nach Name, E-Mail-Adresse oder Telefonnummer."),
 ("Fortschritt und iCloud", "Dein Fortschritt wird auf deinem Gerät gespeichert. Eine Sicherungskopie liegt im Schlüssel-Wert-Speicher von Apple iCloud, damit sie mit demselben Apple-Account auf einem neuen Gerät zurückkommen kann. Es gibt keine Teilen-Funktion. Brick Bloom sieht diese Daten nicht; wir betreiben keine Server."),
 ("Game Center", "Game Center bietet eine Bestenliste (Adoptionen insgesamt) und Erfolge. Es ist ein Dienst von Apple, für den die Datenschutzerklärung von Apple gilt."),
 ("Mitteilungen", "Erinnerungen sind lokale Mitteilungen, die auf deinem Gerät geplant werden; die Erlaubnis wird einmal erfragt, nach deiner ersten Adoption. Es wird nichts an einen Server gesendet."),
 ("Werbung", "Das Spiel zeigt Werbung von Google AdMob und über die Vermittlung von Unity Ads. Deine Werbe-ID (IDFA) wird nur verwendet, wenn du in der iOS-Abfrage zum Tracking zustimmst; sonst wird nicht personalisierte Werbung gezeigt. Im EWR, im Vereinigten Königreich und in der Schweiz erscheint das Einwilligungsformular von Google (UMP); deine Wahl kannst du im Spiel unter {s} › {a} ändern. Es gibt freiwillige Prämienvideos (z. B. doppelte Spenden, schnelleres Laufen, ein seltenes Tier rufen, sofort freischalten, doppelter Offline-Ertrag) und eine begrenzte Zahl von Zwischenanzeigen nach dem Öffnen neuer Bereiche; die Käufe {k} blenden die Zwischenanzeigen aus, die freiwilligen Prämienvideos bleiben."),
 ("Käufe", "Käufe laufen über Apple. RevenueCat verarbeitet eine anonyme App-Nutzer-ID und den Kaufbeleg, um deinen Kauf zu prüfen. Deine Zahlungsdaten sehen wir nie."),
 ("Nutzungsstatistik", "Mit Google Firebase Analytics können anonyme Nutzungsstatistiken erfasst werden (z. B. ein adoptiertes Tier oder ein geöffneter neuer Bereich)."),
 ("Kinder", "Das Spiel richtet sich nicht an Kinder, ist inhaltlich aber für alle geeignet. Die Altersfreigabe für Werbeinhalte ist auf die niedrigste Stufe (G) gesetzt."),
 ("Deine Optionen", "Tracking: {t}. Werbung: {s} › {a} im Spiel. Fragen oder Anliegen: {m}."),
 ("Datenschutzerklärungen Dritter", "{l}"),
], [
 ("Kontakt", "Schreib uns jederzeit an {ms} oder tippe im Spiel auf {s} › {d}."),
 ("Wie rette ich ein Tier?", "Geh mit Futter in der Hand nah an ein streunendes Tier heran und bleib dort, bis sich der Vertrauensring füllt. Dann folgt es dir zum Tierarzt."),
 ("Ich war weg, wo sind meine Spenden?", "Spenden sammeln sich an, während du weg bist, bis zu einer Obergrenze. Hol sie dir ab, wenn du zurückkommst."),
 ("Käufe wiederherstellen", "Tippe auf {s} › {r}. Käufe kehren mit demselben Apple-Account auf jedem Gerät zurück."),
 ("Werbeeinstellungen", "Im Spiel: {s} › {a} (wird angezeigt, wo eine Einwilligung nötig ist) sowie {t}. Nachdem eine Werbung gezeigt wurde, erscheint in {s} auch {b}."),
 ("Datenschutz", "{p}"),
])

T["es"] = ("Política de privacidad", "Soporte", "Fecha de entrada en vigor y última actualización: 15 de diciembre de 2026", [
 ("Quiénes somos", "Esta política cubre el juego de iOS <strong>{n}</strong> (el «Juego»), publicado como BrickBloom por un desarrollador individual, que es el responsable del tratamiento. Contacto: {m} · {w}"),
 ("Sin cuentas", "No hay cuentas ni registro. Nunca pedimos tu nombre, correo electrónico ni teléfono."),
 ("Progreso e iCloud", "Tu progreso se guarda en tu dispositivo. Una copia de seguridad va al almacenamiento de clave-valor de Apple iCloud, para que pueda volver a un dispositivo nuevo con la misma cuenta de Apple. No hay función de compartir. Brick Bloom no ve estos datos; no tenemos servidores."),
 ("Game Center", "Game Center ofrece una clasificación (adopciones totales) y logros. Es un servicio de Apple sujeto a su política de privacidad."),
 ("Notificaciones", "Los recordatorios son notificaciones locales programadas en tu dispositivo; el permiso se pide una sola vez, tras tu primera adopción. No se envía nada a ningún servidor."),
 ("Anuncios", "El Juego muestra anuncios de Google AdMob y, mediante mediación, de Unity Ads. Tu identificador de publicidad (IDFA) solo se usa si lo permites en el aviso de seguimiento de iOS; si no, se muestran anuncios no personalizados. En el EEE, el Reino Unido y Suiza se muestra el formulario de consentimiento de Google (UMP) y puedes cambiar tu elección en el Juego, en {s} › {a}. Los anuncios son recompensados y opcionales (por ejemplo, donaciones dobles, caminar más rápido, llamar a un animal raro, desbloqueo inmediato o el doble de ganancias sin conexión), más un número limitado de anuncios intersticiales tras abrir nuevas zonas; las compras {k} eliminan los intersticiales, y los anuncios recompensados opcionales se mantienen."),
 ("Compras", "Las compras las gestiona Apple. RevenueCat procesa un ID de usuario anónimo de la app y el recibo de compra para verificar lo que compraste. Nunca vemos tus datos de pago."),
 ("Estadísticas de uso", "Google Firebase Analytics puede recoger estadísticas de uso anónimas (por ejemplo, un animal adoptado o una zona nueva abierta)."),
 ("Menores", "El Juego no está dirigido a menores, pero su contenido es apto para todos. La clasificación de contenido de los anuncios está en el nivel más bajo (G)."),
 ("Tus opciones", "Seguimiento: {t}. Anuncios: {s} › {a} en el Juego. Preguntas o solicitudes: {m}."),
 ("Políticas de privacidad de terceros", "{l}"),
], [
 ("Contacto", "Escríbenos cuando quieras a {ms} o toca {s} › {d} en el Juego."),
 ("¿Cómo rescato a un animal?", "Acércate a un animal callejero llevando comida y quédate hasta que se llene el anillo de confianza. Entonces te seguirá hasta el veterinario."),
 ("He estado fuera, ¿dónde están mis donaciones?", "Las donaciones se acumulan mientras no estás, hasta un límite. Recógelas cuando vuelvas."),
 ("Restaurar compras", "Toca {s} › {r}. Las compras vuelven en cualquier dispositivo con la misma cuenta de Apple."),
 ("Preferencias de anuncios", "En el Juego: {s} › {a} (aparece donde se requiere consentimiento), y {t}. Después de mostrarse un anuncio, también aparece {b} en {s}."),
 ("Privacidad", "{p}"),
])

T["fr"] = ("Politique de confidentialité", "Assistance", "Date d’entrée en vigueur et dernière mise à jour : 15 décembre 2026", [
 ("Qui sommes-nous", "Cette politique couvre le jeu iOS <strong>{n}</strong> (le « Jeu »), publié sous le nom BrickBloom par un développeur indépendant, responsable du traitement. Contact : {m} · {w}"),
 ("Aucun compte", "Pas de compte ni d’inscription. Nous ne demandons jamais ton nom, ton e-mail ou ton numéro de téléphone."),
 ("Progression et iCloud", "Ta progression est enregistrée sur ton appareil. Une copie de sauvegarde est envoyée vers le stockage clé-valeur d’Apple iCloud, pour pouvoir revenir sur un nouvel appareil avec le même compte Apple. Il n’y a pas de fonction de partage. Brick Bloom ne voit pas ces données ; nous n’avons aucun serveur."),
 ("Game Center", "Game Center propose un classement (adoptions au total) et des succès. C’est un service d’Apple soumis à la politique de confidentialité d’Apple."),
 ("Notifications", "Les rappels sont des notifications locales programmées sur ton appareil ; l’autorisation est demandée une seule fois, après ta première adoption. Rien n’est envoyé à un serveur."),
 ("Publicités", "Le Jeu affiche des publicités de Google AdMob et, par médiation, d’Unity Ads. Ton identifiant publicitaire (IDFA) n’est utilisé que si tu l’autorises dans la fenêtre de suivi d’iOS ; sinon, des publicités non personnalisées s’affichent. Dans l’EEE, au Royaume-Uni et en Suisse, le formulaire de consentement de Google (UMP) s’affiche, et tu peux changer ton choix dans le Jeu via {s} › {a}. Les publicités sont des vidéos récompensées facultatives (par exemple dons doublés, marche plus rapide, appel d’un animal rare, déblocage immédiat ou gains hors ligne doublés) et un nombre limité d’interstitielles après l’ouverture de nouvelles zones ; les achats {k} suppriment les interstitielles, les vidéos récompensées facultatives restent."),
 ("Achats", "Les achats passent par Apple. RevenueCat traite un identifiant utilisateur anonyme et le reçu d’achat pour vérifier ce que tu as acheté. Nous ne voyons jamais tes informations de paiement."),
 ("Statistiques d’usage", "Google Firebase Analytics peut collecter des statistiques d’usage anonymes (par exemple, un animal adopté ou une nouvelle zone ouverte)."),
 ("Enfants", "Le Jeu ne s’adresse pas aux enfants, mais son contenu convient à tous. Le niveau de contenu publicitaire est réglé au minimum (G)."),
 ("Tes choix", "Suivi : {t}. Publicités : {s} › {a} dans le Jeu. Questions ou demandes : {m}."),
 ("Politiques de confidentialité des tiers", "{l}"),
], [
 ("Nous contacter", "Écris-nous à {ms} quand tu veux, ou touche {s} › {d} dans le Jeu."),
 ("Comment sauver un animal ?", "Approche-toi d’un animal errant avec de la nourriture et reste là jusqu’à ce que l’anneau de confiance se remplisse. Il te suivra alors jusque chez le vétérinaire."),
 ("J’étais absent, où sont mes dons ?", "Les dons s’accumulent pendant ton absence, jusqu’à une limite. Récupère-les à ton retour."),
 ("Restaurer les achats", "Touche {s} › {r}. Les achats reviennent sur tout appareil avec le même compte Apple."),
 ("Préférences publicitaires", "Dans le Jeu : {s} › {a} (affiché là où le consentement est requis), et {t}. Une fois qu’une pub a été affichée, {b} apparaît aussi dans {s}."),
 ("Confidentialité", "{p}"),
])

T["it"] = ("Informativa sulla privacy", "Assistenza", "In vigore e ultimo aggiornamento: 15 dicembre 2026", [
 ("Chi siamo", "Questa informativa riguarda il gioco iOS <strong>{n}</strong> (il «Gioco»), pubblicato come BrickBloom da uno sviluppatore indipendente, titolare del trattamento. Contatto: {m} · {w}"),
 ("Nessun account", "Nessun account e nessuna registrazione. Non chiediamo mai nome, e-mail o numero di telefono."),
 ("Progressi e iCloud", "I tuoi progressi sono salvati sul dispositivo. Una copia di backup va nell’archivio chiave-valore di Apple iCloud, così può tornare su un nuovo dispositivo con lo stesso account Apple. Non esiste alcuna funzione di condivisione. Brick Bloom non vede questi dati; non abbiamo server."),
 ("Game Center", "Game Center offre una classifica (adozioni totali) e gli obiettivi. È un servizio Apple soggetto all’informativa sulla privacy di Apple."),
 ("Notifiche", "I promemoria sono notifiche locali programmate sul dispositivo; il permesso viene chiesto una sola volta, dopo la prima adozione. Non viene inviato nulla a un server."),
 ("Pubblicità", "Il Gioco mostra annunci di Google AdMob e, tramite mediazione, di Unity Ads. L’identificatore pubblicitario (IDFA) è usato solo se lo consenti nella richiesta di tracciamento di iOS; altrimenti vengono mostrati annunci non personalizzati. Nello SEE, nel Regno Unito e in Svizzera compare il modulo di consenso di Google (UMP) e puoi cambiare la scelta nel Gioco in {s} › {a}. Gli annunci sono video con premio facoltativi (ad esempio donazioni doppie, camminata più veloce, richiamo di un animale raro, sblocco immediato o guadagni offline doppi) e un numero limitato di intersiziali dopo l’apertura di nuove aree; gli acquisti {k} rimuovono gli intersiziali, mentre i video con premio facoltativi restano."),
 ("Acquisti", "Gli acquisti sono gestiti da Apple. RevenueCat elabora un ID utente anonimo dell’app e la ricevuta d’acquisto per verificare ciò che hai comprato. Non vediamo mai i tuoi dati di pagamento."),
 ("Statistiche d’uso", "Google Firebase Analytics può raccogliere statistiche d’uso anonime (ad esempio un animale adottato o una nuova area aperta)."),
 ("Minori", "Il Gioco non è rivolto ai bambini, ma i contenuti sono adatti a tutti. La classificazione dei contenuti pubblicitari è impostata al livello più basso (G)."),
 ("Le tue scelte", "Tracciamento: {t}. Pubblicità: {s} › {a} nel Gioco. Domande o richieste: {m}."),
 ("Informative di terze parti", "{l}"),
], [
 ("Contattaci", "Scrivici quando vuoi a {ms} o tocca {s} › {d} nel Gioco."),
 ("Come salvo un animale?", "Avvicinati a un animale randagio portando le crocchette e resta lì finché l’anello della fiducia non si riempie. Poi ti seguirà dal veterinario."),
 ("Ero via, dove sono le mie donazioni?", "Le donazioni si accumulano mentre sei via, fino a un limite. Raccoglile quando torni."),
 ("Ripristinare gli acquisti", "Tocca {s} › {r}. Gli acquisti tornano su qualsiasi dispositivo con lo stesso account Apple."),
 ("Preferenze pubblicità", "Nel Gioco: {s} › {a} (visibile dove serve il consenso), e {t}. Dopo che è stata mostrata una pubblicità, in {s} compare anche {b}."),
 ("Privacy", "{p}"),
])

T["pt"] = ("Política de Privacidade", "Suporte", "Data de vigência e última atualização: 15 de dezembro de 2026", [
 ("Quem somos", "Esta política cobre o jogo de iOS <strong>{n}</strong> (o “Jogo”), publicado como BrickBloom por um desenvolvedor individual, que é o controlador dos dados. Contato: {m} · {w}"),
 ("Sem contas", "Sem contas e sem cadastro. Nunca pedimos seu nome, e-mail ou telefone."),
 ("Progresso e iCloud", "Seu progresso fica salvo no seu aparelho. Uma cópia de backup vai para o armazenamento de chave-valor do Apple iCloud, para poder voltar em um aparelho novo com o mesmo ID Apple. Não há função de compartilhamento. A Brick Bloom não vê esses dados; não temos servidores."),
 ("Game Center", "O Game Center oferece um ranking (total de adoções) e conquistas. É um serviço da Apple sujeito à política de privacidade da Apple."),
 ("Notificações", "Os lembretes são notificações locais agendadas no seu aparelho; a permissão é pedida uma única vez, após a sua primeira adoção. Nada é enviado a um servidor."),
 ("Anúncios", "O Jogo exibe anúncios do Google AdMob e, por mediação, do Unity Ads. Seu identificador de publicidade (IDFA) só é usado se você permitir no aviso de rastreamento do iOS; caso contrário, são exibidos anúncios não personalizados. No EEE, no Reino Unido e na Suíça, aparece o formulário de consentimento do Google (UMP), e você pode mudar a escolha no Jogo em {s} › {a}. Os anúncios são recompensados e opcionais (por exemplo, doações em dobro, andar mais rápido, chamar um animal raro, desbloqueio instantâneo ou ganhos offline em dobro), mais um número limitado de intersticiais após abrir novas áreas; as compras {k} removem os intersticiais, e os anúncios recompensados opcionais continuam."),
 ("Compras", "As compras são feitas pela Apple. A RevenueCat processa um ID de usuário anônimo do app e o recibo de compra para verificar o que você comprou. Nunca vemos seus dados de pagamento."),
 ("Estatísticas de uso", "O Google Firebase Analytics pode coletar estatísticas de uso anônimas (por exemplo, um animal adotado ou uma nova área aberta)."),
 ("Crianças", "O Jogo não é voltado a crianças, mas seu conteúdo é adequado a todos. A classificação de conteúdo dos anúncios está no nível mais baixo (G)."),
 ("Suas escolhas", "Rastreamento: {t}. Anúncios: {s} › {a} no Jogo. Dúvidas ou pedidos: {m}."),
 ("Políticas de privacidade de terceiros", "{l}"),
], [
 ("Fale conosco", "Escreva para {ms} quando quiser, ou toque em {s} › {d} no Jogo."),
 ("Como resgato um animal?", "Chegue perto de um animal de rua carregando ração e fique ali até o círculo de confiança encher. Aí ele segue você até o veterinário."),
 ("Fiquei fora, onde estão minhas doações?", "As doações se acumulam enquanto você está fora, até um limite. Colete-as quando voltar."),
 ("Restaurar compras", "Toque em {s} › {r}. As compras voltam em qualquer aparelho com o mesmo ID Apple."),
 ("Preferências de anúncios", "No Jogo: {s} › {a} (aparece onde o consentimento é exigido) e {t}. Depois que um anúncio é exibido, {b} também aparece em {s}."),
 ("Privacidade", "{p}"),
])

T["nl"] = ("Privacybeleid", "Ondersteuning", "Ingangsdatum en laatst bijgewerkt: 15 december 2026", [
 ("Wie wij zijn", "Dit beleid geldt voor de iOS-game <strong>{n}</strong> (de “Game”), uitgebracht als BrickBloom door een individuele ontwikkelaar, die de verwerkingsverantwoordelijke is. Contact: {m} · {w}"),
 ("Geen accounts", "Geen accounts en geen registratie. We vragen nooit om je naam, e-mailadres of telefoonnummer."),
 ("Voortgang en iCloud", "Je voortgang wordt op je apparaat opgeslagen. Een back-up gaat naar de key-value-opslag van Apple iCloud, zodat die met hetzelfde Apple-account op een nieuw apparaat kan terugkomen. Er is geen deelfunctie. Brick Bloom ziet deze gegevens niet; we hebben geen servers."),
 ("Game Center", "Game Center biedt één ranglijst (totaal aantal adopties) en prestaties. Het is een dienst van Apple die onder het privacybeleid van Apple valt."),
 ("Meldingen", "Herinneringen zijn lokale meldingen die op je apparaat worden gepland; de toestemming wordt één keer gevraagd, na je eerste adoptie. Er wordt niets naar een server gestuurd."),
 ("Advertenties", "De Game toont advertenties van Google AdMob en via bemiddeling van Unity Ads. Je advertentie-ID (IDFA) wordt alleen gebruikt als je dat toestaat in het iOS-trackingverzoek; anders zie je niet-gepersonaliseerde advertenties. In de EER, het Verenigd Koninkrijk en Zwitserland verschijnt het toestemmingsformulier van Google (UMP); je kunt je keuze in de Game wijzigen onder {s} › {a}. Het zijn optionele beloningsadvertenties (bijvoorbeeld dubbele donaties, sneller lopen, een zeldzaam dier oproepen, direct ontgrendelen of dubbele offline-opbrengst) en een beperkt aantal tussenadvertenties na het openen van nieuwe gebieden; de aankopen {k} halen de tussenadvertenties weg, de optionele beloningsadvertenties blijven."),
 ("Aankopen", "Aankopen lopen via Apple. RevenueCat verwerkt een anonieme app-gebruikers-ID en het aankoopbewijs om te controleren wat je hebt gekocht. We zien nooit je betaalgegevens."),
 ("Gebruiksstatistieken", "Google Firebase Analytics kan anonieme gebruiksstatistieken verzamelen (bijvoorbeeld een geadopteerd dier of een geopend nieuw gebied)."),
 ("Kinderen", "De Game is niet gericht op kinderen, maar de inhoud is geschikt voor iedereen. De inhoudsclassificatie voor advertenties staat op het laagste niveau (G)."),
 ("Jouw keuzes", "Tracking: {t}. Advertenties: {s} › {a} in de Game. Vragen of verzoeken: {m}."),
 ("Privacybeleid van derden", "{l}"),
], [
 ("Contact", "Mail ons altijd via {ms}, of tik in de Game op {s} › {d}."),
 ("Hoe red ik een dier?", "Loop met brokjes in je hand naar een zwerfdier toe en blijf staan tot de vertrouwensring vol is. Dan volgt het je naar de dierenarts."),
 ("Ik was weg, waar zijn mijn donaties?", "Donaties stapelen zich op terwijl je weg bent, tot een limiet. Haal ze op als je terugkomt."),
 ("Aankopen herstellen", "Tik op {s} › {r}. Aankopen komen terug op elk apparaat met hetzelfde Apple-account."),
 ("Advertentievoorkeuren", "In de Game: {s} › {a} (zichtbaar waar toestemming vereist is), en {t}. Nadat een advertentie is getoond, verschijnt ook {b} in {s}."),
 ("Privacy", "{p}"),
])

T["pl"] = ("Polityka prywatności", "Pomoc", "Data wejścia w życie i ostatniej aktualizacji: 15 grudnia 2026", [
 ("Kim jesteśmy", "Polityka dotyczy gry na iOS <strong>{n}</strong> („Gra”), wydawanej jako BrickBloom przez indywidualnego dewelopera, który jest administratorem danych. Kontakt: {m} · {w}"),
 ("Bez kont", "Bez kont i rejestracji. Nigdy nie prosimy o imię, adres e-mail ani numer telefonu."),
 ("Postępy i iCloud", "Twoje postępy są zapisywane na urządzeniu. Kopia zapasowa trafia do magazynu klucz-wartość Apple iCloud, dzięki czemu może wrócić na nowym urządzeniu z tym samym kontem Apple. Nie ma funkcji udostępniania. Brick Bloom nie widzi tych danych; nie mamy serwerów."),
 ("Game Center", "Game Center udostępnia jedną tabelę wyników (łączna liczba adopcji) i osiągnięcia. To usługa Apple objęta polityką prywatności Apple."),
 ("Powiadomienia", "Przypomnienia to powiadomienia lokalne planowane na urządzeniu; zgoda jest pytana raz, po pierwszej adopcji. Nic nie jest wysyłane na serwer."),
 ("Reklamy", "Gra wyświetla reklamy Google AdMob oraz, przez mediację, Unity Ads. Identyfikator reklamowy (IDFA) jest używany tylko wtedy, gdy zezwolisz w oknie śledzenia iOS; w przeciwnym razie pokazujemy reklamy niespersonalizowane. W EOG, Wielkiej Brytanii i Szwajcarii wyświetlany jest formularz zgody Google (UMP), a wybór możesz zmienić w Grze w {s} › {a}. To opcjonalne reklamy z nagrodą (np. podwójne darowizny, szybszy chód, przywołanie rzadkiego zwierzaka, natychmiastowe odblokowanie, podwójne zyski offline) oraz ograniczona liczba reklam pełnoekranowych po otwarciu nowych obszarów; zakupy {k} usuwają reklamy pełnoekranowe, a opcjonalne reklamy z nagrodą zostają."),
 ("Zakupy", "Zakupy obsługuje Apple. RevenueCat przetwarza anonimowy identyfikator użytkownika aplikacji i potwierdzenie zakupu, by zweryfikować, co kupiono. Nigdy nie widzimy Twoich danych płatniczych."),
 ("Statystyki użycia", "Google Firebase Analytics może zbierać anonimowe statystyki użycia (np. adopcję zwierzaka lub otwarcie nowego obszaru)."),
 ("Dzieci", "Gra nie jest skierowana do dzieci, ale jej treść jest odpowiednia dla wszystkich. Ocena treści reklam jest ustawiona na najniższy poziom (G)."),
 ("Twoje wybory", "Śledzenie: {t}. Reklamy: {s} › {a} w Grze. Pytania lub prośby: {m}."),
 ("Polityki prywatności stron trzecich", "{l}"),
], [
 ("Kontakt", "Pisz do nas w każdej chwili: {ms}, albo wybierz w Grze {s} › {d}."),
 ("Jak uratować zwierzaka?", "Podejdź do bezdomnego zwierzaka z karmą w ręku i zostań przy nim, aż wypełni się krąg zaufania. Wtedy pójdzie za Tobą do weterynarza."),
 ("Mnie nie było, gdzie są moje darowizny?", "Darowizny gromadzą się, gdy Cię nie ma, do pewnego limitu. Odbierz je po powrocie."),
 ("Przywracanie zakupów", "Wybierz {s} › {r}. Zakupy wracają na każdym urządzeniu z tym samym kontem Apple."),
 ("Ustawienia reklam", "W Grze: {s} › {a} (widoczne tam, gdzie wymagana jest zgoda) oraz {t}. Gdy wyświetli się reklama, w {s} pojawia się też {b}."),
 ("Prywatność", "{p}"),
])

T["ru"] = ("Политика конфиденциальности", "Поддержка", "Дата вступления в силу и последнего обновления: 15 декабря 2026 г.", [
 ("Кто мы", "Эта политика относится к игре для iOS <strong>{n}</strong> («Игра»), которую под именем BrickBloom издаёт независимый разработчик; он является оператором данных. Контакты: {m} · {w}"),
 ("Без аккаунтов", "Нет ни аккаунтов, ни регистрации. Мы никогда не спрашиваем имя, e-mail или номер телефона."),
 ("Прогресс и iCloud", "Прогресс хранится на вашем устройстве. Резервная копия отправляется в хранилище «ключ-значение» Apple iCloud, чтобы вернуться на новом устройстве с тем же Apple ID. Функции общего доступа нет. Brick Bloom не видит эти данные; у нас нет серверов."),
 ("Game Center", "Game Center даёт одну таблицу лидеров (всего пристроено животных) и достижения. Это сервис Apple, на который распространяется политика конфиденциальности Apple."),
 ("Уведомления", "Напоминания — это локальные уведомления, которые планируются на устройстве; разрешение спрашивается один раз, после первого пристроенного животного. Ничего не отправляется на сервер."),
 ("Реклама", "В Игре показывается реклама Google AdMob и, через медиацию, Unity Ads. Рекламный идентификатор (IDFA) используется, только если вы разрешите это в запросе iOS на отслеживание; иначе показывается неперсонализированная реклама. В ЕЭЗ, Великобритании и Швейцарии отображается форма согласия Google (UMP); выбор можно изменить в Игре: {s} › {a}. Это необязательная реклама за награду (например, двойные пожертвования, быстрая ходьба, вызов редкого животного, мгновенное открытие, двойной доход офлайн) и ограниченное число межстраничных объявлений после открытия новых зон; покупки {k} убирают межстраничную рекламу, необязательная реклама за награду остаётся."),
 ("Покупки", "Покупки проводит Apple. RevenueCat обрабатывает анонимный идентификатор пользователя приложения и чек покупки, чтобы подтвердить, что вы купили. Платёжные данные мы не видим."),
 ("Статистика использования", "Google Firebase Analytics может собирать анонимную статистику использования (например, что животное нашло дом или открылась новая зона)."),
 ("Дети", "Игра не предназначена для детей, но её содержание подходит всем. Рейтинг рекламного контента установлен на самый низкий уровень (G)."),
 ("Ваш выбор", "Отслеживание: {t}. Реклама: {s} › {a} в Игре. Вопросы и запросы: {m}."),
 ("Политики конфиденциальности третьих сторон", "{l}"),
], [
 ("Связаться с нами", "Пишите нам в любое время: {ms}, или нажмите в Игре «{s} › {d}»."),
 ("Как спасти животное?", "Подойдите к бездомному животному с кормом в руках и оставайтесь рядом, пока не заполнится кольцо доверия. Тогда оно пойдёт за вами к ветеринару."),
 ("Меня не было, где мои пожертвования?", "Пока вас нет, пожертвования копятся до определённого предела. Заберите их, когда вернётесь."),
 ("Восстановление покупок", "Нажмите «{s} › {r}». Покупки возвращаются на любом устройстве с тем же Apple ID."),
 ("Настройки рекламы", "В Игре: {s} › {a} (показывается там, где требуется согласие), а также {t}. После показа рекламы в разделе «{s}» появляется и «{b}»."),
 ("Конфиденциальность", "{p}"),
])

T["id"] = ("Kebijakan Privasi", "Dukungan", "Berlaku dan terakhir diperbarui: 15 Desember 2026", [
 ("Siapa kami", "Kebijakan ini berlaku untuk game iOS <strong>{n}</strong> (“Game”), diterbitkan sebagai BrickBloom oleh pengembang individu yang menjadi pengendali data. Kontak: {m} · {w}"),
 ("Tanpa akun", "Tanpa akun dan tanpa pendaftaran. Kami tidak pernah meminta nama, e-mail, atau nomor teleponmu."),
 ("Progres dan iCloud", "Progresmu disimpan di perangkat. Salinan cadangan dikirim ke penyimpanan key-value Apple iCloud, sehingga bisa kembali di perangkat baru dengan Akun Apple yang sama. Tidak ada fitur berbagi. Brick Bloom tidak bisa melihat data ini; kami tidak punya server."),
 ("Game Center", "Game Center menyediakan satu papan peringkat (total adopsi) dan pencapaian. Ini layanan Apple yang tunduk pada kebijakan privasi Apple."),
 ("Notifikasi", "Pengingat adalah notifikasi lokal yang dijadwalkan di perangkatmu; izinnya ditanyakan satu kali, setelah adopsi pertamamu. Tidak ada yang dikirim ke server."),
 ("Iklan", "Game menampilkan iklan dari Google AdMob dan, lewat mediasi, Unity Ads. ID iklan (IDFA) hanya dipakai jika kamu mengizinkannya di permintaan pelacakan iOS; jika tidak, iklan yang ditampilkan tidak dipersonalisasi. Di EEA, Inggris, dan Swiss, formulir persetujuan Google (UMP) ditampilkan, dan pilihanmu bisa diubah di Game lewat {s} › {a}. Iklan berupa iklan berhadiah yang opsional (misalnya donasi dua kali lipat, berjalan lebih cepat, memanggil hewan langka, buka kunci instan, atau pendapatan offline dua kali lipat) dan sejumlah terbatas iklan sela setelah membuka area baru; pembelian {k} menghapus iklan sela, sedangkan iklan berhadiah yang opsional tetap ada."),
 ("Pembelian", "Pembelian diproses oleh Apple. RevenueCat memproses ID pengguna aplikasi anonim dan bukti pembelian untuk memverifikasi apa yang kamu beli. Kami tidak pernah melihat data pembayaranmu."),
 ("Statistik penggunaan", "Google Firebase Analytics dapat mengumpulkan statistik penggunaan anonim (misalnya hewan yang diadopsi atau area baru yang dibuka)."),
 ("Anak-anak", "Game ini tidak ditujukan untuk anak-anak, tetapi isinya cocok untuk semua orang. Peringkat konten iklan diatur ke tingkat terendah (G)."),
 ("Pilihanmu", "Pelacakan: {t}. Iklan: {s} › {a} di Game. Pertanyaan atau permintaan: {m}."),
 ("Kebijakan privasi pihak ketiga", "{l}"),
], [
 ("Hubungi kami", "Tulis ke {ms} kapan saja, atau ketuk {s} › {d} di Game."),
 ("Bagaimana menyelamatkan hewan?", "Dekati hewan terlantar sambil membawa makanan, lalu tetaplah di dekatnya sampai lingkaran kepercayaan penuh. Setelah itu ia akan mengikutimu ke dokter hewan."),
 ("Saya pergi, di mana donasi saya?", "Donasi menumpuk selama kamu pergi, sampai batas tertentu. Ambil saat kamu kembali."),
 ("Memulihkan pembelian", "Ketuk {s} › {r}. Pembelian kembali di perangkat mana pun dengan Akun Apple yang sama."),
 ("Preferensi iklan", "Di Game: {s} › {a} (muncul di wilayah yang memerlukan persetujuan), dan {t}. Setelah sebuah iklan ditampilkan, {b} juga muncul di {s}."),
 ("Privasi", "{p}"),
])

T["vi"] = ("Chính sách quyền riêng tư", "Hỗ trợ", "Có hiệu lực và cập nhật lần cuối: 15 tháng 12, 2026", [
 ("Chúng tôi là ai", "Chính sách này áp dụng cho game iOS <strong>{n}</strong> (“Game”), được phát hành dưới tên BrickBloom bởi một nhà phát triển cá nhân, là bên kiểm soát dữ liệu. Liên hệ: {m} · {w}"),
 ("Không có tài khoản", "Không có tài khoản, không cần đăng ký. Chúng tôi không bao giờ hỏi tên, e-mail hay số điện thoại của bạn."),
 ("Tiến trình và iCloud", "Tiến trình của bạn được lưu trên thiết bị. Một bản sao lưu được gửi tới bộ nhớ khóa-giá trị của Apple iCloud, nhờ đó có thể quay lại trên thiết bị mới với cùng Tài khoản Apple. Không có tính năng chia sẻ. Brick Bloom không thấy dữ liệu này; chúng tôi không có máy chủ."),
 ("Game Center", "Game Center cung cấp một bảng xếp hạng (tổng số lần nhận nuôi) và thành tích. Đây là dịch vụ của Apple theo chính sách quyền riêng tư của Apple."),
 ("Thông báo", "Lời nhắc là thông báo cục bộ được lên lịch ngay trên thiết bị; quyền chỉ được hỏi một lần, sau lần nhận nuôi đầu tiên. Không có gì được gửi lên máy chủ."),
 ("Quảng cáo", "Game hiển thị quảng cáo từ Google AdMob và qua trung gian là Unity Ads. Mã định danh quảng cáo (IDFA) chỉ được dùng nếu bạn cho phép trong hộp thoại theo dõi của iOS; nếu không, quảng cáo sẽ không được cá nhân hóa. Tại EEA, Vương quốc Anh và Thụy Sĩ, biểu mẫu đồng ý của Google (UMP) sẽ hiện ra, và bạn có thể đổi lựa chọn trong Game ở {s} › {a}. Quảng cáo gồm quảng cáo nhận thưởng tùy chọn (ví dụ: nhân đôi quyên góp, đi nhanh hơn, gọi một con vật hiếm, mở khóa ngay, nhân đôi thu nhập ngoại tuyến) và một số ít quảng cáo xen kẽ sau khi mở khu vực mới; các gói mua {k} sẽ bỏ quảng cáo xen kẽ, còn quảng cáo nhận thưởng tùy chọn vẫn giữ nguyên."),
 ("Giao dịch mua", "Giao dịch mua do Apple xử lý. RevenueCat xử lý một ID người dùng ẩn danh và biên nhận mua hàng để xác minh bạn đã mua gì. Chúng tôi không bao giờ thấy thông tin thanh toán của bạn."),
 ("Thống kê sử dụng", "Google Firebase Analytics có thể thu thập thống kê sử dụng ẩn danh (ví dụ: một con vật được nhận nuôi hoặc một khu vực mới được mở)."),
 ("Trẻ em", "Game không hướng đến trẻ em nhưng nội dung phù hợp với mọi người. Mức nội dung quảng cáo được đặt thấp nhất (G)."),
 ("Lựa chọn của bạn", "Theo dõi: {t}. Quảng cáo: {s} › {a} trong Game. Câu hỏi hoặc yêu cầu: {m}."),
 ("Chính sách quyền riêng tư của bên thứ ba", "{l}"),
], [
 ("Liên hệ", "Hãy viết cho chúng tôi bất cứ lúc nào tại {ms}, hoặc chạm {s} › {d} trong Game."),
 ("Làm sao để cứu một con vật?", "Hãy mang thức ăn đến gần một con vật bị bỏ rơi và đứng đó cho đến khi vòng tin cậy đầy. Sau đó nó sẽ đi theo bạn đến chỗ bác sĩ thú y."),
 ("Tôi vắng mặt, quyên góp của tôi ở đâu?", "Quyên góp sẽ tích lũy khi bạn vắng mặt, đến một giới hạn nhất định. Hãy thu về khi bạn quay lại."),
 ("Khôi phục giao dịch mua", "Chạm {s} › {r}. Giao dịch mua sẽ trở lại trên mọi thiết bị dùng cùng tài khoản Apple."),
 ("Tùy chọn quảng cáo", "Trong Game: {s} › {a} (hiện ở nơi cần có sự đồng ý), và {t}. Sau khi một quảng cáo đã được hiển thị, {b} cũng xuất hiện trong {s}."),
 ("Quyền riêng tư", "{p}"),
])

T["ja"] = ("プライバシーポリシー", "サポート", "施行日・最終更新日：2026年12月15日", [
 ("運営者", "本ポリシーは、個人開発者がBrickBloomの名義で公開するiOSゲーム<strong>{n}</strong>（以下「本ゲーム」）に適用されます。この開発者がデータ管理者です。連絡先：{m} · {w}"),
 ("アカウントなし", "アカウント登録は不要です。お名前、メールアドレス、電話番号をお尋ねすることはありません。"),
 ("進行状況とiCloud", "進行状況は端末に保存されます。バックアップのコピーがAppleのiCloudキー・バリュー・ストレージに保存され、同じApple Accountなら新しい端末で復元できます。共有の機能はありません。Brick Bloomはこれらのデータを見ることができず、当方のサーバーはありません。"),
 ("Game Center", "Game Centerでは、ランキング1つ（累計の里親決定数）と実績を提供します。これはAppleのサービスで、Appleのプライバシーポリシーに従います。"),
 ("通知", "通知は端末内でスケジュールされるローカル通知のみで、許可の確認は最初に里親が決まったあとに一度だけ行われます。サーバーには何も送信されません。"),
 ("広告", "本ゲームはGoogle AdMobと、メディエーション経由のUnity Adsの広告を表示します。広告識別子（IDFA）は、iOSのトラッキング許可画面で許可した場合のみ使用され、許可しない場合はパーソナライズされない広告が表示されます。EEA・英国・スイスではGoogleの同意フォーム（UMP）が表示され、選択はゲーム内の{s} › {a}で変更できます。広告は任意のリワード広告（例：寄付を2倍、歩く速さアップ、珍しい動物を呼ぶ、すぐに解放、オフライン収入を2倍）と、新しいエリアを開いた後に入る限られた回数のインタースティシャル広告です。{k}の購入でインタースティシャル広告は表示されなくなりますが、任意のリワード広告は残ります。"),
 ("購入", "購入はAppleを通じて行われます。RevenueCatは、購入内容を確認するために匿名のアプリユーザーIDと購入レシートを処理します。お支払い情報は当方では一切確認できません。"),
 ("利用統計", "Google Firebase Analyticsにより、匿名の利用統計（例：動物の里親決定や新しいエリアの開放）が収集されることがあります。"),
 ("お子様", "本ゲームはお子様向けではありませんが、どなたでも楽しめる内容です。広告のコンテンツ制限は最も低いレベル（G）に設定されています。"),
 ("選択できること", "トラッキング：{t}。広告：ゲーム内の{s} › {a}。ご質問・ご要望：{m}。"),
 ("第三者のプライバシーポリシー", "{l}"),
], [
 ("お問い合わせ", "いつでも{ms}までご連絡ください。ゲーム内の{s} › {d}からもご利用いただけます。"),
 ("動物を保護するには？", "フードを持って野良の動物のそばに歩み寄り、信頼のリングがいっぱいになるまでそこにとどまります。すると動物は動物病院までついてきます。"),
 ("留守にしていた間の寄付はどこ？", "留守の間も寄付は上限までたまります。戻ってきたら受け取ってください。"),
 ("購入の復元", "{s} › {r}をタップしてください。同じApple Accountなら、どの端末でも購入内容が戻ります。"),
 ("広告の設定", "ゲーム内：{s} › {a}（同意が必要な地域で表示）、および{t}。広告が一度表示されると、{s}に{b}も表示されます。"),
 ("プライバシー", "{p}"),
])

T["ko"] = ("개인정보 처리방침", "지원", "시행일 및 최종 업데이트: 2026년 12월 15일", [
 ("운영자", "이 방침은 개인 개발자가 BrickBloom 이름으로 배포하는 iOS 게임 <strong>{n}</strong>(이하 “게임”)에 적용되며, 이 개발자가 개인정보 처리자입니다. 문의: {m} · {w}"),
 ("계정 없음", "계정이나 가입 절차가 없습니다. 이름, 이메일, 전화번호를 요구하지 않습니다."),
 ("진행 상황과 iCloud", "진행 상황은 기기에 저장됩니다. 백업 사본은 Apple iCloud 키-값 저장소에 보관되어, 같은 Apple 계정이면 새 기기에서 복원할 수 있습니다. 공유 기능은 없습니다. Brick Bloom은 이 데이터를 볼 수 없으며 별도의 서버도 없습니다."),
 ("Game Center", "Game Center로 순위표 하나(총 입양 수)와 업적을 제공합니다. 이는 Apple의 서비스이며 Apple의 개인정보 처리방침이 적용됩니다."),
 ("알림", "알림은 기기 안에서 예약되는 로컬 알림뿐이며, 권한은 첫 입양 후 한 번만 묻습니다. 서버로 아무것도 전송되지 않습니다."),
 ("광고", "게임은 Google AdMob과, 미디에이션을 통한 Unity Ads의 광고를 표시합니다. 광고 식별자(IDFA)는 iOS 추적 허용 창에서 허용한 경우에만 사용되며, 허용하지 않으면 맞춤 설정이 아닌 광고가 표시됩니다. EEA, 영국, 스위스에서는 Google 동의 양식(UMP)이 표시되고, 선택은 게임 안의 {s} › {a}에서 바꿀 수 있습니다. 광고는 선택형 보상 광고(예: 기부금 2배, 더 빠른 걸음, 희귀 동물 부르기, 즉시 잠금 해제, 오프라인 수익 2배)와 새 구역을 연 뒤 제한된 횟수로 나오는 전면 광고입니다. {k} 구매를 하면 전면 광고가 사라지고, 선택형 보상 광고는 그대로 남습니다."),
 ("구매", "구매는 Apple을 통해 처리됩니다. RevenueCat은 구매 내역을 확인하기 위해 익명의 앱 사용자 ID와 구매 영수증을 처리합니다. 결제 정보는 저희가 볼 수 없습니다."),
 ("이용 통계", "Google Firebase Analytics로 익명의 이용 통계(예: 동물 입양, 새 구역 열기)가 수집될 수 있습니다."),
 ("어린이", "게임은 어린이를 대상으로 하지 않지만 누구나 즐길 수 있는 내용입니다. 광고 콘텐츠 등급은 가장 낮은 수준(G)으로 설정되어 있습니다."),
 ("선택 사항", "추적: {t}. 광고: 게임 안의 {s} › {a}. 문의 및 요청: {m}."),
 ("제3자 개인정보 처리방침", "{l}"),
], [
 ("문의하기", "언제든지 {ms}(으)로 보내 주시거나, 게임 안의 {s} › {d}을(를) 눌러 주세요."),
 ("동물은 어떻게 구조하나요?", "사료를 들고 길 잃은 동물 가까이 다가가 신뢰 링이 가득 찰 때까지 곁에 머무르세요. 그러면 동물이 수의사에게 가는 길을 따라옵니다."),
 ("자리를 비웠는데 기부금은 어디 있나요?", "자리를 비운 동안에도 기부금은 한도까지 쌓입니다. 돌아와서 받아 가세요."),
 ("구매 복원", "{s} › {r}을(를) 누르세요. 같은 Apple 계정이면 어느 기기에서나 구매 내역이 돌아옵니다."),
 ("광고 설정", "게임 안: {s} › {a}(동의가 필요한 지역에서 표시), 그리고 {t}. 광고가 한 번 표시된 뒤에는 {s}에 {b}도 나타납니다."),
 ("개인정보", "{p}"),
])

T["zh"] = ("隐私政策", "支持", "生效日期及最后更新：2026年12月15日", [
 ("我们是谁", "本政策适用于由个人开发者以 BrickBloom 名义发行的 iOS 游戏 <strong>{n}</strong>（“游戏”），该开发者为数据控制者。联系方式：{m} · {w}"),
 ("没有账号", "没有账号，也无需注册。我们从不索取你的姓名、邮箱或电话号码。"),
 ("进度与 iCloud", "你的游戏进度保存在设备上。备份副本会存入 Apple iCloud 键值存储，因此使用同一 Apple 账户可在新设备上恢复。游戏没有共享功能。Brick Bloom 看不到这些数据，我们也没有服务器。"),
 ("Game Center", "Game Center 提供一个排行榜（领养总数）和成就。这是 Apple 的服务，受 Apple 隐私政策约束。"),
 ("通知", "提醒仅为在你的设备上本地安排的通知；权限只会在首次领养后询问一次。不会向任何服务器发送内容。"),
 ("广告", "游戏展示来自 Google AdMob 的广告，以及通过聚合接入的 Unity Ads 广告。仅当你在 iOS 跟踪提示中允许时才会使用广告标识符（IDFA）；否则展示非个性化广告。在欧洲经济区、英国和瑞士会显示 Google 的同意表单（UMP），你可以在游戏的 {s} › {a} 中更改选择。广告包括可选的激励广告（例如捐款翻倍、走得更快、召唤稀有动物、立即解锁、离线收益翻倍），以及开启新区域后数量有限的插屏广告；购买{k}后将不再出现插屏广告，可选的激励广告仍会保留。"),
 ("购买", "购买由 Apple 处理。RevenueCat 会处理一个匿名的应用用户 ID 和购买凭据，用于核实你购买的内容。我们不会看到你的支付信息。"),
 ("使用统计", "Google Firebase Analytics 可能收集匿名的使用统计（例如某只动物被领养或开启了新区域）。"),
 ("儿童", "本游戏并非面向儿童，但内容适合所有人。广告内容分级已设为最低级别（G）。"),
 ("你的选择", "跟踪：{t}。广告：游戏内的 {s} › {a}。问题或请求：{m}。"),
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
 "tr": [("Saklama", "Cihazdaki ve iCloud'daki veriler siz silene kadar saklanır (Oyunu silin; iCloud verisini iOS Ayarlar › Apple Hesabı › iCloud › Depolama Alanını Yönet'ten silin). Reklam, analitik ve RevenueCat verileri ilgili sağlayıcının politikasına göre saklanır. Sunucumuz yoktur."),
  ("Uluslararası aktarım", "Sağlayıcılar (Google, Unity, RevenueCat, Apple) verileri ülkeniz dışında, ABD dahil, standart sözleşme maddeleri (GDPR) ve KVKK madde 9 gibi güvencelerle işleyebilir."),
  ("Haklarınız", "GDPR kapsamında (AB/AEA, Birleşik Krallık) erişim, düzeltme, silme, kısıtlama, taşınabilirlik, itiraz ve onayı geri çekme haklarına sahipsiniz; veri koruma otoritenize şikâyet edebilirsiniz. Türkiye'deki kullanıcılar KVKK madde 11'deki haklara sahiptir. Hesap ve sunucumuz olmadığından elimizde kimliğinizle bağlı veri yoktur; sağlayıcılardaki veriler için {m} adresine yazın, 30 gün içinde yanıtlarız.")],
 "en": [("Retention", "Data on your device and in iCloud is kept until you delete it (delete the Game; remove iCloud data in iOS Settings › Apple Account › iCloud › Manage Storage). Ad, analytics and RevenueCat data is kept according to the respective provider’s policy. We run no servers."),
  ("International transfers", "Providers (Google, Unity, RevenueCat, Apple) may process data outside your country, including in the United States, under safeguards such as standard contractual clauses (GDPR) and Article 9 of Turkey’s KVKK."),
  ("Your rights", "Under the GDPR (EU/EEA, UK) you have the rights of access, rectification, erasure, restriction, portability, objection and withdrawal of consent, and you may complain to your data protection authority. Users in Turkey have the rights in Article 11 of the KVKK. We have no accounts or servers, so we hold no data linked to your identity; for data held by providers, e-mail {m} and we will answer within 30 days.")],
 "de": [("Speicherdauer", "Daten auf deinem Gerät und in iCloud bleiben gespeichert, bis du sie löschst (Spiel löschen; iCloud-Daten in den iOS-Einstellungen › Apple-Account › iCloud › Speicher verwalten entfernen). Werbe-, Analyse- und RevenueCat-Daten werden nach der Richtlinie des jeweiligen Anbieters gespeichert. Wir betreiben keine Server."),
  ("Internationale Übermittlung", "Anbieter (Google, Unity, RevenueCat, Apple) können Daten außerhalb deines Landes verarbeiten, auch in den USA, mit Garantien wie Standardvertragsklauseln (DSGVO) und Art. 9 des türkischen KVKK."),
  ("Deine Rechte", "Nach der DSGVO (EU/EWR, UK) hast du Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung, Übertragbarkeit, Widerspruch und Widerruf der Einwilligung und kannst dich bei deiner Datenschutzbehörde beschweren. Nutzer in der Türkei haben die Rechte nach Art. 11 KVKK. Wir haben weder Konten noch Server und speichern keine Daten mit Personenbezug zu dir; für Daten bei Anbietern schreib an {m}, wir antworten innerhalb von 30 Tagen.")],
 "es": [("Conservación", "Los datos de tu dispositivo y de iCloud se conservan hasta que los borres (borra el Juego; elimina los datos de iCloud en Ajustes de iOS › Cuenta de Apple › iCloud › Gestionar almacenamiento). Los datos de anuncios, analítica y RevenueCat se conservan según la política de cada proveedor. No tenemos servidores."),
  ("Transferencias internacionales", "Los proveedores (Google, Unity, RevenueCat, Apple) pueden tratar datos fuera de tu país, incluido Estados Unidos, con garantías como las cláusulas contractuales tipo (RGPD) y el artículo 9 de la KVKK turca."),
  ("Tus derechos", "Según el RGPD (UE/EEE, Reino Unido) tienes derecho de acceso, rectificación, supresión, limitación, portabilidad, oposición y retirada del consentimiento, y puedes reclamar ante tu autoridad de protección de datos. Los usuarios en Turquía tienen los derechos del artículo 11 de la KVKK. No tenemos cuentas ni servidores, así que no guardamos datos vinculados a tu identidad; para datos en poder de proveedores, escribe a {m} y responderemos en 30 días.")],
 "fr": [("Conservation", "Les données sur ton appareil et dans iCloud sont conservées jusqu’à ce que tu les supprimes (supprime le Jeu ; efface les données iCloud dans Réglages iOS › Compte Apple › iCloud › Gérer le stockage). Les données publicitaires, d’analyse et RevenueCat sont conservées selon la politique de chaque fournisseur. Nous n’avons aucun serveur."),
  ("Transferts internationaux", "Les fournisseurs (Google, Unity, RevenueCat, Apple) peuvent traiter des données hors de ton pays, notamment aux États-Unis, avec des garanties telles que les clauses contractuelles types (RGPD) et l’article 9 de la KVKK turque."),
  ("Tes droits", "Selon le RGPD (UE/EEE, Royaume-Uni), tu disposes des droits d’accès, de rectification, d’effacement, de limitation, de portabilité, d’opposition et de retrait du consentement, et tu peux saisir ton autorité de protection des données. Les utilisateurs en Turquie ont les droits de l’article 11 de la KVKK. Nous n’avons ni comptes ni serveurs et ne détenons aucune donnée liée à ton identité ; pour les données chez les fournisseurs, écris à {m}, nous répondons sous 30 jours.")],
 "it": [("Conservazione", "I dati sul dispositivo e in iCloud vengono conservati finché non li elimini (elimina il Gioco; rimuovi i dati iCloud in Impostazioni iOS › Account Apple › iCloud › Gestisci spazio). I dati di pubblicità, analisi e RevenueCat sono conservati secondo la politica di ciascun fornitore. Non abbiamo server."),
  ("Trasferimenti internazionali", "I fornitori (Google, Unity, RevenueCat, Apple) possono trattare dati fuori dal tuo paese, anche negli Stati Uniti, con garanzie come le clausole contrattuali standard (GDPR) e l’articolo 9 della KVKK turca."),
  ("I tuoi diritti", "Ai sensi del GDPR (UE/SEE, Regno Unito) hai diritto di accesso, rettifica, cancellazione, limitazione, portabilità, opposizione e revoca del consenso, e puoi presentare reclamo alla tua autorità per la protezione dei dati. Gli utenti in Turchia hanno i diritti dell’articolo 11 della KVKK. Non abbiamo account né server e non conserviamo dati collegati alla tua identità; per i dati presso i fornitori scrivi a {m}, risponderemo entro 30 giorni.")],
 "pt": [("Retenção", "Os dados no aparelho e no iCloud são mantidos até você apagá-los (apague o Jogo; remova os dados do iCloud em Ajustes do iOS › Conta Apple › iCloud › Gerenciar Armazenamento). Dados de anúncios, análise e RevenueCat são mantidos conforme a política de cada provedor. Não temos servidores."),
  ("Transferências internacionais", "Os provedores (Google, Unity, RevenueCat, Apple) podem tratar dados fora do seu país, inclusive nos Estados Unidos, com garantias como cláusulas contratuais padrão (GDPR) e o artigo 9 da KVKK turca."),
  ("Seus direitos", "Pelo GDPR (UE/EEE, Reino Unido) você tem direito de acesso, retificação, exclusão, limitação, portabilidade, oposição e retirada do consentimento, e pode reclamar à sua autoridade de proteção de dados. Usuários na Turquia têm os direitos do artigo 11 da KVKK. Não temos contas nem servidores e não guardamos dados ligados à sua identidade; para dados em poder dos provedores, escreva para {m} e responderemos em até 30 dias.")],
 "nl": [("Bewaartermijn", "Gegevens op je apparaat en in iCloud blijven bewaard tot je ze verwijdert (verwijder de Game; wis iCloud-gegevens via iOS-instellingen › Apple-account › iCloud › Opslag beheren). Advertentie-, analyse- en RevenueCat-gegevens worden bewaard volgens het beleid van de betreffende aanbieder. We hebben geen servers."),
  ("Internationale doorgifte", "Aanbieders (Google, Unity, RevenueCat, Apple) kunnen gegevens buiten je land verwerken, onder meer in de Verenigde Staten, met waarborgen zoals standaardcontractbepalingen (AVG) en artikel 9 van de Turkse KVKK."),
  ("Jouw rechten", "Onder de AVG (EU/EER, VK) heb je recht op inzage, rectificatie, wissing, beperking, overdraagbaarheid, bezwaar en intrekking van toestemming, en kun je klagen bij je gegevensbeschermingsautoriteit. Gebruikers in Turkije hebben de rechten uit artikel 11 van de KVKK. We hebben geen accounts of servers en bewaren geen gegevens die aan jouw identiteit gekoppeld zijn; voor gegevens bij aanbieders mail je {m}, we antwoorden binnen 30 dagen.")],
 "pl": [("Przechowywanie", "Dane na urządzeniu i w iCloud są przechowywane, dopóki ich nie usuniesz (usuń Grę; dane iCloud usuń w Ustawieniach iOS › Konto Apple › iCloud › Zarządzaj pamięcią). Dane reklamowe, analityczne i RevenueCat są przechowywane zgodnie z polityką danego dostawcy. Nie mamy serwerów."),
  ("Przekazywanie za granicę", "Dostawcy (Google, Unity, RevenueCat, Apple) mogą przetwarzać dane poza Twoim krajem, także w USA, na podstawie zabezpieczeń takich jak standardowe klauzule umowne (RODO) i art. 9 tureckiej KVKK."),
  ("Twoje prawa", "Na podstawie RODO (UE/EOG, Wielka Brytania) masz prawo dostępu, sprostowania, usunięcia, ograniczenia, przenoszenia, sprzeciwu i wycofania zgody oraz możesz złożyć skargę do organu ochrony danych. Użytkownicy w Turcji mają prawa z art. 11 KVKK. Nie mamy kont ani serwerów, więc nie przechowujemy danych powiązanych z Twoją tożsamością; w sprawie danych u dostawców napisz na {m}, odpowiemy w ciągu 30 dni.")],
 "ru": [("Хранение", "Данные на устройстве и в iCloud хранятся, пока вы их не удалите (удалите Игру; данные iCloud удаляются в Настройки iOS › Учётная запись Apple › iCloud › Управление хранилищем). Данные рекламы, аналитики и RevenueCat хранятся по правилам соответствующего поставщика. У нас нет серверов."),
  ("Международная передача", "Поставщики (Google, Unity, RevenueCat, Apple) могут обрабатывать данные за пределами вашей страны, в том числе в США, с гарантиями, такими как стандартные договорные условия (GDPR) и статья 9 турецкого закона KVKK."),
  ("Ваши права", "По GDPR (ЕС/ЕЭЗ, Великобритания) вы вправе получать доступ, исправлять, удалять, ограничивать обработку, переносить данные, возражать и отзывать согласие, а также подать жалобу в орган по защите данных. Пользователи в Турции имеют права по статье 11 KVKK. У нас нет аккаунтов и серверов, поэтому мы не храним данные, связанные с вашей личностью; по данным у поставщиков пишите на {m}, мы ответим в течение 30 дней.")],
 "id": [("Penyimpanan", "Data di perangkat dan di iCloud disimpan sampai kamu menghapusnya (hapus Game; hapus data iCloud di Pengaturan iOS › Akun Apple › iCloud › Kelola Penyimpanan). Data iklan, analitik, dan RevenueCat disimpan sesuai kebijakan masing-masing penyedia. Kami tidak punya server."),
  ("Transfer internasional", "Penyedia (Google, Unity, RevenueCat, Apple) dapat memproses data di luar negaramu, termasuk di Amerika Serikat, dengan perlindungan seperti klausul kontrak standar (GDPR) dan Pasal 9 KVKK Turki."),
  ("Hakmu", "Berdasarkan GDPR (UE/EEA, Inggris) kamu berhak atas akses, perbaikan, penghapusan, pembatasan, portabilitas, keberatan, dan penarikan persetujuan, serta dapat mengadu ke otoritas perlindungan datamu. Pengguna di Turki memiliki hak menurut Pasal 11 KVKK. Kami tidak punya akun maupun server, jadi tidak menyimpan data yang terkait identitasmu; untuk data di penyedia, kirim e-mail ke {m}, kami jawab dalam 30 hari.")],
 "vi": [("Thời gian lưu trữ", "Dữ liệu trên thiết bị và trong iCloud được giữ đến khi bạn xóa (xóa Game; xóa dữ liệu iCloud tại Cài đặt iOS › Tài khoản Apple › iCloud › Quản lý dung lượng). Dữ liệu quảng cáo, phân tích và RevenueCat được lưu theo chính sách của từng nhà cung cấp. Chúng tôi không có máy chủ."),
  ("Chuyển dữ liệu quốc tế", "Các nhà cung cấp (Google, Unity, RevenueCat, Apple) có thể xử lý dữ liệu ngoài quốc gia của bạn, kể cả tại Hoa Kỳ, với các biện pháp bảo vệ như điều khoản hợp đồng tiêu chuẩn (GDPR) và Điều 9 của KVKK Thổ Nhĩ Kỳ."),
  ("Quyền của bạn", "Theo GDPR (EU/EEA, Anh), bạn có quyền truy cập, chỉnh sửa, xóa, hạn chế, di chuyển dữ liệu, phản đối và rút lại sự đồng ý, và có thể khiếu nại với cơ quan bảo vệ dữ liệu. Người dùng ở Thổ Nhĩ Kỳ có các quyền theo Điều 11 KVKK. Chúng tôi không có tài khoản hay máy chủ nên không giữ dữ liệu gắn với danh tính của bạn; với dữ liệu ở nhà cung cấp, hãy gửi e-mail tới {m}, chúng tôi trả lời trong 30 ngày.")],
 "ja": [("保存期間", "端末とiCloud上のデータは、お客様が削除するまで保存されます（ゲームを削除し、iCloudのデータはiOSの設定 › Apple Account › iCloud › ストレージを管理 で削除）。広告・分析・RevenueCatのデータは各事業者のポリシーに従って保存されます。当方のサーバーはありません。"),
  ("国際的なデータ移転", "事業者（Google、Unity、RevenueCat、Apple）は、標準契約条項（GDPR）やトルコKVKK第9条などの保護措置のもと、米国を含むお住まいの国の外でデータを処理することがあります。"),
  ("お客様の権利", "GDPR（EU/EEA、英国）では、アクセス、訂正、削除、制限、ポータビリティ、異議申立て、同意の撤回の権利があり、データ保護当局に苦情を申し立てることもできます。トルコの利用者にはKVKK第11条の権利があります。当方にはアカウントもサーバーもなく、お客様個人に結び付くデータは保有していません。事業者が保有するデータについては{m}までご連絡ください。30日以内に回答します。")],
 "ko": [("보관", "기기와 iCloud의 데이터는 직접 삭제할 때까지 보관됩니다(게임을 삭제하고, iCloud 데이터는 iOS 설정 › Apple 계정 › iCloud › 저장 공간 관리에서 삭제). 광고, 분석, RevenueCat 데이터는 각 제공업체의 정책에 따라 보관됩니다. 저희는 서버가 없습니다."),
  ("국제 전송", "제공업체(Google, Unity, RevenueCat, Apple)는 표준계약조항(GDPR), 튀르키예 KVKK 제9조 등의 보호 장치 아래 미국을 포함해 거주 국가 밖에서 데이터를 처리할 수 있습니다."),
  ("이용자의 권리", "GDPR(EU/EEA, 영국)에 따라 열람, 정정, 삭제, 처리 제한, 이동, 반대, 동의 철회의 권리가 있으며 데이터 보호 당국에 민원을 제기할 수 있습니다. 튀르키예 이용자는 KVKK 제11조의 권리를 가집니다. 저희는 계정도 서버도 없어 신원과 연결된 데이터를 보유하지 않습니다. 제공업체가 가진 데이터는 {m}으로 문의해 주시면 30일 안에 답변드립니다.")],
 "zh": [("保存期限", "设备和 iCloud 中的数据会保存到你自行删除为止（删除游戏；iCloud 数据请在 iOS 设置 › Apple 账户 › iCloud › 管理储存空间 中删除）。广告、分析和 RevenueCat 的数据按各服务商的政策保存。我们没有服务器。"),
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
