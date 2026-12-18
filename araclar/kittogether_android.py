"""Kittogether gizlilik, kullanım şartları ve destek sayfalarına Android (Google Play) eki, 15 dil.

Sayfalar 95af979'dan (2026-12-18, Firebase + şifreli sohbet) beri elle yazılı HTML; kittogether_hukuk.py eski iCloud sürümünü üretir,
çalıştırılmaz. Bu betik mevcut HTML'e Android maddelerini ekler: 1. madde "iOS ve Android", Game Center yalnız iOS, satın almalarda
Google Play Faturalandırma, 19. madde "Android" (reklam kimliği, otomatik yedek, bildirim izni, fotoğraf), şartlarda Google Play
Hizmet Şartları, destekte Google Play'den kurulum, geri yükleme ve Android reklam ayarı. İki kez çalıştırılırsa bir şey değiştirmez.
Kaynak: oyun deposu ~/Projeler/kittogether docs/android.md, Unity/Assets/Plugins/Android (izinler, Auto Backup), AAB manifesti.
Kullanım: python3 araclar/kittogether_android.py   (çıkış 0 = her dilde her değişiklik uygulandı ya da zaten vardı)
"""
import re, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent / "kittogether"
ISARET = "<!-- android-eki -->"
PLAY_TOS = "https://play.google.com/about/play-terms/"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

# dil: (1. maddedeki "iOS oyunu" ifadesi eski → yeni [gizlilik ve şartlar için seçenekler])
BIR = {
 "tr": [("iOS oyununu", "iOS ve Android oyununu")],
 "en": [("the iOS game", "the iOS and Android game")],
 "de": [("das iOS-Spiel", "das iOS- und Android-Spiel")],
 "es": [("el juego de iOS", "el juego para iOS y Android")],
 "fr": [("le jeu iOS", "le jeu iOS et Android")],
 "it": [("il gioco iOS", "il gioco per iOS e Android")],
 "pt": [("o jogo de iOS", "o jogo para iOS e Android"), ("o jogo para iOS", "o jogo para iOS e Android")],
 "nl": [("de iOS-game", "de iOS- en Android-game")],
 "pl": [("gry na iOS", "gry na iOS i Androida")],
 "ru": [("игре для iOS", "игре для iOS и Android")],
 "id": [("game iOS", "game iOS dan Android")],
 "vi": [("game iOS", "game iOS và Android")],
 "ja": [("iOSゲーム", "iOS・Android向けゲーム")],
 "ko": [("iOS 게임", "iOS 및 Android 게임")],
 "zh": [("iOS 游戏", "iOS 和 Android 游戏")],
}

# gizlilik 8. madde: (başlık, gövde)
GC = {
 "tr": ("8. Game Center (iOS)", "iOS’ta sıralama tabloları ve başarımlar Apple’ın hizmeti Game Center ile çalışır ve Apple’ın gizlilik politikasına tabidir. Android sürümü Game Center’ı da Google Play Games’i de kullanmaz."),
 "en": ("8. Game Center (iOS)", "On iOS, leaderboards and achievements use Apple Game Center, an Apple service under Apple’s privacy policy. The Android version uses neither Game Center nor Google Play Games."),
 "de": ("8. Game Center (iOS)", "Unter iOS nutzen Bestenlisten und Erfolge Apple Game Center, einen Dienst von Apple, für den die Datenschutzerklärung von Apple gilt. Die Android-Version nutzt weder Game Center noch Google Play Games."),
 "es": ("8. Game Center (iOS)", "En iOS, las clasificaciones y los logros usan Apple Game Center, un servicio de Apple sujeto a su política de privacidad. La versión de Android no usa Game Center ni Google Play Games."),
 "fr": ("8. Game Center (iOS)", "Sur iOS, les classements et les succès utilisent Apple Game Center, un service d’Apple soumis à la politique de confidentialité d’Apple. La version Android n’utilise ni Game Center ni Google Play Jeux."),
 "it": ("8. Game Center (iOS)", "Su iOS le classifiche e gli obiettivi usano Apple Game Center, un servizio Apple soggetto all’informativa sulla privacy di Apple. La versione Android non usa né Game Center né Google Play Giochi."),
 "pt": ("8. Game Center (iOS)", "No iOS, os rankings e as conquistas usam o Apple Game Center, um serviço da Apple sujeito à política de privacidade da Apple. A versão para Android não usa o Game Center nem o Google Play Games."),
 "nl": ("8. Game Center (iOS)", "Op iOS gebruiken ranglijsten en prestaties Apple Game Center, een dienst van Apple die onder het privacybeleid van Apple valt. De Android-versie gebruikt geen Game Center en geen Google Play Games."),
 "pl": ("8. Game Center (iOS)", "Na iOS tabele wyników i osiągnięcia korzystają z Apple Game Center, usługi Apple objętej polityką prywatności Apple. Wersja na Androida nie korzysta z Game Center ani z Gier Google Play."),
 "ru": ("8. Game Center (iOS)", "В iOS таблицы лидеров и достижения работают через Apple Game Center, сервис Apple, на который распространяется политика конфиденциальности Apple. Версия для Android не использует ни Game Center, ни Google Play Игры."),
 "id": ("8. Game Center (iOS)", "Di iOS, papan peringkat dan pencapaian memakai Apple Game Center, layanan Apple yang tunduk pada kebijakan privasi Apple. Versi Android tidak memakai Game Center maupun Google Play Game."),
 "vi": ("8. Game Center (iOS)", "Trên iOS, bảng xếp hạng và thành tựu dùng Apple Game Center, một dịch vụ của Apple theo chính sách quyền riêng tư của Apple. Phiên bản Android không dùng Game Center và cũng không dùng Google Play Games."),
 "ja": ("8. Game Center（iOS）", "iOSでは、ランキングと実績にAppleのサービスであるGame Centerを使用し、Appleのプライバシーポリシーに従います。Android版はGame CenterもGoogle Play Gamesも使用しません。"),
 "ko": ("8. Game Center(iOS)", "iOS에서 순위표와 업적은 Apple의 서비스인 Game Center를 사용하며 Apple의 개인정보 처리방침이 적용됩니다. Android 버전은 Game Center와 Google Play 게임즈를 사용하지 않습니다."),
 "zh": ("8. Game Center（iOS）", "在 iOS 上，排行榜和成就使用 Apple 的服务 Game Center，受 Apple 隐私政策约束。Android 版本不使用 Game Center，也不使用 Google Play 游戏。"),
}

# gizlilik 10. madde gövdesi
SATIN = {
 "tr": "iPhone ve iPad’de satın almaları Apple (App Store), Android’de Google Play Faturalandırma işler. RevenueCat, satın aldığınızı doğrulamak için anonim bir uygulama kullanıcı kimliğini ve satın alma geçmişinizi (makbuz) işler. Ödeme bilgilerinizi hiç görmeyiz.",
 "en": "On iPhone and iPad, purchases are handled by Apple (App Store); on Android, by Google Play Billing. RevenueCat processes an anonymous app user ID and your purchase history (receipt) to verify what you bought. We never see your payment details.",
 "de": "Auf iPhone und iPad laufen Käufe über Apple (App Store), unter Android über Google Play Billing. RevenueCat verarbeitet eine anonyme App-Nutzer-ID und deinen Kaufverlauf (Kaufbeleg), um deinen Kauf zu prüfen. Deine Zahlungsdaten sehen wir nie.",
 "es": "En iPhone y iPad, las compras las gestiona Apple (App Store); en Android, Google Play Billing. RevenueCat procesa un ID de usuario anónimo de la app y tu historial de compras (recibo) para verificar lo que compraste. Nunca vemos tus datos de pago.",
 "fr": "Sur iPhone et iPad, les achats passent par Apple (App Store) ; sur Android, par Google Play Billing. RevenueCat traite un identifiant utilisateur anonyme et ton historique d’achats (reçu) pour vérifier ce que tu as acheté. Nous ne voyons jamais tes informations de paiement.",
 "it": "Su iPhone e iPad gli acquisti sono gestiti da Apple (App Store), su Android da Google Play Billing. RevenueCat elabora un ID utente anonimo dell’app e la cronologia degli acquisti (ricevuta) per verificare ciò che hai comprato. Non vediamo mai i tuoi dati di pagamento.",
 "pt": "No iPhone e no iPad, as compras são feitas pela Apple (App Store); no Android, pelo Google Play Faturamento. A RevenueCat processa um ID de usuário anônimo do app e seu histórico de compras (recibo) para verificar o que você comprou. Nunca vemos seus dados de pagamento.",
 "nl": "Op iPhone en iPad lopen aankopen via Apple (App Store), op Android via Google Play Billing. RevenueCat verwerkt een anonieme app-gebruikers-ID en je aankoopgeschiedenis (aankoopbewijs) om te controleren wat je hebt gekocht. We zien nooit je betaalgegevens.",
 "pl": "Na iPhonie i iPadzie zakupy obsługuje Apple (App Store), na Androidzie Płatności Google Play. RevenueCat przetwarza anonimowy identyfikator użytkownika aplikacji i historię zakupów (potwierdzenie), by zweryfikować, co kupiono. Nigdy nie widzimy Twoich danych płatniczych.",
 "ru": "На iPhone и iPad покупки проводит Apple (App Store), на Android — Google Play Billing. RevenueCat обрабатывает анонимный идентификатор пользователя приложения и историю покупок (чек), чтобы подтвердить, что вы купили. Платёжные данные мы не видим.",
 "id": "Di iPhone dan iPad, pembelian diproses oleh Apple (App Store); di Android, oleh Layanan Penagihan Google Play. RevenueCat memproses ID pengguna aplikasi anonim dan riwayat pembelian (bukti pembelian) untuk memverifikasi apa yang kamu beli. Kami tidak pernah melihat data pembayaranmu.",
 "vi": "Trên iPhone và iPad, giao dịch mua do Apple (App Store) xử lý; trên Android, do Google Play Billing xử lý. RevenueCat xử lý một ID người dùng ẩn danh và lịch sử mua hàng (biên nhận) để xác minh bạn đã mua gì. Chúng tôi không bao giờ thấy thông tin thanh toán của bạn.",
 "ja": "iPhoneとiPadでの購入はApple（App Store）、Androidでの購入はGoogle Play 課金システムを通じて行われます。RevenueCatは、購入内容を確認するために匿名のアプリユーザーIDと購入履歴（レシート）を処理します。お支払い情報は当方では一切確認できません。",
 "ko": "iPhone과 iPad에서는 Apple(App Store), Android에서는 Google Play 결제 시스템을 통해 구매가 처리됩니다. RevenueCat은 구매 내역을 확인하기 위해 익명의 앱 사용자 ID와 구매 기록(영수증)을 처리합니다. 결제 정보는 저희가 볼 수 없습니다.",
 "zh": "在 iPhone 和 iPad 上，购买由 Apple（App Store）处理；在 Android 上，由 Google Play 结算系统处理。RevenueCat 会处理一个匿名的应用用户 ID 和你的购买记录（凭据），用于核实你购买的内容。我们不会看到你的支付信息。",
}

# gizlilik 19. madde: (başlık, [reklam kimliği, yedek, bildirim, fotoğraf])
ANDROID = {
 "tr": ("19. Android", [
  "<strong>Reklam kimliği:</strong> Android’de reklam ve analitik SDK’ları Android reklam kimliğini (AD_ID izni) okuyabilir. Android’de takip izni penceresi yoktur; bu kimliği Android Ayarlar › Gizlilik › Reklamlar bölümünden sıfırlayabilir ya da silebilirsiniz (yol cihaza göre değişebilir). Google’ın onay formu (UMP) 9. maddedeki gibi çalışır.",
  "<strong>Yedek:</strong> Android’in otomatik yedeği Oyunun cihazdaki verisini (anonim kimliğiniz ve oturumunuz, sohbet anahtarı, ayarlar) Google hesabınıza yedekleyebilir; böylece yeniden kurunca aynı eve dönersiniz. Yedeği Android ayarlarından kapatabilirsiniz.",
  "<strong>Bildirimler:</strong> Android 13 ve sonrasında Oyun bildirim iznini açılışta değil, oyun içinde ilgili yerde sorar. Hatırlatmalar cihazınızda kurulur ve cihaz yeniden başlayınca yeniden kurulur.",
  "<strong>Fotoğraflar:</strong> Kaydettiğiniz fotoğraf Resimler/Kittogether klasörüne yazılır; Android 9 ve öncesinde bunun için depolama izni gerekir."]),
 "en": ("19. Android", [
  "<strong>Advertising ID:</strong> on Android, the ad and analytics SDKs may read the Android advertising ID (AD_ID permission). There is no tracking prompt on Android; you can reset or delete the ID in Android Settings › Privacy › Ads (the path may vary by device). Google’s consent form (UMP) works as described in section 9.",
  "<strong>Backup:</strong> Android’s automatic backup may save the Game’s on-device data (your anonymous ID and sign-in, the chat key, settings) to your Google account, so you return to the same home after reinstalling. You can turn backup off in Android Settings.",
  "<strong>Notifications:</strong> on Android 13 and later, the Game asks for notification permission at the relevant point in the game, not at launch. Reminders are scheduled on your device and set again after a restart.",
  "<strong>Photos:</strong> a photo you save is written to Pictures/Kittogether; on Android 9 and earlier this needs the storage permission."]),
 "de": ("19. Android", [
  "<strong>Werbe-ID:</strong> Unter Android können die Werbe- und Analyse-SDKs die Android-Werbe-ID lesen (Berechtigung AD_ID). Unter Android gibt es keine Tracking-Abfrage; du kannst die ID in den Android-Einstellungen › Datenschutz › Werbung zurücksetzen oder löschen (der Pfad kann je nach Gerät abweichen). Googles Einwilligungsformular (UMP) funktioniert wie in Abschnitt 9 beschrieben.",
  "<strong>Sicherung:</strong> Die automatische Sicherung von Android kann die Daten des Spiels auf dem Gerät (deine anonyme ID und Anmeldung, den Chat-Schlüssel, Einstellungen) in deinem Google-Konto sichern, damit du nach einer Neuinstallation ins selbe Zuhause zurückkehrst. Die Sicherung kannst du in den Android-Einstellungen ausschalten.",
  "<strong>Benachrichtigungen:</strong> Ab Android 13 fragt das Spiel die Benachrichtigungsberechtigung an passender Stelle im Spiel ab, nicht beim Start. Erinnerungen werden auf deinem Gerät geplant und nach einem Neustart neu eingerichtet.",
  "<strong>Fotos:</strong> Ein gespeichertes Foto wird unter Bilder/Kittogether abgelegt; unter Android 9 und älter braucht das die Speicherberechtigung."]),
 "es": ("19. Android", [
  "<strong>ID de publicidad:</strong> en Android, los SDK de anuncios y analítica pueden leer el ID de publicidad de Android (permiso AD_ID). En Android no hay aviso de rastreo; puedes restablecer o eliminar el ID en Ajustes de Android › Privacidad › Anuncios (la ruta puede variar según el dispositivo). El formulario de consentimiento de Google (UMP) funciona como se describe en el apartado 9.",
  "<strong>Copia de seguridad:</strong> la copia de seguridad automática de Android puede guardar los datos del Juego en el dispositivo (tu ID anónimo y tu sesión, la clave del chat, los ajustes) en tu cuenta de Google, para que vuelvas al mismo hogar al reinstalar. Puedes desactivarla en los ajustes de Android.",
  "<strong>Notificaciones:</strong> en Android 13 y posteriores, el Juego pide el permiso de notificaciones en el momento oportuno del juego, no al abrirlo. Los recordatorios se programan en tu dispositivo y se vuelven a programar tras reiniciarlo.",
  "<strong>Fotos:</strong> una foto que guardas se escribe en Imágenes/Kittogether; en Android 9 y anteriores se necesita el permiso de almacenamiento."]),
 "fr": ("19. Android", [
  "<strong>Identifiant publicitaire :</strong> sur Android, les SDK de publicité et d’analyse peuvent lire l’identifiant publicitaire Android (autorisation AD_ID). Il n’y a pas de demande de suivi sur Android ; tu peux réinitialiser ou supprimer l’identifiant dans Paramètres Android › Confidentialité › Annonces (le chemin peut varier selon l’appareil). Le formulaire de consentement de Google (UMP) fonctionne comme décrit à la section 9.",
  "<strong>Sauvegarde :</strong> la sauvegarde automatique d’Android peut enregistrer les données du Jeu sur l’appareil (ton identifiant anonyme et ta connexion, la clé du chat, les réglages) dans ton compte Google, pour que tu retrouves le même foyer après une réinstallation. Tu peux désactiver la sauvegarde dans les paramètres Android.",
  "<strong>Notifications :</strong> sur Android 13 et versions ultérieures, le Jeu demande l’autorisation des notifications au moment opportun dans le jeu, pas au lancement. Les rappels sont programmés sur ton appareil et reprogrammés après un redémarrage.",
  "<strong>Photos :</strong> une photo enregistrée est écrite dans Images/Kittogether ; sur Android 9 et versions antérieures, cela demande l’autorisation de stockage."]),
 "it": ("19. Android", [
  "<strong>ID pubblicità:</strong> su Android gli SDK di pubblicità e analisi possono leggere l’ID pubblicità di Android (autorizzazione AD_ID). Su Android non c’è la richiesta di tracciamento; puoi reimpostare o eliminare l’ID in Impostazioni Android › Privacy › Annunci (il percorso può variare a seconda del dispositivo). Il modulo di consenso di Google (UMP) funziona come descritto al punto 9.",
  "<strong>Backup:</strong> il backup automatico di Android può salvare i dati del Gioco sul dispositivo (il tuo ID anonimo e l’accesso, la chiave della chat, le impostazioni) nel tuo account Google, così dopo una reinstallazione torni nella stessa casa. Puoi disattivare il backup nelle impostazioni di Android.",
  "<strong>Notifiche:</strong> da Android 13 in poi il Gioco chiede l’autorizzazione alle notifiche al momento opportuno nel gioco, non all’avvio. I promemoria sono programmati sul dispositivo e reimpostati dopo un riavvio.",
  "<strong>Foto:</strong> una foto salvata viene scritta in Immagini/Kittogether; su Android 9 e precedenti serve l’autorizzazione di archiviazione."]),
 "pt": ("19. Android", [
  "<strong>ID de publicidade:</strong> no Android, os SDKs de anúncios e de análise podem ler o ID de publicidade do Android (permissão AD_ID). No Android não há aviso de rastreamento; você pode redefinir ou excluir o ID em Configurações do Android › Privacidade › Anúncios (o caminho pode variar conforme o aparelho). O formulário de consentimento do Google (UMP) funciona como descrito na seção 9.",
  "<strong>Backup:</strong> o backup automático do Android pode salvar os dados do Jogo no aparelho (seu ID anônimo e login, a chave do chat, as configurações) na sua conta do Google, para você voltar à mesma casa depois de reinstalar. Você pode desativar o backup nas configurações do Android.",
  "<strong>Notificações:</strong> no Android 13 e posteriores, o Jogo pede a permissão de notificações no momento certo dentro do jogo, não ao abrir. Os lembretes são agendados no seu aparelho e reagendados depois de reiniciá-lo.",
  "<strong>Fotos:</strong> uma foto salva é gravada em Imagens/Kittogether; no Android 9 e anteriores isso exige a permissão de armazenamento."]),
 "nl": ("19. Android", [
  "<strong>Advertentie-ID:</strong> op Android kunnen de advertentie- en analyse-SDK’s de Android-advertentie-ID lezen (toestemming AD_ID). Op Android is er geen trackingvraag; je kunt de ID resetten of verwijderen via Android-instellingen › Privacy › Advertenties (het pad kan per apparaat verschillen). Het toestemmingsformulier van Google (UMP) werkt zoals beschreven in punt 9.",
  "<strong>Back-up:</strong> de automatische back-up van Android kan de gegevens van de Game op het apparaat (je anonieme ID en aanmelding, de chatsleutel, instellingen) in je Google-account opslaan, zodat je na opnieuw installeren in hetzelfde huis terugkomt. Je kunt de back-up uitzetten in de Android-instellingen.",
  "<strong>Meldingen:</strong> vanaf Android 13 vraagt de Game toestemming voor meldingen op het juiste moment in het spel, niet bij het opstarten. Herinneringen worden op je apparaat ingepland en na een herstart opnieuw ingesteld.",
  "<strong>Foto’s:</strong> een opgeslagen foto wordt in Afbeeldingen/Kittogether gezet; op Android 9 en eerder is daarvoor de opslagtoestemming nodig."]),
 "pl": ("19. Android", [
  "<strong>Identyfikator reklamowy:</strong> na Androidzie pakiety SDK reklam i analityki mogą odczytywać identyfikator reklamowy Androida (uprawnienie AD_ID). Na Androidzie nie ma okna zgody na śledzenie; identyfikator możesz zresetować lub usunąć w Ustawieniach Androida › Prywatność › Reklamy (ścieżka może zależeć od urządzenia). Formularz zgody Google (UMP) działa tak, jak opisano w punkcie 9.",
  "<strong>Kopia zapasowa:</strong> automatyczna kopia zapasowa Androida może zapisywać dane Gry z urządzenia (Twój anonimowy identyfikator i logowanie, klucz czatu, ustawienia) na Twoim koncie Google, dzięki czemu po ponownej instalacji wracasz do tego samego domu. Kopię możesz wyłączyć w ustawieniach Androida.",
  "<strong>Powiadomienia:</strong> od Androida 13 Gra prosi o zgodę na powiadomienia w odpowiednim momencie gry, a nie przy uruchomieniu. Przypomnienia są planowane na urządzeniu i ustawiane ponownie po restarcie.",
  "<strong>Zdjęcia:</strong> zapisane zdjęcie trafia do folderu Obrazy/Kittogether; na Androidzie 9 i starszym wymaga to uprawnienia do pamięci."]),
 "ru": ("19. Android", [
  "<strong>Рекламный идентификатор:</strong> на Android SDK рекламы и аналитики могут считывать рекламный идентификатор Android (разрешение AD_ID). Запроса на отслеживание на Android нет; идентификатор можно сбросить или удалить в Настройках Android › Конфиденциальность › Реклама (путь зависит от устройства). Форма согласия Google (UMP) работает так, как описано в разделе 9.",
  "<strong>Резервное копирование:</strong> автоматическое резервное копирование Android может сохранять данные Игры на устройстве (ваш анонимный идентификатор и вход, ключ чата, настройки) в вашем аккаунте Google, чтобы после переустановки вы вернулись в тот же дом. Его можно отключить в настройках Android.",
  "<strong>Уведомления:</strong> на Android 13 и новее Игра запрашивает разрешение на уведомления в подходящий момент игры, а не при запуске. Напоминания планируются на устройстве и восстанавливаются после перезагрузки.",
  "<strong>Фото:</strong> сохранённое фото записывается в папку Pictures/Kittogether; на Android 9 и старше для этого нужно разрешение на доступ к хранилищу."]),
 "id": ("19. Android", [
  "<strong>ID iklan:</strong> di Android, SDK iklan dan analitik dapat membaca ID iklan Android (izin AD_ID). Di Android tidak ada permintaan izin pelacakan; kamu bisa mereset atau menghapus ID ini di Setelan Android › Privasi › Iklan (jalurnya bisa berbeda per perangkat). Formulir persetujuan Google (UMP) bekerja seperti dijelaskan di bagian 9.",
  "<strong>Cadangan:</strong> pencadangan otomatis Android dapat menyimpan data Game di perangkat (ID anonim dan login-mu, kunci chat, setelan) ke akun Google-mu, sehingga setelah memasang ulang kamu kembali ke rumah yang sama. Kamu bisa mematikan pencadangan di setelan Android.",
  "<strong>Notifikasi:</strong> di Android 13 dan yang lebih baru, Game meminta izin notifikasi pada saat yang sesuai di dalam game, bukan saat dibuka. Pengingat dijadwalkan di perangkatmu dan dijadwalkan ulang setelah perangkat dimulai ulang.",
  "<strong>Foto:</strong> foto yang kamu simpan ditulis ke Pictures/Kittogether; di Android 9 dan sebelumnya ini memerlukan izin penyimpanan."]),
 "vi": ("19. Android", [
  "<strong>ID quảng cáo:</strong> trên Android, SDK quảng cáo và phân tích có thể đọc ID quảng cáo của Android (quyền AD_ID). Android không có hộp thoại xin phép theo dõi; bạn có thể đặt lại hoặc xóa ID này trong Cài đặt Android › Quyền riêng tư › Quảng cáo (đường dẫn có thể khác tùy thiết bị). Biểu mẫu đồng ý của Google (UMP) hoạt động như ở mục 9.",
  "<strong>Sao lưu:</strong> tính năng sao lưu tự động của Android có thể lưu dữ liệu của Game trên thiết bị (ID ẩn danh và phiên đăng nhập, khóa trò chuyện, cài đặt) vào tài khoản Google của bạn, để khi cài lại bạn quay về đúng ngôi nhà cũ. Bạn có thể tắt sao lưu trong cài đặt Android.",
  "<strong>Thông báo:</strong> trên Android 13 trở lên, Game xin quyền thông báo vào lúc phù hợp trong game, không phải khi mở ứng dụng. Lời nhắc được đặt trên thiết bị và được đặt lại sau khi khởi động lại.",
  "<strong>Ảnh:</strong> ảnh bạn lưu được ghi vào Pictures/Kittogether; trên Android 9 trở về trước, việc này cần quyền bộ nhớ."]),
 "ja": ("19. Android", [
  "<strong>広告ID：</strong>Androidでは、広告と分析のSDKがAndroidの広告ID（AD_ID権限）を読み取ることがあります。Androidにはトラッキングの確認画面はありません。広告IDはAndroidの設定 › プライバシー › 広告でリセットまたは削除できます（経路は端末によって異なります）。Googleの同意フォーム（UMP）は第9項のとおりです。",
  "<strong>バックアップ：</strong>Androidの自動バックアップにより、本ゲームの端末内データ（匿名IDとログイン状態、チャットの鍵、設定）がGoogleアカウントにバックアップされることがあります。再インストール後も同じ家に戻れます。バックアップはAndroidの設定でオフにできます。",
  "<strong>通知：</strong>Android 13以降では、本ゲームは起動時ではなくゲーム内の適切な場面で通知の許可を求めます。リマインダーは端末内で設定され、再起動後も設定し直されます。",
  "<strong>写真：</strong>保存した写真は「Pictures/Kittogether」に書き込まれます。Android 9以前ではストレージの権限が必要です。"]),
 "ko": ("19. Android", [
  "<strong>광고 ID:</strong> Android에서는 광고 및 분석 SDK가 Android 광고 ID(AD_ID 권한)를 읽을 수 있습니다. Android에는 추적 허용 창이 없으며, Android 설정 › 개인정보 보호 › 광고에서 광고 ID를 재설정하거나 삭제할 수 있습니다(경로는 기기마다 다를 수 있음). Google 동의 양식(UMP)은 9항과 같이 작동합니다.",
  "<strong>백업:</strong> Android 자동 백업이 게임의 기기 내 데이터(익명 ID와 로그인, 채팅 키, 설정)를 Google 계정에 백업할 수 있어, 다시 설치해도 같은 집으로 돌아옵니다. 백업은 Android 설정에서 끌 수 있습니다.",
  "<strong>알림:</strong> Android 13 이상에서는 게임을 시작할 때가 아니라 게임 안의 알맞은 때에 알림 권한을 요청합니다. 리마인더는 기기에서 예약되며 기기를 다시 시작하면 다시 설정됩니다.",
  "<strong>사진:</strong> 저장한 사진은 Pictures/Kittogether에 기록되며, Android 9 이하에서는 저장소 권한이 필요합니다."]),
 "zh": ("19. Android", [
  "<strong>广告 ID：</strong>在 Android 上，广告和分析 SDK 可能读取 Android 广告 ID（AD_ID 权限）。Android 上没有跟踪授权弹窗；你可以在 Android 设置 › 隐私 › 广告中重置或删除该 ID（路径因设备而异）。Google 的同意表单（UMP）按第 9 条所述运作。",
  "<strong>备份：</strong>Android 自动备份可能会把游戏在设备上的数据（你的匿名 ID 和登录状态、聊天密钥、设置）备份到你的 Google 账号，重新安装后你会回到同一个家。你可以在 Android 设置中关闭备份。",
  "<strong>通知：</strong>在 Android 13 及更高版本上，游戏会在游戏中的合适时机请求通知权限，而不是在启动时。提醒在你的设备上设置，设备重启后会重新设置。",
  "<strong>照片：</strong>你保存的照片会写入 Pictures/Kittogether；在 Android 9 及更早版本上，这需要存储权限。"]),
}

# şartlar 7. madde gövdesi
SART = {
 "tr": "iOS’ta uygulama içi satın alımlar ve abonelikler Apple’ın standart lisans sözleşmesine (EULA) tabidir: <a href=\"{e}\">Apple Standart EULA</a>. Android’de <a href=\"{g}\">Google Play Hizmet Şartları</a> geçerlidir.",
 "en": "On iOS, in-app purchases and subscriptions are governed by Apple’s standard license agreement (EULA): <a href=\"{e}\">Apple Standard EULA</a>. On Android, the <a href=\"{g}\">Google Play Terms of Service</a> apply.",
 "de": "Unter iOS gilt für In-App-Käufe und Abonnements Apples Standard-Lizenzvertrag (EULA): <a href=\"{e}\">Apple Standard-EULA</a>. Unter Android gelten die <a href=\"{g}\">Google Play-Nutzungsbedingungen</a>.",
 "es": "En iOS, las compras dentro de la app y las suscripciones se rigen por el contrato de licencia estándar de Apple (EULA): <a href=\"{e}\">EULA estándar de Apple</a>. En Android se aplican las <a href=\"{g}\">Condiciones de Servicio de Google Play</a>.",
 "fr": "Sur iOS, les achats intégrés et les abonnements sont régis par le contrat de licence standard d’Apple (EULA) : <a href=\"{e}\">EULA standard d’Apple</a>. Sur Android, les <a href=\"{g}\">Conditions d’utilisation de Google Play</a> s’appliquent.",
 "it": "Su iOS gli acquisti in-app e gli abbonamenti sono regolati dal contratto di licenza standard di Apple (EULA): <a href=\"{e}\">EULA standard di Apple</a>. Su Android si applicano i <a href=\"{g}\">Termini di servizio di Google Play</a>.",
 "pt": "No iOS, compras no app e assinaturas são regidas pelo contrato de licença padrão da Apple (EULA): <a href=\"{e}\">EULA padrão da Apple</a>. No Android, valem os <a href=\"{g}\">Termos de Serviço do Google Play</a>.",
 "nl": "Op iOS geldt voor aankopen in de app en abonnementen de standaardlicentieovereenkomst van Apple (EULA): <a href=\"{e}\">Standaard-EULA van Apple</a>. Op Android gelden de <a href=\"{g}\">Servicevoorwaarden van Google Play</a>.",
 "pl": "Na iOS zakupy w aplikacji i subskrypcje podlegają standardowej umowie licencyjnej Apple (EULA): <a href=\"{e}\">standardowa umowa EULA Apple</a>. Na Androidzie obowiązują <a href=\"{g}\">Warunki korzystania z Google Play</a>.",
 "ru": "В iOS покупки в приложении и подписки регулируются стандартным лицензионным соглашением Apple (EULA): <a href=\"{e}\">стандартное EULA Apple</a>. На Android действуют <a href=\"{g}\">Условия использования Google Play</a>.",
 "id": "Di iOS, pembelian dalam aplikasi dan langganan diatur oleh perjanjian lisensi standar Apple (EULA): <a href=\"{e}\">EULA Standar Apple</a>. Di Android berlaku <a href=\"{g}\">Persyaratan Layanan Google Play</a>.",
 "vi": "Trên iOS, giao dịch mua trong ứng dụng và gói đăng ký tuân theo thỏa thuận cấp phép tiêu chuẩn của Apple (EULA): <a href=\"{e}\">EULA tiêu chuẩn của Apple</a>. Trên Android, áp dụng <a href=\"{g}\">Điều khoản dịch vụ của Google Play</a>.",
 "ja": "iOSでは、アプリ内課金とサブスクリプションにAppleの標準使用許諾契約（EULA）が適用されます：<a href=\"{e}\">Apple標準EULA</a>。Androidでは<a href=\"{g}\">Google Play 利用規約</a>が適用されます。",
 "ko": "iOS에서 인앱 구매와 구독에는 Apple의 표준 라이선스 계약(EULA)이 적용됩니다: <a href=\"{e}\">Apple 표준 EULA</a>. Android에서는 <a href=\"{g}\">Google Play 서비스 약관</a>이 적용됩니다.",
 "zh": "在 iOS 上，应用内购买和订阅适用 Apple 的标准许可协议（EULA）：<a href=\"{e}\">Apple 标准 EULA</a>。在 Android 上，适用<a href=\"{g}\">Google Play 服务条款</a>。",
}

# destek: partner paragrafındaki mağaza ifadesi, geri yükleme ifadesi, reklam tercihlerine eklenen cümle
KUR = {
 "tr": ("App Store’dan", "App Store’dan ya da Google Play’den"), "en": ("from the App Store", "from the App Store or Google Play"),
 "de": ("aus dem App Store", "aus dem App Store oder von Google Play"), "es": ("desde la App Store", "desde la App Store o Google Play"),
 "fr": ("depuis l’App Store", "depuis l’App Store ou Google Play"), "it": ("dall’App Store", "dall’App Store o da Google Play"),
 "pt": ("pela App Store", "pela App Store ou pelo Google Play"), "nl": ("uit de App Store", "uit de App Store of Google Play"),
 "pl": ("z App Store", "z App Store lub Google Play"), "ru": ("из App Store", "из App Store или Google Play"),
 "id": ("dari App Store", "dari App Store atau Google Play"), "vi": ("từ App Store", "từ App Store hoặc Google Play"),
 "ja": ("App Storeから", "App StoreまたはGoogle Playから"), "ko": ("App Store에서", "App Store 또는 Google Play에서"),
 "zh": ("从 App Store 安装", "从 App Store 或 Google Play 安装"),
}
GERI = {
 "tr": ("aynı Apple hesabıyla", "aynı Apple hesabıyla (iPhone, iPad) ya da aynı Google hesabıyla (Android)"),
 "en": ("the same Apple Account", "the same Apple Account (iPhone, iPad) or the same Google account (Android)"),
 "de": ("demselben Apple-Account", "demselben Apple-Account (iPhone, iPad) oder demselben Google-Konto (Android)"),
 "es": ("la misma cuenta de Apple", "la misma cuenta de Apple (iPhone, iPad) o la misma cuenta de Google (Android)"),
 "fr": ("le même compte Apple", "le même compte Apple (iPhone, iPad) ou le même compte Google (Android)"),
 "it": ("lo stesso account Apple", "lo stesso account Apple (iPhone, iPad) o lo stesso account Google (Android)"),
 "pt": ("o mesmo ID Apple", "o mesmo ID Apple (iPhone, iPad) ou a mesma conta do Google (Android)"),
 "nl": ("hetzelfde Apple-account", "hetzelfde Apple-account (iPhone, iPad) of hetzelfde Google-account (Android)"),
 "pl": ("tym samym kontem Apple", "tym samym kontem Apple (iPhone, iPad) lub tym samym kontem Google (Android)"),
 "ru": ("тем же Apple ID", "тем же Apple ID (iPhone, iPad) или тем же аккаунтом Google (Android)"),
 "id": ("Akun Apple yang sama", "Akun Apple yang sama (iPhone, iPad) atau akun Google yang sama (Android)"),
 "vi": ("cùng tài khoản Apple", "cùng tài khoản Apple (iPhone, iPad) hoặc cùng tài khoản Google (Android)"),
 "ja": ("同じApple Accountなら", "同じApple Account（iPhone、iPad）または同じGoogleアカウント（Android）なら"),
 "ko": ("같은 Apple 계정이면", "같은 Apple 계정(iPhone, iPad) 또는 같은 Google 계정(Android)이면"),
 "zh": ("使用同一个 Apple 账户", "使用同一个 Apple 账户（iPhone、iPad）或同一个 Google 账号（Android）"),
}
REKLAM = {
 "tr": " Android’de: Android Ayarlar › Gizlilik › Reklamlar.", "en": " On Android: Android Settings › Privacy › Ads.",
 "de": " Unter Android: Android-Einstellungen › Datenschutz › Werbung.", "es": " En Android: Ajustes de Android › Privacidad › Anuncios.",
 "fr": " Sur Android : Paramètres Android › Confidentialité › Annonces.", "it": " Su Android: Impostazioni Android › Privacy › Annunci.",
 "pt": " No Android: Configurações do Android › Privacidade › Anúncios.", "nl": " Op Android: Android-instellingen › Privacy › Advertenties.",
 "pl": " Na Androidzie: Ustawienia Androida › Prywatność › Reklamy.", "ru": " На Android: Настройки Android › Конфиденциальность › Реклама.",
 "id": " Di Android: Setelan Android › Privasi › Iklan.", "vi": " Trên Android: Cài đặt Android › Quyền riêng tư › Quảng cáo.",
 "ja": "Androidでは、Androidの設定 › プライバシー › 広告。", "ko": " Android에서는 Android 설정 › 개인정보 보호 › 광고.",
 "zh": "Android 上：Android 设置 › 隐私 › 广告。",
}

hata = []


def bolum(html, lang, fn):
    m = re.search(r'(<section id="%s"[^>]*>)(.*?)(</section>)' % lang, html, re.S)
    if not m: hata.append(lang + ": bölüm yok"); return html
    yeni = fn(m.group(2))
    return html[:m.start(2)] + yeni + html[m.end(2):]


def p_sonra(body, h2_rx, fn, lang, ad):
    """h2_rx başlığından sonraki ilk <p>…</p> gövdesine fn uygular."""
    m = re.search(r'(<h2>(?:%s)</h2>\s*<p>)(.*?)(</p>)' % h2_rx, body, re.S)
    if not m: hata.append(f"{lang}: {ad} bulunamadı"); return body
    yeni = fn(m.group(2))
    if yeni is None: hata.append(f"{lang}: {ad} eşleşmedi"); return body
    return body[:m.start(2)] + yeni + body[m.end(2):]


def degistir(metin, secenekler, hedef_var):
    for eski, yeni in secenekler:
        if hedef_var(yeni) or yeni in metin: return metin
    for eski, yeni in secenekler:
        if eski in metin: return metin.replace(eski, yeni, 1)
    return None


def gizlilik(html):
    for lang in BIR:
        def f(body, lang=lang):
            body = p_sonra(body, r"1\.[^<]*", lambda t: degistir(t, BIR[lang], lambda y: False), lang, "1. madde")
            # 8. madde: başlık ve gövde
            m = re.search(r'<h2>8\.[^<]*</h2>\s*<p>.*?</p>', body, re.S)
            h, g = GC[lang]
            if m: body = body[:m.start()] + f"<h2>{h}</h2>\n<p>{g}</p>" + body[m.end():]
            else: hata.append(lang + ": 8. madde yok")
            body = p_sonra(body, r"10\.[^<]*", lambda t: SATIN[lang], lang, "10. madde")
            if ISARET not in body:
                h, maddeler = ANDROID[lang]
                ek = f"{ISARET}\n<h2>{h}</h2>\n<ul>\n" + "".join(f"<li>{x}</li>\n" for x in maddeler) + "</ul>\n"
                body = body.rstrip("\n") + "\n" + ek
            return body
        html = bolum(html, lang, f)
    return html


def sartlar(html):
    for lang in BIR:
        def f(body, lang=lang):
            body = p_sonra(body, r"1\.[^<]*", lambda t: degistir(t, BIR[lang], lambda y: False), lang, "şartlar 1. madde")
            body = p_sonra(body, r"7\.[^<]*", lambda t: SART[lang].format(e=EULA, g=PLAY_TOS), lang, "şartlar 7. madde")
            return body
        html = bolum(html, lang, f)
    return html


def destek(html):
    for lang in BIR:
        def f(body, lang=lang):
            ciftler = list(re.finditer(r'<h2>(.*?)</h2>\s*<p>(.*?)</p>', body, re.S))
            if len(ciftler) != 12: hata.append(f"{lang}: destekte {len(ciftler)} madde (12 bekleniyordu)"); return body
            yeniler = {}
            for i, sec, ad in ((1, [KUR[lang]], "partner"), (9, [GERI[lang]], "geri yükleme")):
                t = ciftler[i].group(2); y = degistir(t, sec, lambda y: False)
                if y is None: hata.append(f"{lang}: destek {ad} eşleşmedi")
                else: yeniler[i] = y
            t = ciftler[10].group(2)
            yeniler[10] = t if REKLAM[lang].strip() in t else t + REKLAM[lang]
            for i in sorted(yeniler, reverse=True):
                m = ciftler[i]; body = body[:m.start(2)] + yeniler[i] + body[m.end(2):]
            return body
        html = bolum(html, lang, f)
    return html


def main():
    for ad, fn in (("privacy", gizlilik), ("terms", sartlar), ("support", destek)):
        p = KOK / ad / "index.html"
        eski = p.read_text(encoding="utf-8")
        yeni = fn(eski)
        if yeni != eski: p.write_text(yeni, encoding="utf-8")
        print(ad, "değişti" if yeni != eski else "aynı")
    for h in hata: print("HATA", h)
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
