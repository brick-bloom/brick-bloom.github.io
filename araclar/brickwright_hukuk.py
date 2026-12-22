#!/usr/bin/env python3
"""Brickwright (USTA: Şehir Kur) gizlilik politikasını 15 dilde üretir (brickwright/privacy/index.html).

Kittogether'daki gibi tek sayfa, her dil bir <section id="<dil>"> (üstte dil bağlantıları, #tr, #en, #ja ...).
Adres değişmez: App Store ve Google Play bu adrese bağlı. Stil ortak style.css (eski sayfa da onu kullanıyordu).
Metin oyunun gerçek davranışından yazıldı (~/Projeler/usta, 2026-12-16): iOS ve Android ayrı ayrı anlatılır;
Android'de kimliği henüz girilmemiş özellikler (Google Play satın alma, Play Games) "Android'de açıldığında" diye geçer.
Oyun içi menü adları oyunun Loc tablosundan (Ayarlar / Gizlilik / Reklam tercihleri / Destek ve reklam bildir /
Uygunsuz reklamı bildir / Market / Satın alımları geri yükle / Usta Kulübü). Oyunda pl, nl, id, vi yok: o dillerde oyun
İngilizce açıldığı için menü adları İngilizce yazılır.
Çalıştır: python3 araclar/brickwright_hukuk.py
"""
import html, os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = "sekoylmz14@gmail.com"  # oyundaki BuildInfo.SupportEmail ve Play beyanlarındaki adres
TARIH = "16-12-2026"

EN_MENU = ("Settings", "Privacy", "Ad preferences", "Support & report an ad", "Report an inappropriate ad", "Shop", "Restore purchases", "Master Club")
# dil: (ayarlar, gizlilik, reklam tercihleri, destek ve reklam bildir, uygunsuz reklamı bildir, market, geri yükle, kulüp), yerel dil adı
G = {
 "tr": (("Ayarlar", "Gizlilik", "Reklam tercihleri", "Destek ve reklam bildir", "Uygunsuz reklamı bildir", "Market", "Satın alımları geri yükle", "Usta Kulübü"), "Türkçe"),
 "en": (EN_MENU, "English"),
 "de": (("Einstellungen", "Datenschutz", "Werbeeinstellungen", "Support & Werbung melden", "Unpassende Werbung melden", "Shop", "Käufe wiederherstellen", "Meisterclub"), "Deutsch"),
 "es": (("Ajustes", "Privacidad", "Preferencias de anuncios", "Soporte y denunciar anuncio", "Denunciar anuncio inapropiado", "Tienda", "Restaurar compras", "Club Maestro"), "Español"),
 "fr": (("Réglages", "Confidentialité", "Préférences pub", "Assistance et signaler une pub", "Signaler une pub inappropriée", "Boutique", "Restaurer les achats", "Club du Maître"), "Français"),
 "it": (("Impostazioni", "Privacy", "Preferenze pubblicità", "Assistenza e segnala pubblicità", "Segnala pubblicità inappropriata", "Negozio", "Ripristina acquisti", "Club del Maestro"), "Italiano"),
 "pt": (("Configurações", "Privacidade", "Preferências de anúncios", "Suporte e denunciar anúncio", "Denunciar anúncio impróprio", "Loja", "Restaurar compras", "Clube do Mestre"), "Português"),
 "nl": (EN_MENU, "Nederlands"),
 "pl": (EN_MENU, "Polski"),
 "ru": (("Настройки", "Конфиденциальность", "Настройки рекламы", "Поддержка и жалоба на рекламу", "Пожаловаться на рекламу", "Магазин", "Восстановить покупки", "Клуб Мастера"), "Русский"),
 "id": (EN_MENU, "Bahasa Indonesia"),
 "vi": (EN_MENU, "Tiếng Việt"),
 "ja": (("設定", "プライバシー", "広告設定", "サポートと広告の報告", "不適切な広告を報告", "ショップ", "購入を復元", "親方クラブ"), "日本語"),
 "ko": (("설정", "개인정보", "광고 설정", "지원 및 광고 신고", "부적절한 광고 신고", "상점", "구매 복원", "마스터 클럽"), "한국어"),
 "zh": (("设置", "隐私", "广告偏好", "客服与广告举报", "举报不当广告", "商店", "恢复购买", "师傅俱乐部"), "简体中文"),
}

# Her dil: (başlık, tarih satırı, [(bölüm başlığı, [paragraf | [madde, madde ...]]) x 19])
# Yer tutucular: {m} e-posta bağlantısı; oyun içi menü: {S} Ayarlar, {P} Gizlilik, {A} Reklam tercihleri,
# {D} Destek ve reklam bildir, {R} Uygunsuz reklamı bildir, {K} Market, {G} Satın alımları geri yükle, {C} Usta Kulübü.
LINKS = ('<a href="https://policies.google.com/privacy">Google</a> · '
         '<a href="https://policies.google.com/technologies/partner-sites">Google (apps)</a> · '
         '<a href="https://firebase.google.com/support/privacy">Firebase</a> · '
         '<a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Ads</a> · '
         '<a href="https://www.revenuecat.com/privacy">RevenueCat</a> · '
         '<a href="https://www.apple.com/legal/privacy/">Apple</a>')
T = {}

T["tr"] = ("Gizlilik Politikası", "Son güncelleme: 16 Aralık 2026", [
 ("Biz kimiz ve neyi kapsar", [
  "Bu politika, iPhone ve iPad'de (App Store) ve Android'de (Google Play) yayımlanan <strong>USTA: Şehir Kur</strong> (diğer dillerde Brickwright) mobil oyununu kapsar. Oyun, Brick Bloom adıyla bireysel bir geliştirici tarafından yayımlanır; veri sorumlusu bu geliştiricidir. İletişim: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "İki platformun farklı çalıştığı yerlerde bunu <strong>iOS</strong> ve <strong>Android</strong> diye ayrı yazıyoruz. Bazı Android özellikleri, Android sürümünde ayarları yapıldıktan sonra açılır; onlar için “Android'de bu özellik açıldığında” diyoruz.",
 ]),
 ("Kısaca", [
  "Hesap ve kayıt yoktur. Adınızı, e-posta adresinizi veya telefon numaranızı hiç istemeyiz; kendi sunucumuz yoktur, kayıt dosyanızı göremeyiz. Oyun şu hizmetleri kullanır (her biri aşağıda anlatılıyor): Google Firebase Analytics (kullanım istatistikleri), Google AdMob ve uyumlulaştırma ile Unity Ads (isteğe bağlı ödüllü reklamlar), RevenueCat ile App Store veya Google Play (satın almalar), Apple Game Center veya Google Play Games (sıralama ve başarımlar), iCloud veya Android yedeklemesi (kaydınızın kopyası). Verileri satmayız ve sizi tanımak için kullanmayız.",
 ]),
 ("Cihazınızdaki veriler ve yedekler", [
  "İlerlemeniz, coin ve elmaslarınız, ayarlarınız ve yazdığınız şirket adı cihazınızdaki bir kayıt dosyasında tutulur.",
  ["<strong>iOS:</strong> iCloud açıksa kaydın bir kopyası kendi iCloud hesabınızda (iCloud anahtar-değer deposu) tutulur; böylece yeni cihazda ya da oyunu silip yeniden kurunca devam edebilirsiniz. Bu kopyayı Apple saklar; biz göremeyiz.",
   "<strong>Android:</strong> oyun Android'in otomatik yedeklemesine izin verir. Cihazınızda yedekleme açıksa Android, kayıt dahil oyunun dosyalarını Google hesabınıza yedekleyebilir ve oyunu yeniden kurduğunuzda geri yükler. Yedeği Google saklar; biz göremeyiz."],
  "Oyunu silmek kaydı cihazdan siler. iCloud'daki ya da Google yedeğindeki kopya, siz oradan silene kadar kalır (bkz. “Seçenekleriniz”).",
 ]),
 ("Reklamlar (Google AdMob ve Unity Ads)", [
  "Oyunda yalnız ödüllü reklam vardır: reklam yalnızca siz bir ödül için reklam izleme düğmesine dokunduğunuzda gösterilir. Gösterilecek reklam yoksa reklam düğmeleri hiç görünmez. Reklamları Google AdMob yönetir; bazı reklamlar AdMob'un uyumlulaştırma (mediation) özelliğiyle Unity Ads tarafından sunulabilir.",
  "Reklam göstermek, ölçmek ve sahtekârlığı önlemek için Google (ve reklamı sunduğunda Unity) şu verileri işleyebilir: cihazın reklam kimliği (aşağıya bakın), IP adresi ve ondan çıkarılan yaklaşık konum, cihaz ve işletim sistemi bilgisi, reklamla etkileşim bilgisi ve reklam kütüphanesinin teknik tanılama bilgileri. Her şirket bunları kendi politikasına göre işler.",
  ["<strong>Onay formu:</strong> onay gereken bölgelerde (ör. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre) reklamlardan önce Google'ın onay formu gösterilir. Seçiminiz reklamların kişiselleştirilip kişiselleştirilemeyeceğini belirler ve Unity Ads ile Firebase'e de uygulanır. Seçiminizi istediğiniz zaman oyunda {S} › {P} › {A} bölümünden değiştirebilirsiniz.",
   "<strong>iOS:</strong> oyun, Apple'ın Uygulama Takip Şeffaflığı (ATT) penceresiyle izin ister. Hayır derseniz reklamlar yine gösterilir, reklam kimliğiniz (IDFA) paylaşılmaz ve uygulamalar arasında takip edilmezsiniz.",
   "<strong>Android:</strong> Android'de takip izni penceresi yoktur. Oyun Android reklam kimliğini kullanır (AD_ID izni). Bu kimliği Android ayarlarından sıfırlayabilir veya silebilirsiniz (bkz. “Seçenekleriniz”); silindiğinde uygulamalar reklam kimliği alamaz."],
  "Uygunsuz bir reklam görürseniz oyunda {S} › {D} › {R} yolunu izleyin. Açılan e-postaya uygulama sürümü, işletim sistemi, cihaz modeli, reklam birimi ve son reklamın yanıt kimliği ile zamanı eklenir; bunları yalnızca reklamı Google'a bildirmek ve engellemek için kullanırız.",
 ]),
 ("Satın almalar", [
  "Oyunda isteğe bağlı elmas paketleri, tek seferlik paketler ve {C} aboneliği satılır. Ödemeyi mağaza işler; kart bilgileriniz bize veya RevenueCat'e ulaşmaz.",
  ["<strong>iOS:</strong> satın almalar Apple'ın App Store'u üzerinden yapılır.",
   "<strong>Android:</strong> Android'de satın almalar açıldığında Google Play Faturalandırma üzerinden yapılır."],
  "Satın almayı doğrulamak ve aldığınızı teslim etmek için RevenueCat şu verileri işler: rastgele üretilmiş anonim bir kullanıcı kimliği, satın alma ve işlem kayıtları (ürün, fiyat, para birimi, tarih, mağaza işlem kimliği), cihaz ve uygulama bilgisi, IP adresi. Bunlar adınızla eşleştirilmez. Satın almalarınızı yeni cihazda geri almak için aynı Apple Kimliği veya Google hesabıyla {K} › {G} düğmesine dokunun.",
 ]),
 ("Kullanım istatistikleri (Google Firebase Analytics)", [
  "Oyunu geliştirmek için nasıl oynandığını ölçeriz. Firebase Analytics'e şunlar gider: oyun içi olaylar (eğitim, sipariş başlangıcı ve bitişi, yıldız, şirket seviyesi, tamamlanan bölge ve ara işler, elmas harcaması, kasa ve market açılışı, başlayan, tamamlanan ya da başarısız satın alma ile ürün ve fiyatı, ödüllü reklam ve reklam geliri, reklam sorunlarını bulmak için reklam yükleme adımları, bildirim izni cevabı ve bildirimle açılış, paylaşım ve düello, albüm, istatistik ve yıl özeti gibi ekranların açılması), basit özellikler (ilerleme dilimi, şirket seviyesi, satın alma yapıp yapmadığınız, oyun dili) ve Firebase'in kendiliğinden topladıkları: rastgele bir uygulama örneği kimliği, cihaz modeli, işletim sistemi, dil, IP'den çıkarılan ülke, uygulama sürümü ve oturum bilgisi.",
  "Firebase reklam kimliğini de okuyabilir: <strong>iOS</strong>'ta yalnızca takibe izin verdiyseniz; <strong>Android</strong>'de reklam kimliğinizi silmediyseniz. <strong>Android</strong>'de Firebase oyunun hangi kaynaktan yüklendiğini de (Google Play yükleme yönlendiricisi) okuyabilir.",
  "Şirket adınız ve yazdığınız hiçbir şey gönderilmez. Bu verileri yalnızca toplu olarak kullanırız, sizi tanımak için kullanmayız. Onay formundaki seçiminiz Firebase'e de uygulanır.",
 ]),
 ("Sıralama ve başarımlar", [
  ["<strong>iOS – Game Center:</strong> Game Center'a giriş yaptıysanız puanlarınız (şirket puanı, toplam yıldız, haftalık etkinlik) ve başarımlarınız Apple'a gönderilir; Game Center adınız ve puanlarınız diğer oyunculara görünür. Apple'ın gizlilik politikası geçerlidir. Giriş yapmazsanız oyun sıralamasız aynen çalışır.",
   "<strong>Android – Google Play Games:</strong> Android'de Google Play Games açıldığında aynı puanlar ve başarımlar Google Play Games hizmetlerine gönderilir; Play Games profil adınız ve puanlarınız diğer oyunculara görünür. Google'ın gizlilik politikası geçerlidir."],
 ]),
 ("Bildirimler", [
  "İzin verirseniz oyun cihazınızda yerel hatırlatmalar planlar (kasa açıldı, özel gün başladı, günlük ödül, enerji doldu ve 3 gün gelmezseniz bir hatırlatma). İzin, ilk teslimden sonra bir kez sorulur. Hatırlatmalar cihazda oluşturulur; sunucu kullanılmaz ve hiçbir şey gönderilmez.",
 ]),
 ("Widget ve diğer cihaz özellikleri", [
  "Ana ekran widget'ı şirket adınızı, serinizi, günlük ödül durumunu, haftanın siparişini ve görevleri gösterir. Bu veriler yalnızca cihazınıza yazılır.",
  ["<strong>iOS:</strong> ayrıca ana ekran ve kilit ekranı widget'ları, Canlı Etkinlik / Dinamik Ada, Siri ve Kestirmeler, Denetim Merkezi ve bir Apple Watch uygulaması vardır. Saat aynı özeti doğrudan iPhone'unuzdan alır. Apple Intelligence olan iOS 26 cihazlarda müşterinin mektubu cihazdaki modelle yazılır; hiçbir şey gönderilmez.",
   "<strong>Android:</strong> ana ekran widget'ı ve uygulama kısayolları (simgeye uzun basın)."],
  "Bunların hiçbiri bize veri göndermez.",
 ]),
 ("Paylaşım, düello ve SharePlay", [
  "Bir şehir fotoğrafını ya da yıl özetinizi paylaştığınızda oyun görüntüyü ve metni cihazınızın paylaşma menüsüne verir; nereye gideceğini siz seçersiniz.",
  "Düello bağlantısı siparişi, uyum puanınızı, yıldızlarınızı ve şirket adınızı içerir; bağlantıyı gönderdiğiniz herkes bunları görebilir. Bağlantı brick-bloom.github.io (GitHub Pages) üzerinde bir sayfa açar; bu sayfa bağlantıyı yalnızca oyuna iletir ve hiçbir şey saklamaz. GitHub, IP adresi gibi teknik erişim bilgilerini kendi politikasına göre kaydedebilir.",
  "<strong>Yalnız iOS – SharePlay:</strong> FaceTime görüşmesinde “Birlikte inşa” sırasında şirket adınız ve inşaat ilerlemeniz Apple'ın SharePlay'i ile görüşmedeki kişilerle paylaşılır.",
 ]),
 ("Çocuklar", [
  "Oyun çocuklara yönelik değildir ve bilerek çocuklardan kişisel veri toplamaz. İçeriği herkese uygundur (App Store 4+). Bir çocuğun bize kişisel veri verdiğini düşünüyorsanız {m} adresine yazın.",
 ]),
 ("Saklama süreleri", [
  ["<strong>Cihazdaki kayıt:</strong> oyunu silene kadar.",
   "<strong>iCloud kopyası / Google yedeği:</strong> siz silene kadar, Apple'ın ya da Google'ın kurallarına göre.",
   "<strong>Firebase Analytics:</strong> olay düzeyindeki veriler Google Analytics saklama süresi kadar (varsayılan 2 ay) tutulur, sonra silinir; toplu raporlar kimlik içermez.",
   "<strong>AdMob ve Unity Ads:</strong> her şirketin kendi saklama kurallarına göre (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> anonim kullanıcı kimliği ve satın alma kayıtları, satın almaları doğrulamak, eksik teslimatı tamamlamak ve iadeleri işlemek için oyun yayında kaldıkça ya da siz silinmesini isteyene kadar tutulur; muhasebe ve vergi kuralları bazı işlem kayıtlarının daha uzun saklanmasını gerektirebilir.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> ödeme kayıtları ve puanlar Apple'ın ve Google'ın politikalarına göre tutulur; bunları biz silemeyiz."],
 ]),
 ("Silme talebi", [
  "Hesap olmadığı için adınızla bir kayıt tutmayız. RevenueCat'teki satın alma kayıtlarınızın silinmesi için {m} adresine sipariş numaranızla yazın: <strong>iOS</strong>'ta Apple'ın satın alma e-postasındaki sipariş kimliği (Order ID); <strong>Android</strong>'de Google Play'in satın alma e-postasındaki GPA. ile başlayan sipariş numarası. 30 gün içinde RevenueCat'teki müşteri kaydını siler ve size e-postayla bildiririz. Silinen kayıtla eski satın almalar yeniden doğrulanamaz; daha önce teslim edilenler etkilenmez.",
  "Firebase ve reklam verileri adınızla eşleşmediği için onları adınızla bulamayız. Reklam kimliğinizi sıfırlamak ya da silmek eski reklam verileriyle bağı koparır; Google'ın araçlarını da kullanabilir ya da bize yazabilirsiniz.",
 ]),
 ("Seçenekleriniz", [
  "Oyunda: reklam onayı {S} › {P} › {A} (onay gereken bölgelerde görünür); reklam bildirme {S} › {D} › {R}; satın almaları geri yükleme {K} › {G}.",
  ["<strong>iOS:</strong> takip: iPhone Ayarlar › Gizlilik ve Güvenlik › Takip; bildirimler: Ayarlar › Bildirimler › Brickwright; iCloud kopyası: Ayarlar › [adınız] › iCloud; Game Center: Ayarlar › Game Center; abonelikler: Ayarlar › [adınız] › Abonelikler.",
   "<strong>Android:</strong> reklam kimliği: Ayarlar › Google › Reklamlar (bazı cihazlarda Ayarlar › Gizlilik › Reklamlar), buradan sıfırlayabilir veya silebilirsiniz; bildirimler: Ayarlar › Uygulamalar › USTA › Bildirimler; yedekleme: Ayarlar › Google › Yedekleme (bazı cihazlarda Ayarlar › Sistem › Yedekleme); abonelikler: Google Play › profil › Ödemeler ve abonelikler › Abonelikler; Play Games: Google Play Games ayarları."],
  "Menü adları cihaza ve sistem sürümüne göre biraz farklı olabilir.",
 ]),
 ("Uluslararası aktarım", [
  "Sağlayıcılar (Google, Unity, RevenueCat, Apple) verileri bizim adımıza hizmet sağlayıcı olarak, kendi sözleşmeleri ve veri işleme şartlarıyla, ülkeniz dışında (ABD dahil) standart sözleşme maddeleri (GDPR) ve KVKK madde 9 gibi güvencelerle işleyebilir. Bu hizmetlere oyunun ihtiyacından fazla veri göndermeyiz.",
 ]),
 ("Haklarınız", [
  "GDPR kapsamında (AB/AEA, Birleşik Krallık) erişim, düzeltme, silme, kısıtlama, taşınabilirlik, itiraz ve onayı geri çekme haklarına sahipsiniz; veri koruma otoritenize şikâyet edebilirsiniz. Türkiye'deki kullanıcılar KVKK madde 11'deki haklara sahiptir. {m} adresine yazın; sağlayıcılardaki veriler için talebinizi iletir ya da onlara nasıl ulaşacağınızı söyleriz.",
 ]),
 ("Mağazalar ve oyun motoru", [
  "Oyunu indirirken Apple ve Google kendi politikalarına göre veri işleyebilir. Oyun Unity motoruyla yapılmıştır; Unity'nin kendi analitik hizmetleri kapalıdır.",
 ]),
 ("Değişiklikler", [
  "Topladığımız veriler veya kullandığımız hizmetler değişirse bu sayfayı güncelleriz ve gereken izinleri önceden isteriz.",
 ]),
 ("Üçüncü taraf gizlilik politikaları", [LINKS]),
])

T["en"] = ("Privacy Policy", "Last updated: 16 December 2026", [
 ("Who we are and what this covers", [
  "This policy covers the mobile game <strong>Brickwright</strong> (USTA: Şehir Kur in Turkish) on iPhone and iPad (App Store) and on Android (Google Play). The game is published as Brick Bloom by an individual developer, who is the data controller. Contact: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Where the two platforms work differently, we say so with <strong>iOS</strong> and <strong>Android</strong>. Some Android features are switched on only after the Android version is set up for them; for those we write “when this feature is enabled on Android”.",
 ]),
 ("In short", [
  "There is no account and no sign-up. We never ask for your name, e-mail address or phone number, and we run no servers of our own, so we cannot see your save. The game uses these services, each described below: Google Firebase Analytics (usage statistics), Google AdMob with Unity Ads through mediation (optional rewarded ads), RevenueCat with the App Store or Google Play (purchases), Apple Game Center or Google Play Games (leaderboards and achievements) and iCloud or Android backup (a copy of your save). We do not sell data and we do not use it to identify you.",
 ]),
 ("Data on your device and backups", [
  "Your progress, coins, gems, settings and the company name you type are kept in a save file on your device.",
  ["<strong>iOS:</strong> if iCloud is on, a copy of the save is kept in your own iCloud account (iCloud key-value storage), so you can continue on a new device or after reinstalling. Apple stores this copy; we cannot see it.",
   "<strong>Android:</strong> the game allows Android’s automatic backup. If backup is on, Android may back up the game’s files, including the save, to your Google account and restore them when you reinstall. Google stores the backup; we cannot see it."],
  "Deleting the game removes the save from the device. A copy in iCloud or in your Google backup stays until you delete it there (see “Your choices”).",
 ]),
 ("Ads (Google AdMob and Unity Ads)", [
  "The game has rewarded ads only: an ad is shown only when you tap a button to watch one for a reward. If no ad is available, ad buttons are not shown at all. Ads are managed by Google AdMob; some ads may be served by Unity Ads through AdMob mediation.",
  "To show and measure ads and prevent fraud, Google (and Unity when it serves the ad) may process: your device’s advertising identifier (see below), IP address and the approximate location derived from it, device and operating-system information, ad interactions, and technical diagnostics from the ad SDK. Each company processes this under its own policy.",
  ["<strong>Consent form:</strong> where consent is required (for example in the European Economic Area, the UK and Switzerland), Google’s consent form is shown before ads. Your choice decides whether ads may be personalised, and it also applies to Unity Ads and Firebase. You can change it at any time in the game under {S} › {P} › {A}.",
   "<strong>iOS:</strong> the game asks for permission through Apple’s App Tracking Transparency prompt. If you decline, ads still appear, your advertising identifier (IDFA) is not shared and you are not tracked across apps.",
   "<strong>Android:</strong> Android has no tracking prompt. The game uses the Android advertising ID (AD_ID permission). You can reset or delete it in Android settings (see “Your choices”); once it is deleted, apps receive no advertising ID."],
  "If you see an inappropriate ad, tap {S} › {D} › {R} in the game. The e-mail that opens includes the app version, operating system, device model, the ad unit and the last ad’s response ID and time; we use these only to report and block the ad with Google.",
 ]),
 ("Purchases", [
  "The game sells optional gem packs, one-time packs and the {C} subscription. Payments are handled by the store; your card details never reach us or RevenueCat.",
  ["<strong>iOS:</strong> purchases go through Apple’s App Store.",
   "<strong>Android:</strong> when purchases are enabled on Android, they go through Google Play Billing."],
  "To verify purchases and deliver what you bought, RevenueCat processes: a randomly generated anonymous user ID, purchase and transaction records (product, price, currency, date, store transaction ID), device and app information, and IP address. This is not linked to your name. To get purchases back on a new device, tap {K} › {G} with the same Apple ID or Google account.",
 ]),
 ("Usage statistics (Google Firebase Analytics)", [
  "To improve the game we measure how it is played. Firebase Analytics receives: in-game events (tutorial, order start and finish, stars, company level, completed regions and side jobs, gem spending, chest and shop opens, purchases started, completed or failed with product and price, rewarded ads and ad revenue, ad-loading steps used to find ad problems, the notification permission answer and opens from notifications, shares and duels, opening screens such as the album, statistics and year recap), simple properties (progress band, company level, whether you have made a purchase, game language) and what Firebase collects automatically: a random app instance ID, device model, operating system, language, country derived from IP address, app version and session information.",
  "Firebase may also read the advertising identifier: on <strong>iOS</strong> only if you allowed tracking; on <strong>Android</strong> unless you deleted your advertising ID. On <strong>Android</strong> Firebase may also read where the game was installed from (Google Play install referrer).",
  "Your company name and anything you type are never sent. We use this data only in aggregate and not to identify you. Your choice in the consent form also applies to Firebase.",
 ]),
 ("Leaderboards and achievements", [
  ["<strong>iOS – Game Center:</strong> if you are signed in to Game Center, your scores (company XP, total stars, weekly event) and achievements are sent to Apple, and your Game Center name and scores are visible to other players. Apple’s privacy policy applies. If you are not signed in, the game works the same without leaderboards.",
   "<strong>Android – Google Play Games:</strong> when Google Play Games is enabled on Android, the same scores and achievements are sent to Google Play Games Services, and your Play Games profile name and scores are visible to other players. Google’s privacy policy applies."],
 ]),
 ("Notifications", [
  "If you allow it, the game schedules local reminders on your device (chest ready, special day started, daily reward, energy full, and one reminder after 3 days away). Permission is asked once, after your first delivery. Reminders are created on the device; no server is used and nothing is sent.",
 ]),
 ("Widgets and other device features", [
  "The home-screen widget shows your company name, streak, daily-reward status, the weekly order and tasks. Its data is written to your device only.",
  ["<strong>iOS:</strong> there are also home- and lock-screen widgets, a Live Activity / Dynamic Island, Siri and Shortcuts, Control Center and an Apple Watch app. The Watch receives the same summary directly from your iPhone. On iOS 26 devices with Apple Intelligence, the customer’s letter is written by the on-device model; nothing is sent.",
   "<strong>Android:</strong> a home-screen widget and app shortcuts (long-press the icon)."],
  "None of these sends data to us.",
 ]),
 ("Sharing, duels and SharePlay", [
  "When you share a city photo or your year recap, the game hands the image and text to your device’s share sheet; you choose where it goes.",
  "A duel link contains the order, your match score, your stars and your company name; anyone you send it to can see these. The link opens a page on brick-bloom.github.io (GitHub Pages) that only passes it to the game and stores nothing. GitHub may log technical access data such as IP address under its own policy.",
  "<strong>iOS only – SharePlay:</strong> during “Build together” in a FaceTime call, your company name and building progress are shared with the people in the call through Apple’s SharePlay.",
 ]),
 ("Children", [
  "The game is not directed at children and does not knowingly collect personal data from children. Its content is suitable for everyone (App Store 4+). If you believe a child has given us personal data, write to {m}.",
 ]),
 ("Retention", [
  ["<strong>Save on your device:</strong> until you delete the game.",
   "<strong>iCloud copy / Google backup:</strong> until you delete it, under Apple’s or Google’s rules.",
   "<strong>Firebase Analytics:</strong> event-level data is kept for the Google Analytics retention period (2 months by default) and then deleted; aggregated reports contain no identifiers.",
   "<strong>AdMob and Unity Ads:</strong> under each company’s own retention rules (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> the anonymous user ID and purchase records are kept to verify purchases, complete missed deliveries and handle refunds, for as long as the game is available or until you ask us to delete them; accounting and tax law may require some transaction records to be kept longer.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> payment records and scores are kept under Apple’s and Google’s policies; we cannot delete them."],
 ]),
 ("Deletion requests", [
  "Because there is no account, we hold no record under your name. To delete your purchase records at RevenueCat, e-mail {m} with your order number: on <strong>iOS</strong> the Order ID in Apple’s receipt e-mail; on <strong>Android</strong> the order number starting with GPA. in Google Play’s receipt e-mail. Within 30 days we delete the RevenueCat customer record and confirm by e-mail. Once deleted, past purchases can no longer be re-verified; items already delivered are not affected.",
  "Firebase and ad data are not linked to your name, so we cannot find them by name. Resetting or deleting your advertising identifier breaks the link to past ad data; you can also use Google’s tools or write to us.",
 ]),
 ("Your choices", [
  "In the game: ad consent {S} › {P} › {A} (shown where consent is required); report an ad {S} › {D} › {R}; restore purchases {K} › {G}.",
  ["<strong>iOS:</strong> tracking: iPhone Settings › Privacy & Security › Tracking; notifications: Settings › Notifications › Brickwright; iCloud copy: Settings › [your name] › iCloud; Game Center: Settings › Game Center; subscriptions: Settings › [your name] › Subscriptions.",
   "<strong>Android:</strong> advertising ID: Settings › Google › Ads (on some devices Settings › Privacy › Ads), where you can reset or delete it; notifications: Settings › Apps › Brickwright › Notifications; backup: Settings › Google › Backup (on some devices Settings › System › Backup); subscriptions: Google Play › profile › Payments & subscriptions › Subscriptions; Play Games: Google Play Games settings."],
  "Menu names may differ slightly by device and system version.",
 ]),
 ("International transfers", [
  "Providers (Google, Unity, RevenueCat, Apple) may process data on our behalf as service providers, under their own contracts and data processing terms, outside your country (including in the United States), with safeguards such as standard contractual clauses (GDPR) and Article 9 of Turkey’s KVKK. We send these services no more data than the game needs.",
 ]),
 ("Your rights", [
  "Under the GDPR (EU/EEA, UK) you have the rights of access, rectification, erasure, restriction, portability, objection and withdrawal of consent, and you may complain to your data protection authority. Users in Turkey have the rights in Article 11 of the KVKK. Write to {m}; for data held by providers we will forward your request or tell you how to reach them.",
 ]),
 ("App stores and game engine", [
  "Apple and Google may process data under their own policies when you download the game. The game is made with the Unity engine; Unity’s own analytics services are turned off.",
 ]),
 ("Changes", [
  "If the data we collect or the services we use change, we will update this page and ask for any required permission first.",
 ]),
 ("Third-party privacy policies", [LINKS]),
])

# ---- diğer diller ----
T["de"] = ("Datenschutzerklärung", "Zuletzt aktualisiert: 16. Dezember 2026", [
 ("Wer wir sind und was diese Erklärung abdeckt", [
  "Diese Erklärung gilt für das Handyspiel <strong>Brickwright</strong> (auf Türkisch: USTA: Şehir Kur) auf iPhone und iPad (App Store) sowie auf Android (Google Play). Das Spiel wird unter dem Namen Brick Bloom von einem Einzelentwickler veröffentlicht; dieser ist der Verantwortliche. Kontakt: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Wo die beiden Plattformen unterschiedlich funktionieren, weisen wir mit <strong>iOS</strong> und <strong>Android</strong> darauf hin. Einige Android-Funktionen werden erst eingeschaltet, nachdem die Android-Version dafür eingerichtet wurde; dafür schreiben wir „sobald diese Funktion auf Android aktiviert ist“.",
 ]),
 ("Kurz gesagt", [
  "Es gibt kein Konto und keine Registrierung. Wir fragen nie nach deinem Namen, deiner E-Mail-Adresse oder deiner Telefonnummer, und wir betreiben keine eigenen Server, daher können wir deinen Spielstand nicht sehen. Das Spiel nutzt diese Dienste, die unten jeweils beschrieben werden: Google Firebase Analytics (Nutzungsstatistik), Google AdMob mit Unity Ads über Vermittlung (optionale Prämienvideos), RevenueCat mit dem App Store oder Google Play (Käufe), Apple Game Center oder Google Play Games (Bestenlisten und Erfolge) sowie iCloud oder die Android-Sicherung (eine Kopie deines Spielstands). Wir verkaufen keine Daten und nutzen sie nicht, um dich zu identifizieren.",
 ]),
 ("Daten auf deinem Gerät und Sicherungen", [
  "Dein Fortschritt, deine Münzen, Edelsteine, Einstellungen und der von dir eingegebene Firmenname werden in einer Spielstanddatei auf deinem Gerät gespeichert.",
  ["<strong>iOS:</strong> Ist iCloud aktiviert, wird eine Kopie des Spielstands in deinem eigenen iCloud-Account gespeichert (iCloud-Key-Value-Speicher), sodass du auf einem neuen Gerät oder nach einer Neuinstallation weiterspielen kannst. Apple speichert diese Kopie; wir können sie nicht sehen.",
   "<strong>Android:</strong> Das Spiel erlaubt die automatische Sicherung von Android. Ist die Sicherung aktiviert, kann Android die Dateien des Spiels, einschließlich des Spielstands, in deinem Google-Konto sichern und bei einer Neuinstallation wiederherstellen. Google speichert die Sicherung; wir können sie nicht sehen."],
  "Wenn du das Spiel löschst, wird der Spielstand vom Gerät entfernt. Eine Kopie in iCloud oder in deiner Google-Sicherung bleibt bestehen, bis du sie dort löschst (siehe „Deine Optionen“).",
 ]),
 ("Werbung (Google AdMob und Unity Ads)", [
  "Das Spiel zeigt ausschließlich Prämienvideos: Eine Anzeige erscheint nur, wenn du auf eine Schaltfläche tippst, um dir für eine Belohnung eine anzusehen. Ist keine Anzeige verfügbar, werden die Werbe-Schaltflächen gar nicht angezeigt. Die Werbung wird über Google AdMob verwaltet; manche Anzeigen werden über die AdMob-Vermittlung von Unity Ads ausgeliefert.",
  "Um Anzeigen darzustellen, zu messen und Betrug zu verhindern, können Google (und Unity, wenn es die Anzeige ausliefert) Folgendes verarbeiten: die Werbe-ID deines Geräts (siehe unten), die IP-Adresse und den daraus abgeleiteten ungefähren Standort, Geräte- und Betriebssysteminformationen, Interaktionen mit Anzeigen und technische Diagnosedaten des Werbe-SDK. Jedes Unternehmen verarbeitet diese Daten nach seiner eigenen Richtlinie.",
  ["<strong>Einwilligungsformular:</strong> Wo eine Einwilligung erforderlich ist (zum Beispiel im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz), wird vor der Werbung das Einwilligungsformular von Google angezeigt. Deine Wahl entscheidet, ob Anzeigen personalisiert werden dürfen, und gilt auch für Unity Ads und Firebase. Du kannst sie jederzeit im Spiel unter {S} › {P} › {A} ändern.",
   "<strong>iOS:</strong> Das Spiel fragt die Erlaubnis über Apples Abfrage „App-Tracking-Transparenz“ ab. Wenn du ablehnst, erscheinen trotzdem Anzeigen, deine Werbe-ID (IDFA) wird nicht weitergegeben und du wirst nicht app-übergreifend getrackt.",
   "<strong>Android:</strong> Android hat keine Tracking-Abfrage. Das Spiel verwendet die Android-Werbe-ID (Berechtigung AD_ID). Du kannst sie in den Android-Einstellungen zurücksetzen oder löschen (siehe „Deine Optionen“); sobald sie gelöscht ist, erhalten Apps keine Werbe-ID."],
  "Wenn du eine unangemessene Anzeige siehst, tippe im Spiel auf {S} › {D} › {R}. Die E-Mail, die sich dann öffnet, enthält die App-Version, das Betriebssystem, das Gerätemodell, die Anzeigenblock-ID sowie die Antwort-ID und den Zeitpunkt der letzten Anzeige; wir verwenden diese Angaben nur, um die Anzeige bei Google zu melden und sperren zu lassen.",
 ]),
 ("Käufe", [
  "Das Spiel verkauft optionale Edelsteinpakete, einmalige Pakete und das Abo {C}. Die Zahlungen werden vom Store abgewickelt; deine Kartendaten erreichen weder uns noch RevenueCat.",
  ["<strong>iOS:</strong> Käufe laufen über den App Store von Apple.",
   "<strong>Android:</strong> Sobald Käufe auf Android aktiviert sind, laufen sie über Google Play Billing."],
  "Um Käufe zu prüfen und das Gekaufte bereitzustellen, verarbeitet RevenueCat: eine zufällig erzeugte anonyme Nutzer-ID, Kauf- und Transaktionsdaten (Produkt, Preis, Währung, Datum, Transaktions-ID des Stores), Geräte- und App-Informationen sowie die IP-Adresse. Diese Daten sind nicht mit deinem Namen verknüpft. Um Käufe auf einem neuen Gerät zurückzuholen, tippe auf {K} › {G} – mit derselben Apple-ID bzw. demselben Google-Konto.",
 ]),
 ("Nutzungsstatistik (Google Firebase Analytics)", [
  "Um das Spiel zu verbessern, messen wir, wie es gespielt wird. Firebase Analytics erhält: Ereignisse im Spiel (Tutorial, Start und Abschluss von Aufträgen, Sterne, Firmenstufe, abgeschlossene Regionen und Nebenjobs, Ausgaben von Edelsteinen, Öffnen von Truhen und Shop, begonnene, abgeschlossene oder fehlgeschlagene Käufe mit Produkt und Preis, Prämienvideos und Werbeeinnahmen, Schritte beim Laden von Anzeigen, mit denen wir Werbeprobleme finden, die Antwort auf die Benachrichtigungsabfrage und Öffnungen über Benachrichtigungen, Teilen und Duelle, das Öffnen von Bildschirmen wie Album, Statistik und Jahresrückblick), einfache Eigenschaften (Fortschrittsstufe, Firmenstufe, ob du schon einen Kauf getätigt hast, Spielsprache) und das, was Firebase automatisch erfasst: eine zufällige App-Instanz-ID, Gerätemodell, Betriebssystem, Sprache, das aus der IP-Adresse abgeleitete Land, App-Version und Sitzungsinformationen.",
  "Firebase kann außerdem die Werbe-ID lesen: auf <strong>iOS</strong> nur, wenn du Tracking erlaubt hast; auf <strong>Android</strong>, sofern du deine Werbe-ID nicht gelöscht hast. Auf <strong>Android</strong> kann Firebase zudem auslesen, woher das Spiel installiert wurde (Google-Play-Install-Referrer).",
  "Dein Firmenname und alles, was du eingibst, werden nie gesendet. Wir verwenden diese Daten nur in aggregierter Form und nicht, um dich zu identifizieren. Deine Wahl im Einwilligungsformular gilt auch für Firebase.",
 ]),
 ("Bestenlisten und Erfolge", [
  ["<strong>iOS – Game Center:</strong> Wenn du bei Game Center angemeldet bist, werden deine Punktestände (Firmen-XP, Sterne insgesamt, Wochenevent) und Erfolge an Apple gesendet, und dein Game-Center-Name und deine Punktestände sind für andere Spieler sichtbar. Es gilt die Datenschutzerklärung von Apple. Bist du nicht angemeldet, funktioniert das Spiel genauso, nur ohne Bestenlisten.",
   "<strong>Android – Google Play Games:</strong> Sobald Google Play Games auf Android aktiviert ist, werden dieselben Punktestände und Erfolge an die Google Play Games Services gesendet, und dein Profilname bei Play Games und deine Punktestände sind für andere Spieler sichtbar. Es gilt die Datenschutzerklärung von Google."],
 ]),
 ("Benachrichtigungen", [
  "Wenn du es erlaubst, plant das Spiel lokale Erinnerungen auf deinem Gerät (Truhe bereit, Sondertag gestartet, tägliche Belohnung, Energie voll und eine Erinnerung nach 3 Tagen Abwesenheit). Die Erlaubnis wird einmal abgefragt, nach deiner ersten Lieferung. Die Erinnerungen werden auf dem Gerät erstellt; es wird kein Server verwendet und nichts gesendet.",
 ]),
 ("Widgets und weitere Gerätefunktionen", [
  "Das Widget auf dem Home-Bildschirm zeigt deinen Firmennamen, deine Serie, den Status der täglichen Belohnung, den Wochenauftrag und die Aufgaben. Die Daten dafür werden nur auf deinem Gerät geschrieben.",
  ["<strong>iOS:</strong> Außerdem gibt es Widgets für Home- und Sperrbildschirm, eine Live Activity / Dynamic Island, Siri und Kurzbefehle, das Kontrollzentrum und eine Apple-Watch-App. Die Watch erhält dieselbe Zusammenfassung direkt von deinem iPhone. Auf Geräten mit iOS 26 und Apple Intelligence wird der Brief des Kunden vom Modell auf dem Gerät geschrieben; es wird nichts gesendet.",
   "<strong>Android:</strong> ein Widget für den Home-Bildschirm und App-Verknüpfungen (Symbol lange drücken)."],
  "Keine dieser Funktionen sendet Daten an uns.",
 ]),
 ("Teilen, Duelle und SharePlay", [
  "Wenn du ein Foto deiner Stadt oder deinen Jahresrückblick teilst, übergibt das Spiel Bild und Text an das Teilen-Menü deines Geräts; du entscheidest, wohin sie gehen.",
  "Ein Duell-Link enthält den Auftrag, deinen Punktestand im Duell, deine Sterne und deinen Firmennamen; jeder, dem du ihn schickst, kann diese Angaben sehen. Der Link öffnet eine Seite auf brick-bloom.github.io (GitHub Pages), die ihn nur an das Spiel weiterreicht und nichts speichert. GitHub kann technische Zugriffsdaten wie die IP-Adresse nach der eigenen Richtlinie protokollieren.",
  "<strong>Nur iOS – SharePlay:</strong> Bei „Gemeinsam bauen“ in einem FaceTime-Anruf werden dein Firmenname und dein Baufortschritt über Apples SharePlay mit den Personen im Anruf geteilt.",
 ]),
 ("Kinder", [
  "Das Spiel richtet sich nicht an Kinder und erfasst nicht wissentlich personenbezogene Daten von Kindern. Sein Inhalt ist für alle geeignet (App Store 4+). Wenn du glaubst, dass ein Kind uns personenbezogene Daten gegeben hat, schreib an {m}.",
 ]),
 ("Speicherdauer", [
  ["<strong>Spielstand auf deinem Gerät:</strong> bis du das Spiel löschst.",
   "<strong>iCloud-Kopie / Google-Sicherung:</strong> bis du sie löschst, nach den Regeln von Apple bzw. Google.",
   "<strong>Firebase Analytics:</strong> Daten auf Ereignisebene werden für den Aufbewahrungszeitraum von Google Analytics (standardmäßig 2 Monate) gespeichert und dann gelöscht; aggregierte Berichte enthalten keine Kennungen.",
   "<strong>AdMob und Unity Ads:</strong> nach den eigenen Aufbewahrungsregeln des jeweiligen Unternehmens (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> Die anonyme Nutzer-ID und die Kaufdaten werden gespeichert, um Käufe zu prüfen, verpasste Lieferungen nachzuholen und Erstattungen zu bearbeiten – so lange das Spiel verfügbar ist oder bis du uns bittest, sie zu löschen; Buchhaltungs- und Steuerrecht können verlangen, dass manche Transaktionsdaten länger aufbewahrt werden.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> Zahlungsdaten und Punktestände werden nach den Richtlinien von Apple und Google gespeichert; wir können sie nicht löschen."],
 ]),
 ("Löschanfragen", [
  "Da es kein Konto gibt, haben wir keinen Datensatz unter deinem Namen. Um deine Kaufdaten bei RevenueCat löschen zu lassen, schick eine E-Mail an {m} mit deiner Bestellnummer: auf <strong>iOS</strong> die Bestell-ID aus Apples Beleg-E-Mail; auf <strong>Android</strong> die mit GPA. beginnende Bestellnummer aus der Beleg-E-Mail von Google Play. Innerhalb von 30 Tagen löschen wir den Kundendatensatz bei RevenueCat und bestätigen das per E-Mail. Nach der Löschung können frühere Käufe nicht mehr erneut geprüft werden; bereits gelieferte Inhalte bleiben unberührt.",
  "Firebase- und Werbedaten sind nicht mit deinem Namen verknüpft, daher können wir sie nicht über deinen Namen finden. Wenn du deine Werbe-ID zurücksetzt oder löschst, wird die Verbindung zu früheren Werbedaten getrennt; du kannst auch die Tools von Google nutzen oder uns schreiben.",
 ]),
 ("Deine Optionen", [
  "Im Spiel: Werbeeinwilligung {S} › {P} › {A} (wird angezeigt, wo eine Einwilligung erforderlich ist); Anzeige melden {S} › {D} › {R}; Käufe wiederherstellen {K} › {G}.",
  ["<strong>iOS:</strong> Tracking: iPhone-Einstellungen › Datenschutz & Sicherheit › Tracking; Mitteilungen: Einstellungen › Mitteilungen › Brickwright; iCloud-Kopie: Einstellungen › [dein Name] › iCloud; Game Center: Einstellungen › Game Center; Abonnements: Einstellungen › [dein Name] › Abonnements.",
   "<strong>Android:</strong> Werbe-ID: Einstellungen › Google › Werbung (auf manchen Geräten Einstellungen › Datenschutz › Werbung); dort kannst du sie zurücksetzen oder löschen; Benachrichtigungen: Einstellungen › Apps › Brickwright › Benachrichtigungen; Sicherung: Einstellungen › Google › Sicherung (auf manchen Geräten Einstellungen › System › Sicherung); Abos: Google Play › Profil › Zahlungen und Abos › Abos; Play Games: Einstellungen von Google Play Games."],
  "Die Menünamen können je nach Gerät und Systemversion leicht abweichen.",
 ]),
 ("Internationale Übermittlung", [
  "Anbieter (Google, Unity, RevenueCat, Apple) können Daten in unserem Auftrag als Dienstleister verarbeiten, nach ihren eigenen Verträgen und Auftragsverarbeitungsbedingungen, außerhalb deines Landes (auch in den USA), mit Garantien wie Standardvertragsklauseln (DSGVO) und Art. 9 des türkischen KVKK. Wir senden diesen Diensten nicht mehr Daten, als das Spiel braucht.",
 ]),
 ("Deine Rechte", [
  "Nach der DSGVO (EU/EWR, UK) hast du Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung, Übertragbarkeit, Widerspruch und Widerruf der Einwilligung und kannst dich bei deiner Datenschutzbehörde beschweren. Nutzer in der Türkei haben die Rechte nach Art. 11 KVKK. Schreib an {m}; bei Daten, die Anbieter halten, leiten wir deine Anfrage weiter oder sagen dir, wie du sie erreichst.",
 ]),
 ("App-Stores und Spiel-Engine", [
  "Apple und Google können beim Herunterladen des Spiels Daten nach ihren eigenen Richtlinien verarbeiten. Das Spiel wurde mit der Unity-Engine entwickelt; die eigenen Analysedienste von Unity sind abgeschaltet.",
 ]),
 ("Änderungen", [
  "Wenn sich die Daten, die wir erfassen, oder die Dienste, die wir nutzen, ändern, aktualisieren wir diese Seite und holen vorher jede erforderliche Erlaubnis ein.",
 ]),
 ("Datenschutzerklärungen Dritter", [LINKS]),
])

T["es"] = ("Política de privacidad", "Última actualización: 16 de diciembre de 2026", [
 ("Quiénes somos y qué cubre esta política", [
  "Esta política cubre el juego para móviles <strong>Brickwright</strong> (USTA: Şehir Kur en turco) en iPhone y iPad (App Store) y en Android (Google Play). El juego se publica como Brick Bloom por un desarrollador individual, que es el responsable del tratamiento. Contacto: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Cuando las dos plataformas funcionan de forma distinta, lo indicamos con <strong>iOS</strong> y <strong>Android</strong>. Algunas funciones de Android solo se activan cuando la versión de Android se ha preparado para ellas; en esos casos escribimos «cuando esta función está activada en Android».",
 ]),
 ("En resumen", [
  "No hay cuenta ni registro. Nunca te pedimos tu nombre, correo electrónico ni número de teléfono, y no tenemos servidores propios, así que no podemos ver tu partida guardada. El juego usa estos servicios, descritos cada uno más abajo: Google Firebase Analytics (estadísticas de uso), Google AdMob con Unity Ads mediante mediación (anuncios recompensados opcionales), RevenueCat con la App Store o Google Play (compras), Apple Game Center o Google Play Games (clasificaciones y logros) e iCloud o la copia de seguridad de Android (una copia de tu partida). No vendemos datos ni los usamos para identificarte.",
 ]),
 ("Datos en tu dispositivo y copias de seguridad", [
  "Tu progreso, tus monedas, tus gemas, tus ajustes y el nombre de empresa que escribes se guardan en un archivo de partida en tu dispositivo.",
  ["<strong>iOS:</strong> si iCloud está activado, se guarda una copia de la partida en tu propia cuenta de iCloud (almacenamiento clave-valor de iCloud), para que puedas continuar en un dispositivo nuevo o tras reinstalar. Apple almacena esta copia; nosotros no podemos verla.",
   "<strong>Android:</strong> el juego permite la copia de seguridad automática de Android. Si la copia de seguridad está activada, Android puede copiar los archivos del juego, incluida la partida, en tu cuenta de Google y restaurarlos cuando reinstales. Google almacena la copia; nosotros no podemos verla."],
  "Al borrar el juego se elimina la partida del dispositivo. Una copia en iCloud o en tu copia de seguridad de Google permanece hasta que la borres allí (consulta «Tus opciones»).",
 ]),
 ("Anuncios (Google AdMob y Unity Ads)", [
  "El juego solo tiene anuncios recompensados: un anuncio solo se muestra cuando tocas un botón para ver uno a cambio de una recompensa. Si no hay ningún anuncio disponible, los botones de anuncios no se muestran en absoluto. Los anuncios los gestiona Google AdMob; algunos pueden ser servidos por Unity Ads mediante la mediación de AdMob.",
  "Para mostrar y medir los anuncios y prevenir el fraude, Google (y Unity cuando sirve el anuncio) puede tratar: el identificador de publicidad de tu dispositivo (véase más abajo), la dirección IP y la ubicación aproximada que se deduce de ella, información del dispositivo y del sistema operativo, las interacciones con los anuncios y diagnósticos técnicos del SDK de anuncios. Cada empresa trata estos datos según su propia política.",
  ["<strong>Formulario de consentimiento:</strong> donde se requiere consentimiento (por ejemplo, en el Espacio Económico Europeo, el Reino Unido y Suiza), el formulario de consentimiento de Google se muestra antes de los anuncios. Tu elección decide si los anuncios pueden personalizarse y también se aplica a Unity Ads y a Firebase. Puedes cambiarla en cualquier momento en el juego, en {S} › {P} › {A}.",
   "<strong>iOS:</strong> el juego pide permiso mediante el aviso «Transparencia del rastreo de apps» de Apple. Si lo rechazas, los anuncios siguen apareciendo, tu identificador de publicidad (IDFA) no se comparte y no se te rastrea entre apps.",
   "<strong>Android:</strong> Android no tiene un aviso de rastreo. El juego usa el ID de publicidad de Android (permiso AD_ID). Puedes restablecerlo o borrarlo en los ajustes de Android (consulta «Tus opciones»); una vez borrado, las apps no reciben ningún ID de publicidad."],
  "Si ves un anuncio inapropiado, toca {S} › {D} › {R} en el juego. El correo que se abre incluye la versión de la app, el sistema operativo, el modelo del dispositivo, el bloque de anuncios y el ID de respuesta y la hora del último anuncio; solo lo usamos para denunciar y bloquear el anuncio ante Google.",
 ]),
 ("Compras", [
  "El juego vende paquetes de gemas opcionales, paquetes de un solo uso y la suscripción {C}. Los pagos los gestiona la tienda; los datos de tu tarjeta nunca nos llegan a nosotros ni a RevenueCat.",
  ["<strong>iOS:</strong> las compras se hacen a través de la App Store de Apple.",
   "<strong>Android:</strong> cuando las compras están activadas en Android, se hacen a través de Google Play Billing."],
  "Para verificar las compras y entregar lo que compraste, RevenueCat trata: un ID de usuario anónimo generado al azar, registros de compra y de transacción (producto, precio, moneda, fecha, ID de transacción de la tienda), información del dispositivo y de la app, y la dirección IP. Esto no está vinculado a tu nombre. Para recuperar tus compras en un dispositivo nuevo, toca {K} › {G} con el mismo ID de Apple o la misma cuenta de Google.",
 ]),
 ("Estadísticas de uso (Google Firebase Analytics)", [
  "Para mejorar el juego, medimos cómo se juega. Firebase Analytics recibe: eventos del juego (tutorial, inicio y fin de pedidos, estrellas, nivel de la empresa, regiones y trabajos secundarios completados, gasto de gemas, aperturas de cofres y de la tienda, compras iniciadas, completadas o fallidas con producto y precio, anuncios recompensados e ingresos publicitarios, pasos de carga de anuncios que usamos para encontrar problemas con los anuncios, la respuesta al permiso de notificaciones y las aperturas desde notificaciones, compartidos y duelos, apertura de pantallas como el álbum, las estadísticas y el resumen del año), propiedades sencillas (tramo de progreso, nivel de la empresa, si has hecho alguna compra, idioma del juego) y lo que Firebase recoge automáticamente: un ID de instancia de la app aleatorio, modelo del dispositivo, sistema operativo, idioma, país deducido de la dirección IP, versión de la app e información de sesión.",
  "Firebase también puede leer el identificador de publicidad: en <strong>iOS</strong> solo si permitiste el rastreo; en <strong>Android</strong> a menos que hayas borrado tu ID de publicidad. En <strong>Android</strong>, Firebase también puede leer desde dónde se instaló el juego (referente de instalación de Google Play).",
  "El nombre de tu empresa y todo lo que escribes nunca se envían. Usamos estos datos solo de forma agregada y no para identificarte. Tu elección en el formulario de consentimiento también se aplica a Firebase.",
 ]),
 ("Clasificaciones y logros", [
  ["<strong>iOS – Game Center:</strong> si has iniciado sesión en Game Center, tus puntuaciones (XP de la empresa, estrellas totales, evento semanal) y tus logros se envían a Apple, y tu nombre de Game Center y tus puntuaciones son visibles para otros jugadores. Se aplica la política de privacidad de Apple. Si no has iniciado sesión, el juego funciona igual, sin clasificaciones.",
   "<strong>Android – Google Play Games:</strong> cuando Google Play Games está activado en Android, las mismas puntuaciones y logros se envían a Google Play Games Services, y el nombre de tu perfil de Play Games y tus puntuaciones son visibles para otros jugadores. Se aplica la política de privacidad de Google."],
 ]),
 ("Notificaciones", [
  "Si lo permites, el juego programa recordatorios locales en tu dispositivo (cofre listo, día especial iniciado, recompensa diaria, energía llena y un recordatorio tras 3 días de ausencia). El permiso se pide una sola vez, después de tu primera entrega. Los recordatorios se crean en el dispositivo; no se usa ningún servidor y no se envía nada.",
 ]),
 ("Widgets y otras funciones del dispositivo", [
  "El widget de la pantalla de inicio muestra el nombre de tu empresa, tu racha, el estado de la recompensa diaria, el pedido semanal y las tareas. Sus datos se escriben solo en tu dispositivo.",
  ["<strong>iOS:</strong> también hay widgets para la pantalla de inicio y la de bloqueo, una Live Activity / Dynamic Island, Siri y Atajos, el Centro de control y una app para Apple Watch. El Watch recibe el mismo resumen directamente desde tu iPhone. En dispositivos con iOS 26 y Apple Intelligence, la carta del cliente la escribe el modelo del propio dispositivo; no se envía nada.",
   "<strong>Android:</strong> un widget para la pantalla de inicio y accesos directos de la app (mantén pulsado el icono)."],
  "Ninguna de estas funciones nos envía datos.",
 ]),
 ("Compartir, duelos y SharePlay", [
  "Cuando compartes una foto de tu ciudad o el resumen de tu año, el juego entrega la imagen y el texto a la hoja para compartir de tu dispositivo; tú eliges adónde van.",
  "Un enlace de duelo contiene el pedido, tu puntuación en el duelo, tus estrellas y el nombre de tu empresa; cualquiera a quien se lo envíes puede verlos. El enlace abre una página en brick-bloom.github.io (GitHub Pages) que solo se lo pasa al juego y no almacena nada. GitHub puede registrar datos técnicos de acceso, como la dirección IP, según su propia política.",
  "<strong>Solo iOS – SharePlay:</strong> durante «Construir juntos» en una llamada de FaceTime, el nombre de tu empresa y el progreso de tus construcciones se comparten con las personas de la llamada mediante SharePlay de Apple.",
 ]),
 ("Menores", [
  "El juego no está dirigido a menores y no recoge a sabiendas datos personales de menores. Su contenido es apto para todos (App Store 4+). Si crees que un menor nos ha dado datos personales, escribe a {m}.",
 ]),
 ("Conservación", [
  ["<strong>Partida en tu dispositivo:</strong> hasta que borres el juego.",
   "<strong>Copia de iCloud / copia de seguridad de Google:</strong> hasta que la borres, según las normas de Apple o de Google.",
   "<strong>Firebase Analytics:</strong> los datos a nivel de evento se conservan durante el período de retención de Google Analytics (2 meses por defecto) y luego se eliminan; los informes agregados no contienen identificadores.",
   "<strong>AdMob y Unity Ads:</strong> según las normas de conservación propias de cada empresa (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> el ID de usuario anónimo y los registros de compra se conservan para verificar compras, completar entregas pendientes y gestionar reembolsos, mientras el juego esté disponible o hasta que nos pidas borrarlos; la normativa contable y fiscal puede exigir conservar algunos registros de transacciones durante más tiempo.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> los registros de pago y las puntuaciones se conservan según las políticas de Apple y de Google; no podemos borrarlos."],
 ]),
 ("Solicitudes de eliminación", [
  "Como no hay cuenta, no tenemos ningún registro a tu nombre. Para eliminar tus registros de compra en RevenueCat, escribe a {m} con tu número de pedido: en <strong>iOS</strong>, el ID de pedido del correo de recibo de Apple; en <strong>Android</strong>, el número de pedido que empieza por GPA. en el correo de recibo de Google Play. En un plazo de 30 días eliminamos el registro de cliente en RevenueCat y lo confirmamos por correo. Una vez eliminado, las compras anteriores ya no se pueden volver a verificar; lo que ya se entregó no se ve afectado.",
  "Los datos de Firebase y de anuncios no están vinculados a tu nombre, por lo que no podemos encontrarlos por nombre. Restablecer o borrar tu identificador de publicidad rompe el vínculo con datos de anuncios anteriores; también puedes usar las herramientas de Google o escribirnos.",
 ]),
 ("Tus opciones", [
  "En el juego: consentimiento de anuncios {S} › {P} › {A} (se muestra donde se requiere consentimiento); denunciar un anuncio {S} › {D} › {R}; restaurar compras {K} › {G}.",
  ["<strong>iOS:</strong> rastreo: Ajustes del iPhone › Privacidad y seguridad › Rastreo; notificaciones: Ajustes › Notificaciones › Brickwright; copia de iCloud: Ajustes › [tu nombre] › iCloud; Game Center: Ajustes › Game Center; suscripciones: Ajustes › [tu nombre] › Suscripciones.",
   "<strong>Android:</strong> ID de publicidad: Ajustes › Google › Anuncios (en algunos dispositivos Ajustes › Privacidad › Anuncios), donde puedes restablecerlo o borrarlo; notificaciones: Ajustes › Aplicaciones › Brickwright › Notificaciones; copia de seguridad: Ajustes › Google › Copia de seguridad (en algunos dispositivos Ajustes › Sistema › Copia de seguridad); suscripciones: Google Play › perfil › Pagos y suscripciones › Suscripciones; Play Games: ajustes de Google Play Games."],
  "Los nombres de los menús pueden variar ligeramente según el dispositivo y la versión del sistema.",
 ]),
 ("Transferencias internacionales", [
  "Los proveedores (Google, Unity, RevenueCat, Apple) pueden tratar datos en nuestro nombre como prestadores de servicios, según sus propios contratos y condiciones de tratamiento de datos, fuera de tu país (incluido Estados Unidos), con garantías como las cláusulas contractuales tipo (RGPD) y el artículo 9 de la KVKK turca. No enviamos a estos servicios más datos de los que el juego necesita.",
 ]),
 ("Tus derechos", [
  "Según el RGPD (UE/EEE, Reino Unido) tienes derecho de acceso, rectificación, supresión, limitación, portabilidad, oposición y retirada del consentimiento, y puedes reclamar ante tu autoridad de protección de datos. Los usuarios en Turquía tienen los derechos del artículo 11 de la KVKK. Escribe a {m}; para los datos en poder de los proveedores, reenviaremos tu solicitud o te diremos cómo contactarlos.",
 ]),
 ("Tiendas de apps y motor del juego", [
  "Apple y Google pueden tratar datos según sus propias políticas cuando descargas el juego. El juego está hecho con el motor Unity; los servicios de analítica propios de Unity están desactivados.",
 ]),
 ("Cambios", [
  "Si cambian los datos que recogemos o los servicios que usamos, actualizaremos esta página y pediremos antes cualquier permiso necesario.",
 ]),
 ("Políticas de privacidad de terceros", [LINKS]),
])

T["fr"] = ("Politique de confidentialité", "Dernière mise à jour : 16 décembre 2026", [
 ("Qui nous sommes et ce que couvre cette politique", [
  "Cette politique couvre le jeu mobile <strong>Brickwright</strong> (USTA: Şehir Kur en turc) sur iPhone et iPad (App Store) et sur Android (Google Play). Le jeu est publié sous le nom Brick Bloom par un développeur indépendant, qui est le responsable du traitement. Contact : {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Lorsque les deux plateformes fonctionnent différemment, nous l’indiquons avec <strong>iOS</strong> et <strong>Android</strong>. Certaines fonctions Android ne sont activées qu’une fois la version Android configurée pour elles ; dans ce cas, nous écrivons « lorsque cette fonction est activée sur Android ».",
 ]),
 ("En bref", [
  "Il n’y a ni compte ni inscription. Nous ne te demandons jamais ton nom, ton adresse e-mail ni ton numéro de téléphone, et nous n’exploitons aucun serveur propre, donc nous ne pouvons pas voir ta sauvegarde de jeu. Le jeu utilise ces services, décrits chacun plus bas : Google Firebase Analytics (statistiques d’usage), Google AdMob avec Unity Ads par médiation (vidéos récompensées facultatives), RevenueCat avec l’App Store ou Google Play (achats), Apple Game Center ou Google Play Games (classements et succès) et iCloud ou la sauvegarde Android (une copie de ta progression). Nous ne vendons pas de données et ne les utilisons pas pour t’identifier.",
 ]),
 ("Données sur ton appareil et sauvegardes", [
  "Ta progression, tes pièces, tes gemmes, tes réglages et le nom d’entreprise que tu saisis sont conservés dans un fichier de sauvegarde sur ton appareil.",
  ["<strong>iOS :</strong> si iCloud est activé, une copie de la sauvegarde est conservée dans ton propre compte iCloud (stockage clé-valeur iCloud), ce qui te permet de continuer sur un nouvel appareil ou après une réinstallation. C’est Apple qui stocke cette copie ; nous ne pouvons pas la voir.",
   "<strong>Android :</strong> le jeu autorise la sauvegarde automatique d’Android. Si la sauvegarde est activée, Android peut sauvegarder les fichiers du jeu, y compris la progression, dans ton compte Google et les restaurer lors d’une réinstallation. C’est Google qui stocke la sauvegarde ; nous ne pouvons pas la voir."],
  "Supprimer le jeu efface la sauvegarde de l’appareil. Une copie dans iCloud ou dans ta sauvegarde Google reste jusqu’à ce que tu la supprimes là-bas (voir « Tes choix »).",
 ]),
 ("Publicités (Google AdMob et Unity Ads)", [
  "Le jeu ne propose que des publicités récompensées : une publicité n’est affichée que lorsque tu touches un bouton pour en regarder une en échange d’une récompense. Si aucune publicité n’est disponible, les boutons de publicité ne sont pas affichés du tout. Les publicités sont gérées par Google AdMob ; certaines peuvent être diffusées par Unity Ads via la médiation d’AdMob.",
  "Pour afficher et mesurer les publicités et prévenir la fraude, Google (et Unity lorsqu’il diffuse la publicité) peut traiter : l’identifiant publicitaire de ton appareil (voir plus bas), l’adresse IP et la position approximative qui en est déduite, des informations sur l’appareil et le système d’exploitation, les interactions avec les publicités et des diagnostics techniques du SDK publicitaire. Chaque entreprise traite ces données selon sa propre politique.",
  ["<strong>Formulaire de consentement :</strong> là où le consentement est requis (par exemple dans l’Espace économique européen, au Royaume-Uni et en Suisse), le formulaire de consentement de Google s’affiche avant les publicités. Ton choix détermine si les publicités peuvent être personnalisées, et il s’applique aussi à Unity Ads et à Firebase. Tu peux le modifier à tout moment dans le jeu via {S} › {P} › {A}.",
   "<strong>iOS :</strong> le jeu demande l’autorisation via la fenêtre « Transparence du suivi des apps » d’Apple. Si tu refuses, des publicités s’affichent quand même, ton identifiant publicitaire (IDFA) n’est pas partagé et tu n’es pas suivi d’une app à l’autre.",
   "<strong>Android :</strong> Android n’a pas de fenêtre de suivi. Le jeu utilise l’identifiant publicitaire Android (autorisation AD_ID). Tu peux le réinitialiser ou le supprimer dans les paramètres d’Android (voir « Tes choix ») ; une fois supprimé, les apps ne reçoivent plus d’identifiant publicitaire."],
  "Si tu vois une publicité inappropriée, touche {S} › {D} › {R} dans le jeu. L’e-mail qui s’ouvre contient la version de l’app, le système d’exploitation, le modèle de l’appareil, le bloc d’annonces ainsi que l’identifiant de réponse et l’heure de la dernière publicité ; nous les utilisons uniquement pour signaler et bloquer la publicité auprès de Google.",
 ]),
 ("Achats", [
  "Le jeu vend des packs de gemmes facultatifs, des packs uniques et l’abonnement {C}. Les paiements sont gérés par la boutique ; les données de ta carte ne parviennent jamais ni à nous ni à RevenueCat.",
  ["<strong>iOS :</strong> les achats passent par l’App Store d’Apple.",
   "<strong>Android :</strong> lorsque les achats sont activés sur Android, ils passent par Google Play Billing."],
  "Pour vérifier les achats et livrer ce que tu as acheté, RevenueCat traite : un identifiant utilisateur anonyme généré au hasard, les enregistrements d’achat et de transaction (produit, prix, devise, date, identifiant de transaction de la boutique), des informations sur l’appareil et l’app, et l’adresse IP. Ces données ne sont pas liées à ton nom. Pour retrouver tes achats sur un nouvel appareil, touche {K} › {G} avec le même identifiant Apple ou le même compte Google.",
 ]),
 ("Statistiques d’usage (Google Firebase Analytics)", [
  "Pour améliorer le jeu, nous mesurons la façon dont il est joué. Firebase Analytics reçoit : des événements en jeu (tutoriel, début et fin des commandes, étoiles, niveau de l’entreprise, régions et missions annexes terminées, dépenses de gemmes, ouvertures de coffres et de la boutique, achats lancés, terminés ou échoués avec le produit et le prix, publicités récompensées et revenus publicitaires, étapes de chargement des publicités utilisées pour repérer les problèmes publicitaires, la réponse à la demande d’autorisation des notifications et les ouvertures depuis les notifications, partages et duels, ouverture d’écrans comme l’album, les statistiques et le bilan de l’année), des propriétés simples (tranche de progression, niveau de l’entreprise, si tu as déjà fait un achat, langue du jeu) et ce que Firebase collecte automatiquement : un identifiant d’instance d’app aléatoire, le modèle de l’appareil, le système d’exploitation, la langue, le pays déduit de l’adresse IP, la version de l’app et des informations de session.",
  "Firebase peut aussi lire l’identifiant publicitaire : sur <strong>iOS</strong> uniquement si tu as autorisé le suivi ; sur <strong>Android</strong> sauf si tu as supprimé ton identifiant publicitaire. Sur <strong>Android</strong>, Firebase peut aussi lire d’où le jeu a été installé (référent d’installation Google Play).",
  "Le nom de ton entreprise et tout ce que tu saisis ne sont jamais envoyés. Nous utilisons ces données uniquement de façon agrégée et non pour t’identifier. Ton choix dans le formulaire de consentement s’applique aussi à Firebase.",
 ]),
 ("Classements et succès", [
  ["<strong>iOS – Game Center :</strong> si tu es connecté à Game Center, tes scores (XP de l’entreprise, total d’étoiles, événement hebdomadaire) et tes succès sont envoyés à Apple, et ton nom Game Center et tes scores sont visibles par les autres joueurs. La politique de confidentialité d’Apple s’applique. Si tu n’es pas connecté, le jeu fonctionne de la même façon, sans classements.",
   "<strong>Android – Google Play Games :</strong> lorsque Google Play Games est activé sur Android, les mêmes scores et succès sont envoyés à Google Play Games Services, et le nom de ton profil Play Games et tes scores sont visibles par les autres joueurs. La politique de confidentialité de Google s’applique."],
 ]),
 ("Notifications", [
  "Si tu l’autorises, le jeu programme des rappels locaux sur ton appareil (coffre prêt, journée spéciale commencée, récompense quotidienne, énergie pleine, et un rappel après 3 jours d’absence). L’autorisation est demandée une seule fois, après ta première livraison. Les rappels sont créés sur l’appareil ; aucun serveur n’est utilisé et rien n’est envoyé.",
 ]),
 ("Widgets et autres fonctions de l’appareil", [
  "Le widget de l’écran d’accueil affiche le nom de ton entreprise, ta série, l’état de la récompense quotidienne, la commande de la semaine et les tâches. Ses données sont écrites uniquement sur ton appareil.",
  ["<strong>iOS :</strong> il existe aussi des widgets pour l’écran d’accueil et l’écran verrouillé, une Live Activity / Dynamic Island, Siri et Raccourcis, le centre de contrôle et une app Apple Watch. La Watch reçoit le même résumé directement de ton iPhone. Sur les appareils sous iOS 26 avec Apple Intelligence, la lettre du client est rédigée par le modèle sur l’appareil ; rien n’est envoyé.",
   "<strong>Android :</strong> un widget d’écran d’accueil et des raccourcis d’app (appui long sur l’icône)."],
  "Aucune de ces fonctions ne nous envoie de données.",
 ]),
 ("Partage, duels et SharePlay", [
  "Lorsque tu partages une photo de ta ville ou ton bilan de l’année, le jeu transmet l’image et le texte à la feuille de partage de ton appareil ; tu choisis où ils vont.",
  "Un lien de duel contient la commande, ton score de duel, tes étoiles et le nom de ton entreprise ; toute personne à qui tu l’envoies peut les voir. Le lien ouvre une page sur brick-bloom.github.io (GitHub Pages) qui se contente de le transmettre au jeu et ne stocke rien. GitHub peut enregistrer des données techniques d’accès, comme l’adresse IP, selon sa propre politique.",
  "<strong>iOS uniquement – SharePlay :</strong> pendant « Construire ensemble » lors d’un appel FaceTime, le nom de ton entreprise et l’avancement de ta construction sont partagés avec les personnes de l’appel via SharePlay d’Apple.",
 ]),
 ("Enfants", [
  "Le jeu ne s’adresse pas aux enfants et ne collecte pas sciemment de données personnelles d’enfants. Son contenu convient à tous (App Store 4+). Si tu penses qu’un enfant nous a transmis des données personnelles, écris à {m}.",
 ]),
 ("Durée de conservation", [
  ["<strong>Sauvegarde sur ton appareil :</strong> jusqu’à ce que tu supprimes le jeu.",
   "<strong>Copie iCloud / sauvegarde Google :</strong> jusqu’à ce que tu la supprimes, selon les règles d’Apple ou de Google.",
   "<strong>Firebase Analytics :</strong> les données au niveau des événements sont conservées pendant la durée de conservation de Google Analytics (2 mois par défaut), puis supprimées ; les rapports agrégés ne contiennent aucun identifiant.",
   "<strong>AdMob et Unity Ads :</strong> selon les règles de conservation propres à chaque entreprise (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat :</strong> l’identifiant utilisateur anonyme et les enregistrements d’achat sont conservés pour vérifier les achats, effectuer les livraisons manquées et traiter les remboursements, aussi longtemps que le jeu est disponible ou jusqu’à ce que tu nous demandes de les supprimer ; le droit comptable et fiscal peut imposer de conserver certains enregistrements de transaction plus longtemps.",
   "<strong>Apple, Google, Game Center, Play Games :</strong> les enregistrements de paiement et les scores sont conservés selon les politiques d’Apple et de Google ; nous ne pouvons pas les supprimer."],
 ]),
 ("Demandes de suppression", [
  "Comme il n’y a pas de compte, nous ne détenons aucun enregistrement à ton nom. Pour faire supprimer tes enregistrements d’achat chez RevenueCat, écris à {m} en indiquant ton numéro de commande : sur <strong>iOS</strong>, l’ID de commande figurant dans l’e-mail de reçu d’Apple ; sur <strong>Android</strong>, le numéro de commande commençant par GPA. dans l’e-mail de reçu de Google Play. Sous 30 jours, nous supprimons la fiche client chez RevenueCat et te le confirmons par e-mail. Une fois la suppression faite, les achats passés ne peuvent plus être revérifiés ; les éléments déjà livrés ne sont pas affectés.",
  "Les données Firebase et publicitaires ne sont pas liées à ton nom, nous ne pouvons donc pas les retrouver par ton nom. Réinitialiser ou supprimer ton identifiant publicitaire rompt le lien avec les données publicitaires passées ; tu peux aussi utiliser les outils de Google ou nous écrire.",
 ]),
 ("Tes choix", [
  "Dans le jeu : consentement aux publicités {S} › {P} › {A} (affiché là où le consentement est requis) ; signaler une publicité {S} › {D} › {R} ; restaurer les achats {K} › {G}.",
  ["<strong>iOS :</strong> suivi : Réglages de l’iPhone › Confidentialité et sécurité › Suivi ; notifications : Réglages › Notifications › Brickwright ; copie iCloud : Réglages › [ton nom] › iCloud ; Game Center : Réglages › Game Center ; abonnements : Réglages › [ton nom] › Abonnements.",
   "<strong>Android :</strong> identifiant publicitaire : Paramètres › Google › Annonces (sur certains appareils Paramètres › Confidentialité › Annonces), où tu peux le réinitialiser ou le supprimer ; notifications : Paramètres › Applications › Brickwright › Notifications ; sauvegarde : Paramètres › Google › Sauvegarde (sur certains appareils Paramètres › Système › Sauvegarde) ; abonnements : Google Play › profil › Paiements et abonnements › Abonnements ; Play Games : paramètres de Google Play Games."],
  "Le nom des menus peut différer légèrement selon l’appareil et la version du système.",
 ]),
 ("Transferts internationaux", [
  "Les fournisseurs (Google, Unity, RevenueCat, Apple) peuvent traiter des données pour notre compte en tant que prestataires, selon leurs propres contrats et conditions de traitement des données, hors de ton pays (notamment aux États-Unis), avec des garanties telles que les clauses contractuelles types (RGPD) et l’article 9 de la KVKK turque. Nous n’envoyons à ces services pas plus de données que ce dont le jeu a besoin.",
 ]),
 ("Tes droits", [
  "Selon le RGPD (UE/EEE, Royaume-Uni), tu disposes des droits d’accès, de rectification, d’effacement, de limitation, de portabilité, d’opposition et de retrait du consentement, et tu peux saisir ton autorité de protection des données. Les utilisateurs en Turquie ont les droits de l’article 11 de la KVKK. Écris à {m} ; pour les données détenues par les fournisseurs, nous transmettrons ta demande ou t’indiquerons comment les joindre.",
 ]),
 ("Boutiques d’apps et moteur de jeu", [
  "Apple et Google peuvent traiter des données selon leurs propres politiques lorsque tu télécharges le jeu. Le jeu est réalisé avec le moteur Unity ; les services d’analyse propres à Unity sont désactivés.",
 ]),
 ("Modifications", [
  "Si les données que nous collectons ou les services que nous utilisons changent, nous mettrons cette page à jour et demanderons d’abord toute autorisation requise.",
 ]),
 ("Politiques de confidentialité de tiers", [LINKS]),
])

T["it"] = ("Informativa sulla privacy", "Ultimo aggiornamento: 16 dicembre 2026", [
 ("Chi siamo e cosa copre questa informativa", [
  "Questa informativa riguarda il gioco per dispositivi mobili <strong>Brickwright</strong> (USTA: Şehir Kur in turco) su iPhone e iPad (App Store) e su Android (Google Play). Il gioco è pubblicato come Brick Bloom da uno sviluppatore indipendente, che è il titolare del trattamento. Contatto: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Dove le due piattaforme funzionano in modo diverso, lo indichiamo con <strong>iOS</strong> e <strong>Android</strong>. Alcune funzioni Android si attivano solo dopo che la versione Android è stata predisposta; per queste scriviamo «quando questa funzione è attiva su Android».",
 ]),
 ("In breve", [
  "Non ci sono account né registrazione. Non ti chiediamo mai nome, indirizzo e-mail o numero di telefono, e non gestiamo server nostri, quindi non possiamo vedere il tuo salvataggio. Il gioco usa questi servizi, descritti uno per uno più sotto: Google Firebase Analytics (statistiche d’uso), Google AdMob con Unity Ads tramite mediazione (video con premio facoltativi), RevenueCat con l’App Store o Google Play (acquisti), Apple Game Center o Google Play Games (classifiche e obiettivi) e iCloud o il backup di Android (una copia del tuo salvataggio). Non vendiamo dati e non li usiamo per identificarti.",
 ]),
 ("Dati sul tuo dispositivo e backup", [
  "I tuoi progressi, le monete, le gemme, le impostazioni e il nome dell’azienda che scrivi sono conservati in un file di salvataggio sul dispositivo.",
  ["<strong>iOS:</strong> se iCloud è attivo, una copia del salvataggio è conservata nel tuo account iCloud (archiviazione chiave-valore di iCloud), così puoi continuare su un nuovo dispositivo o dopo una reinstallazione. Questa copia è archiviata da Apple; noi non possiamo vederla.",
   "<strong>Android:</strong> il gioco consente il backup automatico di Android. Se il backup è attivo, Android può salvare i file del gioco, compreso il salvataggio, nel tuo account Google e ripristinarli quando reinstalli. Il backup è archiviato da Google; noi non possiamo vederlo."],
  "Eliminando il gioco il salvataggio viene rimosso dal dispositivo. Una copia su iCloud o nel tuo backup Google resta finché non la elimini lì (vedi «Le tue scelte»).",
 ]),
 ("Pubblicità (Google AdMob e Unity Ads)", [
  "Il gioco ha solo annunci con premio: un annuncio viene mostrato solo quando tocchi un pulsante per guardarne uno in cambio di un premio. Se non c’è alcun annuncio disponibile, i pulsanti degli annunci non vengono mostrati affatto. Gli annunci sono gestiti da Google AdMob; alcuni possono essere forniti da Unity Ads tramite la mediazione di AdMob.",
  "Per mostrare e misurare gli annunci e prevenire le frodi, Google (e Unity quando fornisce l’annuncio) può trattare: l’identificatore pubblicitario del tuo dispositivo (vedi sotto), l’indirizzo IP e la posizione approssimativa che ne deriva, informazioni sul dispositivo e sul sistema operativo, le interazioni con gli annunci e dati diagnostici tecnici dell’SDK pubblicitario. Ogni azienda tratta questi dati secondo la propria informativa.",
  ["<strong>Modulo di consenso:</strong> dove il consenso è richiesto (per esempio nello Spazio economico europeo, nel Regno Unito e in Svizzera), prima degli annunci compare il modulo di consenso di Google. La tua scelta decide se gli annunci possono essere personalizzati e vale anche per Unity Ads e Firebase. Puoi cambiarla in qualsiasi momento nel gioco in {S} › {P} › {A}.",
   "<strong>iOS:</strong> il gioco chiede il permesso tramite la richiesta «Trasparenza sul tracciamento delle app» di Apple. Se rifiuti, gli annunci compaiono comunque, il tuo identificatore pubblicitario (IDFA) non viene condiviso e non sei tracciato tra le app.",
   "<strong>Android:</strong> Android non ha una richiesta di tracciamento. Il gioco usa l’ID pubblicità di Android (autorizzazione AD_ID). Puoi reimpostarlo o eliminarlo nelle impostazioni di Android (vedi «Le tue scelte»); una volta eliminato, le app non ricevono alcun ID pubblicità."],
  "Se vedi un annuncio inappropriato, tocca {S} › {D} › {R} nel gioco. L’e-mail che si apre include la versione dell’app, il sistema operativo, il modello del dispositivo, il blocco di annunci e l’ID di risposta e l’ora dell’ultimo annuncio; li usiamo solo per segnalare e bloccare l’annuncio presso Google.",
 ]),
 ("Acquisti", [
  "Il gioco vende pacchetti di gemme facoltativi, pacchetti una tantum e l’abbonamento {C}. I pagamenti sono gestiti dallo store; i dati della tua carta non arrivano mai né a noi né a RevenueCat.",
  ["<strong>iOS:</strong> gli acquisti passano dall’App Store di Apple.",
   "<strong>Android:</strong> quando gli acquisti sono attivi su Android, passano da Google Play Billing."],
  "Per verificare gli acquisti e consegnare ciò che hai comprato, RevenueCat tratta: un ID utente anonimo generato casualmente, i record di acquisto e di transazione (prodotto, prezzo, valuta, data, ID transazione dello store), informazioni sul dispositivo e sull’app, e l’indirizzo IP. Questi dati non sono collegati al tuo nome. Per recuperare gli acquisti su un nuovo dispositivo, tocca {K} › {G} con lo stesso ID Apple o lo stesso account Google.",
 ]),
 ("Statistiche d’uso (Google Firebase Analytics)", [
  "Per migliorare il gioco misuriamo come viene giocato. Firebase Analytics riceve: eventi di gioco (tutorial, inizio e fine degli ordini, stelle, livello dell’azienda, regioni e lavoretti completati, spesa di gemme, aperture di forzieri e del negozio, acquisti avviati, completati o falliti con prodotto e prezzo, annunci con premio e ricavi pubblicitari, passaggi di caricamento degli annunci usati per individuare problemi con gli annunci, la risposta alla richiesta di permesso per le notifiche e le aperture dalle notifiche, condivisioni e duelli, apertura di schermate come l’album, le statistiche e il riepilogo dell’anno), proprietà semplici (fascia di progressi, livello dell’azienda, se hai già fatto un acquisto, lingua del gioco) e ciò che Firebase raccoglie automaticamente: un ID di istanza dell’app casuale, modello del dispositivo, sistema operativo, lingua, paese ricavato dall’indirizzo IP, versione dell’app e informazioni di sessione.",
  "Firebase può anche leggere l’identificatore pubblicitario: su <strong>iOS</strong> solo se hai consentito il tracciamento; su <strong>Android</strong> a meno che tu non abbia eliminato il tuo ID pubblicità. Su <strong>Android</strong> Firebase può anche leggere da dove è stato installato il gioco (referrer di installazione di Google Play).",
  "Il nome della tua azienda e tutto ciò che scrivi non vengono mai inviati. Usiamo questi dati solo in forma aggregata e non per identificarti. La tua scelta nel modulo di consenso vale anche per Firebase.",
 ]),
 ("Classifiche e obiettivi", [
  ["<strong>iOS – Game Center:</strong> se hai effettuato l’accesso a Game Center, i tuoi punteggi (XP dell’azienda, stelle totali, evento settimanale) e i tuoi obiettivi vengono inviati ad Apple, e il tuo nome Game Center e i tuoi punteggi sono visibili agli altri giocatori. Vale l’informativa sulla privacy di Apple. Se non hai effettuato l’accesso, il gioco funziona allo stesso modo, senza classifiche.",
   "<strong>Android – Google Play Games:</strong> quando Google Play Games è attivo su Android, gli stessi punteggi e obiettivi vengono inviati a Google Play Games Services, e il nome del tuo profilo Play Games e i tuoi punteggi sono visibili agli altri giocatori. Vale l’informativa sulla privacy di Google."],
 ]),
 ("Notifiche", [
  "Se lo consenti, il gioco programma promemoria locali sul tuo dispositivo (forziere pronto, giornata speciale iniziata, premio giornaliero, energia piena e un promemoria dopo 3 giorni di assenza). Il permesso viene chiesto una sola volta, dopo la tua prima consegna. I promemoria sono creati sul dispositivo; non viene usato alcun server e non viene inviato nulla.",
 ]),
 ("Widget e altre funzioni del dispositivo", [
  "Il widget della schermata Home mostra il nome della tua azienda, la serie, lo stato del premio giornaliero, l’ordine settimanale e le attività. I suoi dati sono scritti solo sul tuo dispositivo.",
  ["<strong>iOS:</strong> ci sono anche widget per la schermata Home e per la schermata di blocco, una Live Activity / Dynamic Island, Siri e Comandi rapidi, il Centro di Controllo e un’app per Apple Watch. Il Watch riceve lo stesso riepilogo direttamente dal tuo iPhone. Sui dispositivi con iOS 26 e Apple Intelligence, la lettera del cliente è scritta dal modello sul dispositivo; non viene inviato nulla.",
   "<strong>Android:</strong> un widget per la schermata Home e scorciatoie dell’app (tieni premuta l’icona)."],
  "Nessuna di queste funzioni ci invia dati.",
 ]),
 ("Condivisione, duelli e SharePlay", [
  "Quando condividi una foto della tua città o il riepilogo dell’anno, il gioco passa l’immagine e il testo al foglio di condivisione del tuo dispositivo; sei tu a scegliere dove vanno.",
  "Un link di duello contiene l’ordine, il tuo punteggio nel duello, le tue stelle e il nome della tua azienda; chiunque lo riceva da te può vederli. Il link apre una pagina su brick-bloom.github.io (GitHub Pages) che si limita a passarlo al gioco e non memorizza nulla. GitHub può registrare dati tecnici di accesso, come l’indirizzo IP, secondo la propria informativa.",
  "<strong>Solo iOS – SharePlay:</strong> durante «Costruiamo insieme» in una chiamata FaceTime, il nome della tua azienda e i progressi delle costruzioni vengono condivisi con le persone in chiamata tramite SharePlay di Apple.",
 ]),
 ("Minori", [
  "Il gioco non è rivolto ai bambini e non raccoglie consapevolmente dati personali di minori. I suoi contenuti sono adatti a tutti (App Store 4+). Se ritieni che un minore ci abbia fornito dati personali, scrivi a {m}.",
 ]),
 ("Conservazione", [
  ["<strong>Salvataggio sul tuo dispositivo:</strong> finché non elimini il gioco.",
   "<strong>Copia su iCloud / backup Google:</strong> finché non la elimini, secondo le regole di Apple o di Google.",
   "<strong>Firebase Analytics:</strong> i dati a livello di evento sono conservati per il periodo di conservazione di Google Analytics (2 mesi per impostazione predefinita) e poi eliminati; i report aggregati non contengono identificatori.",
   "<strong>AdMob e Unity Ads:</strong> secondo le regole di conservazione proprie di ciascuna azienda (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> l’ID utente anonimo e i record di acquisto sono conservati per verificare gli acquisti, completare consegne mancate e gestire i rimborsi, finché il gioco è disponibile o finché non ci chiedi di eliminarli; la normativa contabile e fiscale può richiedere di conservare alcuni record di transazione più a lungo.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> i record di pagamento e i punteggi sono conservati secondo le politiche di Apple e di Google; non possiamo eliminarli."],
 ]),
 ("Richieste di cancellazione", [
  "Poiché non esiste un account, non abbiamo alcun record a tuo nome. Per far eliminare i tuoi record di acquisto presso RevenueCat, scrivi a {m} con il numero del tuo ordine: su <strong>iOS</strong> l’ID ordine nell’e-mail di ricevuta di Apple; su <strong>Android</strong> il numero d’ordine che inizia con GPA. nell’e-mail di ricevuta di Google Play. Entro 30 giorni eliminiamo il record cliente presso RevenueCat e lo confermiamo via e-mail. Dopo l’eliminazione, gli acquisti passati non possono più essere riverificati; ciò che è già stato consegnato non viene toccato.",
  "I dati di Firebase e quelli pubblicitari non sono collegati al tuo nome, quindi non possiamo trovarli tramite il nome. Reimpostare o eliminare il tuo identificatore pubblicitario interrompe il collegamento con i dati pubblicitari passati; puoi anche usare gli strumenti di Google o scriverci.",
 ]),
 ("Le tue scelte", [
  "Nel gioco: consenso agli annunci {S} › {P} › {A} (mostrato dove il consenso è richiesto); segnalare un annuncio {S} › {D} › {R}; ripristinare gli acquisti {K} › {G}.",
  ["<strong>iOS:</strong> tracciamento: Impostazioni iPhone › Privacy e sicurezza › Tracciamento; notifiche: Impostazioni › Notifiche › Brickwright; copia iCloud: Impostazioni › [il tuo nome] › iCloud; Game Center: Impostazioni › Game Center; abbonamenti: Impostazioni › [il tuo nome] › Abbonamenti.",
   "<strong>Android:</strong> ID pubblicità: Impostazioni › Google › Annunci (su alcuni dispositivi Impostazioni › Privacy › Annunci), dove puoi reimpostarlo o eliminarlo; notifiche: Impostazioni › App › Brickwright › Notifiche; backup: Impostazioni › Google › Backup (su alcuni dispositivi Impostazioni › Sistema › Backup); abbonamenti: Google Play › profilo › Pagamenti e abbonamenti › Abbonamenti; Play Games: impostazioni di Google Play Games."],
  "I nomi dei menu possono differire leggermente a seconda del dispositivo e della versione del sistema.",
 ]),
 ("Trasferimenti internazionali", [
  "I fornitori (Google, Unity, RevenueCat, Apple) possono trattare dati per nostro conto come fornitori di servizi, secondo i propri contratti e le proprie condizioni di trattamento dei dati, fuori dal tuo paese (anche negli Stati Uniti), con garanzie come le clausole contrattuali standard (GDPR) e l’articolo 9 della KVKK turca. A questi servizi non inviamo più dati di quelli necessari al gioco.",
 ]),
 ("I tuoi diritti", [
  "Ai sensi del GDPR (UE/SEE, Regno Unito) hai diritto di accesso, rettifica, cancellazione, limitazione, portabilità, opposizione e revoca del consenso, e puoi presentare reclamo alla tua autorità per la protezione dei dati. Gli utenti in Turchia hanno i diritti dell’articolo 11 della KVKK. Scrivi a {m}; per i dati in possesso dei fornitori inoltreremo la tua richiesta o ti diremo come raggiungerli.",
 ]),
 ("Store di app e motore di gioco", [
  "Apple e Google possono trattare dati secondo le proprie politiche quando scarichi il gioco. Il gioco è realizzato con il motore Unity; i servizi di analisi propri di Unity sono disattivati.",
 ]),
 ("Modifiche", [
  "Se i dati che raccogliamo o i servizi che usiamo cambiano, aggiorneremo questa pagina e chiederemo prima ogni permesso necessario.",
 ]),
 ("Informative sulla privacy di terze parti", [LINKS]),
])

T["pt"] = ("Política de Privacidade", "Última atualização: 16 de dezembro de 2026", [
 ("Quem somos e o que esta política cobre", [
  "Esta política cobre o jogo para celular <strong>Brickwright</strong> (USTA: Şehir Kur em turco) no iPhone e no iPad (App Store) e no Android (Google Play). O jogo é publicado como Brick Bloom por um desenvolvedor individual, que é o controlador dos dados. Contato: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Onde as duas plataformas funcionam de forma diferente, indicamos com <strong>iOS</strong> e <strong>Android</strong>. Alguns recursos do Android só são ativados depois que a versão para Android é preparada para eles; nesses casos escrevemos “quando este recurso está ativado no Android”.",
 ]),
 ("Em resumo", [
  "Não há conta nem cadastro. Nunca pedimos seu nome, e-mail ou telefone, e não operamos servidores próprios, então não conseguimos ver seu progresso salvo. O jogo usa estes serviços, descritos cada um abaixo: Google Firebase Analytics (estatísticas de uso), Google AdMob com Unity Ads por mediação (anúncios recompensados opcionais), RevenueCat com a App Store ou o Google Play (compras), Apple Game Center ou Google Play Games (rankings e conquistas) e iCloud ou o backup do Android (uma cópia do seu progresso). Não vendemos dados e não os usamos para identificar você.",
 ]),
 ("Dados no seu aparelho e backups", [
  "Seu progresso, suas moedas, suas gemas, suas configurações e o nome da empresa que você digita ficam em um arquivo de save no seu aparelho.",
  ["<strong>iOS:</strong> se o iCloud estiver ativado, uma cópia do save fica na sua própria conta do iCloud (armazenamento de chave-valor do iCloud), para você continuar em um aparelho novo ou depois de reinstalar. A Apple armazena essa cópia; nós não conseguimos vê-la.",
   "<strong>Android:</strong> o jogo permite o backup automático do Android. Se o backup estiver ativado, o Android pode fazer backup dos arquivos do jogo, incluindo o save, na sua conta Google e restaurá-los quando você reinstalar. O Google armazena o backup; nós não conseguimos vê-lo."],
  "Apagar o jogo remove o save do aparelho. Uma cópia no iCloud ou no seu backup do Google continua lá até você apagá-la (veja “Suas escolhas”).",
 ]),
 ("Anúncios (Google AdMob e Unity Ads)", [
  "O jogo tem apenas anúncios recompensados: um anúncio só aparece quando você toca em um botão para assistir a um em troca de uma recompensa. Se nenhum anúncio estiver disponível, os botões de anúncio não aparecem de forma alguma. Os anúncios são gerenciados pelo Google AdMob; alguns podem ser veiculados pelo Unity Ads por meio da mediação do AdMob.",
  "Para exibir e medir os anúncios e prevenir fraudes, o Google (e a Unity, quando ela veicula o anúncio) pode tratar: o identificador de publicidade do seu aparelho (veja abaixo), o endereço IP e a localização aproximada derivada dele, informações do aparelho e do sistema operacional, interações com os anúncios e diagnósticos técnicos do SDK de anúncios. Cada empresa trata esses dados conforme a própria política.",
  ["<strong>Formulário de consentimento:</strong> onde o consentimento é exigido (por exemplo, no Espaço Econômico Europeu, no Reino Unido e na Suíça), o formulário de consentimento do Google aparece antes dos anúncios. Sua escolha decide se os anúncios podem ser personalizados e também vale para o Unity Ads e o Firebase. Você pode mudá-la a qualquer momento no jogo em {S} › {P} › {A}.",
   "<strong>iOS:</strong> o jogo pede permissão por meio do aviso “Transparência de Rastreamento de Apps” da Apple. Se você recusar, os anúncios continuam aparecendo, seu identificador de publicidade (IDFA) não é compartilhado e você não é rastreado entre apps.",
   "<strong>Android:</strong> o Android não tem um aviso de rastreamento. O jogo usa o ID de publicidade do Android (permissão AD_ID). Você pode redefini-lo ou excluí-lo nas configurações do Android (veja “Suas escolhas”); depois de excluído, os apps não recebem nenhum ID de publicidade."],
  "Se você vir um anúncio inadequado, toque em {S} › {D} › {R} no jogo. O e-mail que abrir inclui a versão do app, o sistema operacional, o modelo do aparelho, o bloco de anúncios e o ID de resposta e o horário do último anúncio; usamos isso apenas para denunciar e bloquear o anúncio junto ao Google.",
 ]),
 ("Compras", [
  "O jogo vende pacotes de gemas opcionais, pacotes únicos e a assinatura {C}. Os pagamentos são processados pela loja; os dados do seu cartão nunca chegam até nós nem até a RevenueCat.",
  ["<strong>iOS:</strong> as compras são feitas pela App Store da Apple.",
   "<strong>Android:</strong> quando as compras estão ativadas no Android, elas são feitas pelo Google Play Billing."],
  "Para verificar as compras e entregar o que você comprou, a RevenueCat trata: um ID de usuário anônimo gerado aleatoriamente, registros de compra e de transação (produto, preço, moeda, data, ID da transação da loja), informações do aparelho e do app, e o endereço IP. Isso não é vinculado ao seu nome. Para recuperar as compras em um aparelho novo, toque em {K} › {G} com o mesmo ID Apple ou a mesma conta Google.",
 ]),
 ("Estatísticas de uso (Google Firebase Analytics)", [
  "Para melhorar o jogo, medimos como ele é jogado. O Firebase Analytics recebe: eventos do jogo (tutorial, início e fim de pedidos, estrelas, nível da empresa, regiões e bicos concluídos, gasto de gemas, aberturas de baús e da loja, compras iniciadas, concluídas ou com falha com produto e preço, anúncios recompensados e receita de anúncios, etapas de carregamento de anúncios usadas para encontrar problemas com anúncios, a resposta à permissão de notificações e as aberturas a partir de notificações, compartilhamentos e duelos, abertura de telas como o álbum, as estatísticas e o resumo do ano), propriedades simples (faixa de progresso, nível da empresa, se você já fez uma compra, idioma do jogo) e o que o Firebase coleta automaticamente: um ID de instância do app aleatório, modelo do aparelho, sistema operacional, idioma, país derivado do endereço IP, versão do app e informações de sessão.",
  "O Firebase também pode ler o identificador de publicidade: no <strong>iOS</strong> somente se você permitiu o rastreamento; no <strong>Android</strong> a menos que você tenha excluído seu ID de publicidade. No <strong>Android</strong>, o Firebase também pode ler de onde o jogo foi instalado (referenciador de instalação do Google Play).",
  "O nome da sua empresa e qualquer coisa que você digita nunca são enviados. Usamos esses dados apenas de forma agregada e não para identificar você. Sua escolha no formulário de consentimento também vale para o Firebase.",
 ]),
 ("Rankings e conquistas", [
  ["<strong>iOS – Game Center:</strong> se você estiver conectado ao Game Center, suas pontuações (XP da empresa, total de estrelas, evento semanal) e conquistas são enviadas à Apple, e seu nome no Game Center e suas pontuações ficam visíveis para outros jogadores. Vale a política de privacidade da Apple. Se você não estiver conectado, o jogo funciona igual, sem rankings.",
   "<strong>Android – Google Play Games:</strong> quando o Google Play Games está ativado no Android, as mesmas pontuações e conquistas são enviadas ao Google Play Games Services, e o nome do seu perfil no Play Games e suas pontuações ficam visíveis para outros jogadores. Vale a política de privacidade do Google."],
 ]),
 ("Notificações", [
  "Se você permitir, o jogo agenda lembretes locais no seu aparelho (baú pronto, dia especial iniciado, recompensa diária, energia cheia e um lembrete após 3 dias de ausência). A permissão é pedida uma única vez, depois da sua primeira entrega. Os lembretes são criados no aparelho; nenhum servidor é usado e nada é enviado.",
 ]),
 ("Widgets e outros recursos do aparelho", [
  "O widget da tela inicial mostra o nome da sua empresa, sua sequência, o status da recompensa diária, o pedido semanal e as tarefas. Os dados dele são gravados apenas no seu aparelho.",
  ["<strong>iOS:</strong> também há widgets para a tela de início e a tela bloqueada, uma Live Activity / Dynamic Island, Siri e Atalhos, a Central de Controle e um app para Apple Watch. O Watch recebe o mesmo resumo diretamente do seu iPhone. Em aparelhos com iOS 26 e Apple Intelligence, a carta do cliente é escrita pelo modelo no próprio aparelho; nada é enviado.",
   "<strong>Android:</strong> um widget para a tela inicial e atalhos do app (toque e segure o ícone)."],
  "Nenhum desses recursos envia dados para nós.",
 ]),
 ("Compartilhamento, duelos e SharePlay", [
  "Quando você compartilha uma foto da sua cidade ou o resumo do seu ano, o jogo entrega a imagem e o texto à folha de compartilhamento do seu aparelho; você escolhe para onde vão.",
  "Um link de duelo contém o pedido, sua pontuação no duelo, suas estrelas e o nome da sua empresa; qualquer pessoa para quem você o enviar pode ver essas informações. O link abre uma página em brick-bloom.github.io (GitHub Pages) que apenas o repassa ao jogo e não armazena nada. O GitHub pode registrar dados técnicos de acesso, como o endereço IP, conforme a própria política.",
  "<strong>Somente iOS – SharePlay:</strong> durante “Construir juntos” em uma chamada do FaceTime, o nome da sua empresa e o progresso das construções são compartilhados com as pessoas da chamada pelo SharePlay da Apple.",
 ]),
 ("Crianças", [
  "O jogo não é voltado a crianças e não coleta intencionalmente dados pessoais de crianças. O conteúdo é adequado a todos (App Store 4+). Se você acredita que uma criança nos deu dados pessoais, escreva para {m}.",
 ]),
 ("Retenção", [
  ["<strong>Save no seu aparelho:</strong> até você apagar o jogo.",
   "<strong>Cópia no iCloud / backup do Google:</strong> até você apagá-la, conforme as regras da Apple ou do Google.",
   "<strong>Firebase Analytics:</strong> os dados em nível de evento são mantidos pelo período de retenção do Google Analytics (2 meses por padrão) e depois excluídos; os relatórios agregados não contêm identificadores.",
   "<strong>AdMob e Unity Ads:</strong> conforme as regras de retenção de cada empresa (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> o ID de usuário anônimo e os registros de compra são mantidos para verificar compras, concluir entregas que falharam e tratar reembolsos, enquanto o jogo estiver disponível ou até você pedir que sejam excluídos; a legislação contábil e fiscal pode exigir que alguns registros de transação sejam mantidos por mais tempo.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> os registros de pagamento e as pontuações são mantidos conforme as políticas da Apple e do Google; não podemos excluí-los."],
 ]),
 ("Pedidos de exclusão", [
  "Como não há conta, não temos nenhum registro em seu nome. Para excluir seus registros de compra na RevenueCat, envie um e-mail para {m} com o número do seu pedido: no <strong>iOS</strong>, o ID do pedido no e-mail de recibo da Apple; no <strong>Android</strong>, o número do pedido que começa com GPA. no e-mail de recibo do Google Play. Em até 30 dias excluímos o registro do cliente na RevenueCat e confirmamos por e-mail. Depois de excluídas, as compras anteriores não podem mais ser reverificadas; o que já foi entregue não é afetado.",
  "Os dados do Firebase e de anúncios não são vinculados ao seu nome, então não conseguimos encontrá-los pelo nome. Redefinir ou excluir seu identificador de publicidade rompe o vínculo com dados de anúncios anteriores; você também pode usar as ferramentas do Google ou nos escrever.",
 ]),
 ("Suas escolhas", [
  "No jogo: consentimento de anúncios {S} › {P} › {A} (exibido onde o consentimento é exigido); denunciar um anúncio {S} › {D} › {R}; restaurar compras {K} › {G}.",
  ["<strong>iOS:</strong> rastreamento: Ajustes do iPhone › Privacidade e Segurança › Rastreamento; notificações: Ajustes › Notificações › Brickwright; cópia do iCloud: Ajustes › [seu nome] › iCloud; Game Center: Ajustes › Game Center; assinaturas: Ajustes › [seu nome] › Assinaturas.",
   "<strong>Android:</strong> ID de publicidade: Configurações › Google › Anúncios (em alguns aparelhos Configurações › Privacidade › Anúncios), onde você pode redefini-lo ou excluí-lo; notificações: Configurações › Apps › Brickwright › Notificações; backup: Configurações › Google › Backup (em alguns aparelhos Configurações › Sistema › Backup); assinaturas: Google Play › perfil › Pagamentos e assinaturas › Assinaturas; Play Games: configurações do Google Play Games."],
  "Os nomes dos menus podem variar um pouco conforme o aparelho e a versão do sistema.",
 ]),
 ("Transferências internacionais", [
  "Os provedores (Google, Unity, RevenueCat, Apple) podem tratar dados em nosso nome como prestadores de serviço, conforme seus próprios contratos e termos de tratamento de dados, fora do seu país (inclusive nos Estados Unidos), com garantias como cláusulas contratuais padrão (GDPR) e o artigo 9 da KVKK turca. Não enviamos a esses serviços mais dados do que o jogo precisa.",
 ]),
 ("Seus direitos", [
  "Pelo GDPR (UE/EEE, Reino Unido) você tem direito de acesso, retificação, exclusão, limitação, portabilidade, oposição e retirada do consentimento, e pode reclamar à sua autoridade de proteção de dados. Usuários na Turquia têm os direitos do artigo 11 da KVKK. Escreva para {m}; para dados em poder dos provedores, encaminharemos seu pedido ou diremos como contatá-los.",
 ]),
 ("Lojas de apps e motor do jogo", [
  "A Apple e o Google podem tratar dados conforme as próprias políticas quando você baixa o jogo. O jogo é feito com o motor Unity; os serviços de análise próprios da Unity estão desativados.",
 ]),
 ("Alterações", [
  "Se os dados que coletamos ou os serviços que usamos mudarem, atualizaremos esta página e pediremos antes qualquer permissão necessária.",
 ]),
 ("Políticas de privacidade de terceiros", [LINKS]),
])

T["nl"] = ("Privacybeleid", "Laatst bijgewerkt: 16 december 2026", [
 ("Wie wij zijn en waar dit voor geldt", [
  "Dit beleid geldt voor de mobiele game <strong>Brickwright</strong> (in het Turks USTA: Şehir Kur) op iPhone en iPad (App Store) en op Android (Google Play). De game wordt uitgebracht als Brick Bloom door een individuele ontwikkelaar, die de verwerkingsverantwoordelijke is. Contact: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Waar de twee platforms verschillend werken, vermelden we dat met <strong>iOS</strong> en <strong>Android</strong>. Sommige Android-functies worden pas ingeschakeld nadat de Android-versie ervoor is ingericht; daarvoor schrijven we “wanneer deze functie op Android is ingeschakeld”.",
 ]),
 ("Kort samengevat", [
  "Er is geen account en geen registratie. We vragen nooit om je naam, e-mailadres of telefoonnummer, en we hebben zelf geen servers, dus we kunnen je voortgang niet zien. De game gebruikt de volgende diensten, die hieronder elk worden beschreven: Google Firebase Analytics (gebruiksstatistieken), Google AdMob met Unity Ads via bemiddeling (optionele beloningsadvertenties), RevenueCat met de App Store of Google Play (aankopen), Apple Game Center of Google Play Games (ranglijsten en prestaties) en iCloud of Android-back-up (een kopie van je voortgang). We verkopen geen gegevens en gebruiken ze niet om jou te identificeren.",
 ]),
 ("Gegevens op je apparaat en back-ups", [
  "Je voortgang, munten, edelstenen, instellingen en de bedrijfsnaam die je typt worden opgeslagen in een opslagbestand op je apparaat.",
  ["<strong>iOS:</strong> als iCloud aan staat, wordt een kopie van je voortgang bewaard in je eigen iCloud-account (iCloud-sleutelwaardeopslag), zodat je op een nieuw apparaat of na een herinstallatie verder kunt spelen. Apple bewaart deze kopie; wij kunnen haar niet zien.",
   "<strong>Android:</strong> de game staat de automatische back-up van Android toe. Als back-up aan staat, kan Android de bestanden van de game, inclusief je voortgang, back-uppen naar je Google-account en terugzetten wanneer je opnieuw installeert. Google bewaart de back-up; wij kunnen haar niet zien."],
  "Als je de game verwijdert, verdwijnt de voortgang van het apparaat. Een kopie in iCloud of in je Google-back-up blijft staan tot je die daar verwijdert (zie “Jouw keuzes”).",
 ]),
 ("Advertenties (Google AdMob en Unity Ads)", [
  "De game heeft alleen beloningsadvertenties: een advertentie wordt alleen getoond wanneer je op een knop tikt om er een te bekijken voor een beloning. Is er geen advertentie beschikbaar, dan worden de advertentieknoppen helemaal niet getoond. Advertenties worden beheerd door Google AdMob; sommige advertenties kunnen via AdMob-bemiddeling door Unity Ads worden getoond.",
  "Om advertenties te tonen en te meten en om fraude te voorkomen, kunnen Google (en Unity wanneer die de advertentie levert) het volgende verwerken: de advertentie-ID van je apparaat (zie hieronder), IP-adres en de daaruit afgeleide ruwe locatie, informatie over apparaat en besturingssysteem, interacties met advertenties en technische diagnostiek van de advertentie-SDK. Elk bedrijf verwerkt dit volgens zijn eigen beleid.",
  ["<strong>Toestemmingsformulier:</strong> waar toestemming vereist is (bijvoorbeeld in de Europese Economische Ruimte, het Verenigd Koninkrijk en Zwitserland), wordt vóór advertenties het toestemmingsformulier van Google getoond. Je keuze bepaalt of advertenties gepersonaliseerd mogen zijn, en geldt ook voor Unity Ads en Firebase. Je kunt die op elk moment wijzigen in de game onder {S} › {P} › {A}.",
   "<strong>iOS:</strong> de game vraagt toestemming via het App Tracking Transparency-verzoek van Apple. Als je weigert, verschijnen er nog steeds advertenties, wordt je advertentie-ID (IDFA) niet gedeeld en word je niet app-overschrijdend gevolgd.",
   "<strong>Android:</strong> Android heeft geen trackingverzoek. De game gebruikt de Android-advertentie-ID (AD_ID-toestemming). Je kunt die resetten of verwijderen in de Android-instellingen (zie “Jouw keuzes”); zodra hij is verwijderd, ontvangen apps geen advertentie-ID."],
  "Zie je een ongepaste advertentie, tik dan in de game op {S} › {D} › {R}. De e-mail die dan opent bevat de appversie, het besturingssysteem, het apparaatmodel, de advertentie-eenheid en de respons-ID en het tijdstip van de laatste advertentie; we gebruiken die alleen om de advertentie bij Google te melden en te blokkeren.",
 ]),
 ("Aankopen", [
  "De game verkoopt optionele edelsteenpakketten, eenmalige pakketten en het abonnement {C}. Betalingen worden door de winkel afgehandeld; je kaartgegevens bereiken ons of RevenueCat nooit.",
  ["<strong>iOS:</strong> aankopen lopen via de App Store van Apple.",
   "<strong>Android:</strong> wanneer aankopen op Android zijn ingeschakeld, lopen ze via Google Play Billing."],
  "Om aankopen te verifiëren en te leveren wat je hebt gekocht, verwerkt RevenueCat: een willekeurig gegenereerde anonieme gebruikers-ID, aankoop- en transactiegegevens (product, prijs, valuta, datum, transactie-ID van de winkel), apparaat- en appinformatie en IP-adres. Dit wordt niet aan je naam gekoppeld. Om aankopen op een nieuw apparaat terug te krijgen, tik je op {K} › {G} met hetzelfde Apple-ID of Google-account.",
 ]),
 ("Gebruiksstatistieken (Google Firebase Analytics)", [
  "Om de game te verbeteren meten we hoe hij wordt gespeeld. Firebase Analytics ontvangt: gebeurtenissen in de game (tutorial, start en einde van opdrachten, sterren, bedrijfsniveau, voltooide regio’s en bijklussen, besteding van edelstenen, openen van kisten en winkel, gestarte, voltooide of mislukte aankopen met product en prijs, beloningsadvertenties en advertentie-inkomsten, stappen van het laden van advertenties om advertentieproblemen op te sporen, het antwoord op de meldingstoestemming en openingen vanuit meldingen, delen en duels, het openen van schermen zoals het album, de statistieken en het jaaroverzicht), eenvoudige eigenschappen (voortgangsband, bedrijfsniveau, of je een aankoop hebt gedaan, taal van de game) en wat Firebase automatisch verzamelt: een willekeurige app-instantie-ID, apparaatmodel, besturingssysteem, taal, land afgeleid van het IP-adres, appversie en sessie-informatie.",
  "Firebase kan ook de advertentie-ID lezen: op <strong>iOS</strong> alleen als je tracking hebt toegestaan; op <strong>Android</strong> tenzij je je advertentie-ID hebt verwijderd. Op <strong>Android</strong> kan Firebase ook lezen waar de game vandaan is geïnstalleerd (Google Play-installatieverwijzer).",
  "Je bedrijfsnaam en alles wat je typt worden nooit verzonden. We gebruiken deze gegevens alleen in geaggregeerde vorm en niet om jou te identificeren. Je keuze in het toestemmingsformulier geldt ook voor Firebase.",
 ]),
 ("Ranglijsten en prestaties", [
  ["<strong>iOS – Game Center:</strong> als je bent aangemeld bij Game Center, worden je scores (bedrijfs-XP, totaal aantal sterren, wekelijks evenement) en prestaties naar Apple gestuurd, en zijn je Game Center-naam en scores zichtbaar voor andere spelers. Het privacybeleid van Apple is van toepassing. Als je niet bent aangemeld, werkt de game hetzelfde, maar zonder ranglijsten.",
   "<strong>Android – Google Play Games:</strong> wanneer Google Play Games op Android is ingeschakeld, worden dezelfde scores en prestaties naar Google Play Games Services gestuurd, en zijn de naam van je Play Games-profiel en je scores zichtbaar voor andere spelers. Het privacybeleid van Google is van toepassing."],
 ]),
 ("Meldingen", [
  "Als je dat toestaat, plant de game lokale herinneringen op je apparaat (kist klaar, speciale dag gestart, dagelijkse beloning, energie vol, en één herinnering na 3 dagen afwezigheid). De toestemming wordt één keer gevraagd, na je eerste levering. Herinneringen worden op het apparaat aangemaakt; er wordt geen server gebruikt en er wordt niets verzonden.",
 ]),
 ("Widgets en andere apparaatfuncties", [
  "De widget op het beginscherm toont je bedrijfsnaam, reeks, status van de dagelijkse beloning, de wekelijkse opdracht en taken. De gegevens ervan worden alleen op je apparaat geschreven.",
  ["<strong>iOS:</strong> er zijn ook widgets voor het beginscherm en het toegangsscherm, een Live Activity / Dynamic Island, Siri en Opdrachten, het Bedieningspaneel en een Apple Watch-app. De Watch ontvangt hetzelfde overzicht rechtstreeks van je iPhone. Op iOS 26-apparaten met Apple Intelligence wordt de brief van de klant geschreven door het model op het apparaat; er wordt niets verzonden.",
   "<strong>Android:</strong> een widget voor het beginscherm en app-snelkoppelingen (druk lang op het pictogram)."],
  "Geen van deze functies stuurt gegevens naar ons.",
 ]),
 ("Delen, duels en SharePlay", [
  "Als je een stadsfoto of je jaaroverzicht deelt, geeft de game de afbeelding en de tekst door aan het deelmenu van je apparaat; jij kiest waar het naartoe gaat.",
  "Een duellink bevat de opdracht, je wedstrijdscore, je sterren en je bedrijfsnaam; iedereen naar wie je de link stuurt, kan dit zien. De link opent een pagina op brick-bloom.github.io (GitHub Pages) die hem alleen doorgeeft aan de game en niets opslaat. GitHub kan technische toegangsgegevens zoals het IP-adres loggen volgens zijn eigen beleid.",
  "<strong>Alleen iOS – SharePlay:</strong> tijdens “Samen bouwen” in een FaceTime-gesprek worden je bedrijfsnaam en bouwvoortgang via Apple SharePlay gedeeld met de mensen in het gesprek.",
 ]),
 ("Kinderen", [
  "De game is niet gericht op kinderen en verzamelt niet bewust persoonsgegevens van kinderen. De inhoud is geschikt voor iedereen (App Store 4+). Denk je dat een kind ons persoonsgegevens heeft gegeven, schrijf dan naar {m}.",
 ]),
 ("Bewaartermijn", [
  ["<strong>Voortgang op je apparaat:</strong> tot je de game verwijdert.",
   "<strong>iCloud-kopie / Google-back-up:</strong> tot je die verwijdert, volgens de regels van Apple of Google.",
   "<strong>Firebase Analytics:</strong> gegevens op gebeurtenisniveau worden bewaard gedurende de bewaartermijn van Google Analytics (standaard 2 maanden) en daarna verwijderd; geaggregeerde rapporten bevatten geen identificatoren.",
   "<strong>AdMob en Unity Ads:</strong> volgens de eigen bewaarregels van elk bedrijf (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> de anonieme gebruikers-ID en aankoopgegevens worden bewaard om aankopen te verifiëren, gemiste leveringen alsnog uit te voeren en terugbetalingen af te handelen, zolang de game beschikbaar is of tot je ons vraagt ze te verwijderen; boekhoud- en belastingwetgeving kan vereisen dat sommige transactiegegevens langer worden bewaard.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> betalingsgegevens en scores worden bewaard volgens het beleid van Apple en Google; wij kunnen ze niet verwijderen."],
 ]),
 ("Verzoeken tot verwijdering", [
  "Omdat er geen account is, hebben we geen gegevens onder jouw naam. Om je aankoopgegevens bij RevenueCat te laten verwijderen, mail je {m} met je ordernummer: op <strong>iOS</strong> de Order-ID uit de bonmail van Apple; op <strong>Android</strong> het ordernummer dat met GPA. begint uit de bonmail van Google Play. Binnen 30 dagen verwijderen we het RevenueCat-klantrecord en bevestigen we dat per e-mail. Zodra het is verwijderd, kunnen eerdere aankopen niet meer opnieuw worden geverifieerd; items die al zijn geleverd blijven ongemoeid.",
  "Firebase- en advertentiegegevens zijn niet aan je naam gekoppeld, dus we kunnen ze niet op naam vinden. Door je advertentie-ID te resetten of te verwijderen verbreek je de koppeling met eerdere advertentiegegevens; je kunt ook de tools van Google gebruiken of ons schrijven.",
 ]),
 ("Jouw keuzes", [
  "In de game: advertentietoestemming {S} › {P} › {A} (getoond waar toestemming vereist is); een advertentie melden {S} › {D} › {R}; aankopen herstellen {K} › {G}.",
  ["<strong>iOS:</strong> tracking: iPhone-instellingen › Privacy en beveiliging › Tracking; meldingen: Instellingen › Meldingen › Brickwright; iCloud-kopie: Instellingen › [je naam] › iCloud; Game Center: Instellingen › Game Center; abonnementen: Instellingen › [je naam] › Abonnementen.",
   "<strong>Android:</strong> advertentie-ID: Instellingen › Google › Advertenties (op sommige apparaten Instellingen › Privacy › Advertenties), waar je hem kunt resetten of verwijderen; meldingen: Instellingen › Apps › Brickwright › Meldingen; back-up: Instellingen › Google › Back-up (op sommige apparaten Instellingen › Systeem › Back-up); abonnementen: Google Play › profiel › Betalingen en abonnementen › Abonnementen; Play Games: instellingen van Google Play Games."],
  "De namen van menu’s kunnen per apparaat en systeemversie licht verschillen.",
 ]),
 ("Internationale doorgifte", [
  "Aanbieders (Google, Unity, RevenueCat, Apple) kunnen namens ons gegevens verwerken als dienstverleners, onder hun eigen contracten en verwerkingsvoorwaarden, buiten je land (ook in de Verenigde Staten), met waarborgen zoals standaardcontractbepalingen (AVG) en artikel 9 van de Turkse KVKK. We sturen deze diensten niet meer gegevens dan de game nodig heeft.",
 ]),
 ("Jouw rechten", [
  "Onder de AVG (EU/EER, VK) heb je recht op inzage, rectificatie, wissing, beperking, overdraagbaarheid, bezwaar en intrekking van toestemming, en kun je klagen bij je gegevensbeschermingsautoriteit. Gebruikers in Turkije hebben de rechten uit artikel 11 van de KVKK. Schrijf naar {m}; voor gegevens bij aanbieders sturen we je verzoek door of vertellen we je hoe je hen kunt bereiken.",
 ]),
 ("App stores en game-engine", [
  "Apple en Google kunnen gegevens verwerken volgens hun eigen beleid wanneer je de game downloadt. De game is gemaakt met de Unity-engine; de eigen analysediensten van Unity staan uit.",
 ]),
 ("Wijzigingen", [
  "Als de gegevens die we verzamelen of de diensten die we gebruiken veranderen, werken we deze pagina bij en vragen we eerst om de vereiste toestemming.",
 ]),
 ("Privacybeleid van derden", [LINKS]),
])

T["pl"] = ("Polityka prywatności", "Ostatnia aktualizacja: 16 grudnia 2026", [
 ("Kim jesteśmy i czego dotyczy ta polityka", [
  "Polityka dotyczy gry mobilnej <strong>Brickwright</strong> (po turecku USTA: Şehir Kur) na iPhone’a i iPada (App Store) oraz na Androida (Google Play). Grę wydaje jako Brick Bloom indywidualny deweloper, który jest administratorem danych. Kontakt: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Tam, gdzie obie platformy działają inaczej, zaznaczamy to oznaczeniami <strong>iOS</strong> i <strong>Android</strong>. Niektóre funkcje na Androidzie są włączane dopiero po przygotowaniu wersji na Androida; w ich przypadku piszemy „gdy ta funkcja jest włączona na Androidzie”.",
 ]),
 ("W skrócie", [
  "Nie ma konta ani rejestracji. Nigdy nie prosimy o imię, adres e-mail ani numer telefonu, a nie prowadzimy własnych serwerów, więc nie widzimy Twojego zapisu gry. Gra korzysta z następujących usług, opisanych poniżej: Google Firebase Analytics (statystyki użytkowania), Google AdMob z Unity Ads przez mediację (opcjonalne reklamy z nagrodą), RevenueCat z App Store lub Google Play (zakupy), Apple Game Center lub Google Play Games (tabele wyników i osiągnięcia) oraz iCloud lub kopia zapasowa Androida (kopia Twojego zapisu). Nie sprzedajemy danych i nie używamy ich do Twojej identyfikacji.",
 ]),
 ("Dane na urządzeniu i kopie zapasowe", [
  "Twoje postępy, monety, klejnoty, ustawienia i wpisana przez Ciebie nazwa firmy są przechowywane w pliku zapisu na urządzeniu.",
  ["<strong>iOS:</strong> jeśli iCloud jest włączony, kopia zapisu jest przechowywana na Twoim własnym koncie iCloud (magazyn klucz-wartość iCloud), dzięki czemu możesz kontynuować grę na nowym urządzeniu lub po ponownej instalacji. Tę kopię przechowuje Apple; my jej nie widzimy.",
   "<strong>Android:</strong> gra zezwala na automatyczną kopię zapasową Androida. Jeśli kopia zapasowa jest włączona, Android może zapisywać pliki gry, w tym zapis, na Twoim koncie Google i przywracać je po ponownej instalacji. Kopię przechowuje Google; my jej nie widzimy."],
  "Usunięcie gry usuwa zapis z urządzenia. Kopia w iCloud lub w kopii zapasowej Google pozostaje, dopóki jej tam nie usuniesz (zobacz „Twoje wybory”).",
 ]),
 ("Reklamy (Google AdMob i Unity Ads)", [
  "W grze są wyłącznie reklamy z nagrodą: reklama jest wyświetlana tylko wtedy, gdy stukniesz przycisk, aby obejrzeć ją dla nagrody. Jeśli żadna reklama nie jest dostępna, przyciski reklam nie są w ogóle wyświetlane. Reklamami zarządza Google AdMob; niektóre reklamy mogą być dostarczane przez Unity Ads za pośrednictwem mediacji AdMob.",
  "Aby wyświetlać i mierzyć reklamy oraz zapobiegać nadużyciom, Google (a także Unity, gdy dostarcza reklamę) może przetwarzać: identyfikator reklamowy urządzenia (zob. niżej), adres IP i przybliżoną lokalizację z niego wyprowadzoną, informacje o urządzeniu i systemie operacyjnym, interakcje z reklamami oraz diagnostykę techniczną z SDK reklam. Każda firma przetwarza te dane zgodnie z własną polityką.",
  ["<strong>Formularz zgody:</strong> tam, gdzie wymagana jest zgoda (np. w Europejskim Obszarze Gospodarczym, Wielkiej Brytanii i Szwajcarii), przed reklamami wyświetlany jest formularz zgody Google. Twój wybór decyduje, czy reklamy mogą być spersonalizowane, i dotyczy także Unity Ads oraz Firebase. Możesz go zmienić w dowolnej chwili w grze w {S} › {P} › {A}.",
   "<strong>iOS:</strong> gra prosi o zgodę za pomocą okna App Tracking Transparency firmy Apple. Jeśli odmówisz, reklamy nadal się pojawiają, Twój identyfikator reklamowy (IDFA) nie jest udostępniany, a Twoja aktywność nie jest śledzona między aplikacjami.",
   "<strong>Android:</strong> Android nie ma okna śledzenia. Gra używa reklamowego identyfikatora Androida (uprawnienie AD_ID). Możesz go zresetować lub usunąć w ustawieniach Androida (zob. „Twoje wybory”); po jego usunięciu aplikacje nie otrzymują identyfikatora reklamowego."],
  "Jeśli zobaczysz nieodpowiednią reklamę, stuknij w grze {S} › {D} › {R}. Otwarta wiadomość e-mail zawiera wersję aplikacji, system operacyjny, model urządzenia, jednostkę reklamową oraz identyfikator odpowiedzi i czas ostatniej reklamy; używamy ich wyłącznie do zgłoszenia i zablokowania reklamy w Google.",
 ]),
 ("Zakupy", [
  "W grze można kupić opcjonalne pakiety klejnotów, pakiety jednorazowe i subskrypcję {C}. Płatności obsługuje sklep; dane Twojej karty nigdy nie trafiają do nas ani do RevenueCat.",
  ["<strong>iOS:</strong> zakupy odbywają się przez App Store firmy Apple.",
   "<strong>Android:</strong> gdy zakupy są włączone na Androidzie, odbywają się przez Google Play Billing."],
  "Aby zweryfikować zakupy i dostarczyć to, co kupiono, RevenueCat przetwarza: losowo wygenerowany anonimowy identyfikator użytkownika, zapisy zakupów i transakcji (produkt, cena, waluta, data, identyfikator transakcji w sklepie), informacje o urządzeniu i aplikacji oraz adres IP. Nie jest to powiązane z Twoim imieniem i nazwiskiem. Aby odzyskać zakupy na nowym urządzeniu, stuknij {K} › {G} i zaloguj się tym samym Apple ID lub kontem Google.",
 ]),
 ("Statystyki użytkowania (Google Firebase Analytics)", [
  "Aby ulepszać grę, mierzymy, jak się w nią gra. Firebase Analytics otrzymuje: zdarzenia w grze (samouczek, rozpoczęcie i zakończenie zleceń, gwiazdki, poziom firmy, ukończone regiony i zlecenia dodatkowe, wydawanie klejnotów, otwieranie skrzyń i sklepu, rozpoczęte, ukończone lub nieudane zakupy wraz z produktem i ceną, reklamy z nagrodą i przychód z reklam, etapy ładowania reklam służące do wykrywania problemów z reklamami, odpowiedź na prośbę o zgodę na powiadomienia i otwarcia z powiadomień, udostępnienia i pojedynki, otwieranie ekranów takich jak album, statystyki i podsumowanie roku), proste właściwości (przedział postępu, poziom firmy, czy dokonano zakupu, język gry) oraz to, co Firebase zbiera automatycznie: losowy identyfikator instancji aplikacji, model urządzenia, system operacyjny, język, kraj wyprowadzony z adresu IP, wersję aplikacji i informacje o sesji.",
  "Firebase może też odczytywać identyfikator reklamowy: na <strong>iOS</strong> tylko jeśli zezwolisz na śledzenie; na <strong>Androidzie</strong> o ile Twój identyfikator reklamowy nie został usunięty. Na <strong>Androidzie</strong> Firebase może też odczytywać, skąd zainstalowano grę (Google Play install referrer).",
  "Nazwa Twojej firmy i wszystko, co wpiszesz, nigdy nie są wysyłane. Używamy tych danych wyłącznie zbiorczo, a nie do Twojej identyfikacji. Twój wybór w formularzu zgody dotyczy także Firebase.",
 ]),
 ("Tabele wyników i osiągnięcia", [
  ["<strong>iOS – Game Center:</strong> jeśli masz zalogowane konto Game Center, Twoje wyniki (XP firmy, łączna liczba gwiazdek, wydarzenie tygodniowe) i osiągnięcia są wysyłane do Apple, a Twoja nazwa w Game Center i wyniki są widoczne dla innych graczy. Obowiązuje polityka prywatności Apple. Jeśli konto nie jest zalogowane, gra działa tak samo, tylko bez tabel wyników.",
   "<strong>Android – Google Play Games:</strong> gdy Google Play Games jest włączone na Androidzie, te same wyniki i osiągnięcia są wysyłane do Google Play Games Services, a nazwa Twojego profilu Play Games i wyniki są widoczne dla innych graczy. Obowiązuje polityka prywatności Google."],
 ]),
 ("Powiadomienia", [
  "Jeśli na to zezwolisz, gra planuje lokalne przypomnienia na Twoim urządzeniu (skrzynia gotowa, rozpoczął się dzień specjalny, nagroda dzienna, pełna energia oraz jedno przypomnienie po 3 dniach nieobecności). O zgodę pytamy raz, po Twojej pierwszej dostawie. Przypomnienia powstają na urządzeniu; nie używamy serwera i nic nie jest wysyłane.",
 ]),
 ("Widżety i inne funkcje urządzenia", [
  "Widżet na ekranie głównym pokazuje nazwę Twojej firmy, serię dni, stan nagrody dziennej, zlecenie tygodnia i zadania. Jego dane są zapisywane tylko na Twoim urządzeniu.",
  ["<strong>iOS:</strong> dostępne są też widżety na ekranie początkowym i ekranie blokady, Live Activity / Dynamic Island, Siri i Skróty, Centrum sterowania oraz aplikacja na Apple Watch. Watch otrzymuje to samo podsumowanie bezpośrednio z Twojego iPhone’a. Na urządzeniach z iOS 26 i Apple Intelligence list klienta pisze model działający na urządzeniu; nic nie jest wysyłane.",
   "<strong>Android:</strong> widżet na ekranie głównym i skróty aplikacji (przytrzymaj ikonę)."],
  "Żadna z tych funkcji nie wysyła do nas danych.",
 ]),
 ("Udostępnianie, pojedynki i SharePlay", [
  "Gdy udostępniasz zdjęcie miasta lub podsumowanie roku, gra przekazuje obraz i tekst do arkusza udostępniania na Twoim urządzeniu; to Ty wybierasz, dokąd trafią.",
  "Link do pojedynku zawiera zlecenie, Twój wynik w rozgrywce, Twoje gwiazdki i nazwę Twojej firmy; każdy, komu go wyślesz, może to zobaczyć. Link otwiera stronę na brick-bloom.github.io (GitHub Pages), która tylko przekazuje go do gry i niczego nie zapisuje. GitHub może rejestrować techniczne dane dostępu, takie jak adres IP, zgodnie z własną polityką.",
  "<strong>Tylko iOS – SharePlay:</strong> podczas „Budowania razem” w rozmowie FaceTime nazwa Twojej firmy i postęp budowy są udostępniane osobom w rozmowie za pomocą Apple SharePlay.",
 ]),
 ("Dzieci", [
  "Gra nie jest skierowana do dzieci i nie zbiera świadomie danych osobowych od dzieci. Jej treść jest odpowiednia dla wszystkich (App Store 4+). Jeśli uważasz, że dziecko przekazało nam dane osobowe, napisz na {m}.",
 ]),
 ("Przechowywanie", [
  ["<strong>Zapis na urządzeniu:</strong> do czasu usunięcia gry.",
   "<strong>Kopia w iCloud / kopia zapasowa Google:</strong> do czasu jej usunięcia, według zasad Apple lub Google.",
   "<strong>Firebase Analytics:</strong> dane na poziomie zdarzeń są przechowywane przez okres retencji Google Analytics (domyślnie 2 miesiące), a następnie usuwane; raporty zbiorcze nie zawierają identyfikatorów.",
   "<strong>AdMob i Unity Ads:</strong> według własnych zasad przechowywania każdej firmy (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> anonimowy identyfikator użytkownika i zapisy zakupów są przechowywane, aby weryfikować zakupy, dokończyć pominięte dostawy i obsługiwać zwroty, tak długo, jak gra jest dostępna, lub do czasu, gdy poprosisz nas o ich usunięcie; przepisy rachunkowe i podatkowe mogą wymagać dłuższego przechowywania niektórych zapisów transakcji.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> zapisy płatności i wyniki są przechowywane zgodnie z politykami Apple i Google; nie możemy ich usunąć."],
 ]),
 ("Prośby o usunięcie", [
  "Ponieważ nie ma konta, nie przechowujemy żadnych danych pod Twoim nazwiskiem. Aby usunąć zapisy zakupów w RevenueCat, napisz na {m} i podaj numer zamówienia: na <strong>iOS</strong> jest to Order ID z wiadomości e-mail z potwierdzeniem od Apple; na <strong>Androidzie</strong> numer zamówienia zaczynający się od GPA. z wiadomości e-mail z potwierdzeniem od Google Play. W ciągu 30 dni usuniemy rekord klienta w RevenueCat i potwierdzimy to e-mailem. Po usunięciu wcześniejszych zakupów nie będzie można ponownie zweryfikować; już dostarczone przedmioty nie ulegną zmianie.",
  "Dane Firebase i reklamowe nie są powiązane z Twoim imieniem i nazwiskiem, więc nie możemy ich znaleźć po nazwisku. Zresetowanie lub usunięcie identyfikatora reklamowego przerywa powiązanie z wcześniejszymi danymi reklamowymi; możesz też skorzystać z narzędzi Google lub napisać do nas.",
 ]),
 ("Twoje wybory", [
  "W grze: zgoda na reklamy {S} › {P} › {A} (wyświetlana tam, gdzie wymagana jest zgoda); zgłoszenie reklamy {S} › {D} › {R}; przywrócenie zakupów {K} › {G}.",
  ["<strong>iOS:</strong> śledzenie: Ustawienia iPhone’a › Prywatność i ochrona › Śledzenie; powiadomienia: Ustawienia › Powiadomienia › Brickwright; kopia w iCloud: Ustawienia › [Twoje imię i nazwisko] › iCloud; Game Center: Ustawienia › Game Center; subskrypcje: Ustawienia › [Twoje imię i nazwisko] › Subskrypcje.",
   "<strong>Android:</strong> identyfikator reklamowy: Ustawienia › Google › Reklamy (na niektórych urządzeniach Ustawienia › Prywatność › Reklamy), gdzie możesz go zresetować lub usunąć; powiadomienia: Ustawienia › Aplikacje › Brickwright › Powiadomienia; kopia zapasowa: Ustawienia › Google › Kopia zapasowa (na niektórych urządzeniach Ustawienia › System › Kopia zapasowa); subskrypcje: Google Play › profil › Płatności i subskrypcje › Subskrypcje; Play Games: ustawienia Google Play Games."],
  "Nazwy menu mogą się nieznacznie różnić w zależności od urządzenia i wersji systemu.",
 ]),
 ("Przekazywanie za granicę", [
  "Dostawcy (Google, Unity, RevenueCat, Apple) mogą przetwarzać dane w naszym imieniu jako usługodawcy, na podstawie własnych umów i warunków przetwarzania danych, poza Twoim krajem (także w USA), z zabezpieczeniami takimi jak standardowe klauzule umowne (RODO) i art. 9 tureckiej KVKK. Wysyłamy tym usługom nie więcej danych, niż potrzebuje gra.",
 ]),
 ("Twoje prawa", [
  "Na podstawie RODO (UE/EOG, Wielka Brytania) masz prawo dostępu, sprostowania, usunięcia, ograniczenia, przenoszenia, sprzeciwu i wycofania zgody oraz możesz złożyć skargę do organu ochrony danych. Użytkownicy w Turcji mają prawa z art. 11 KVKK. Napisz na {m}; w sprawie danych u dostawców przekażemy Twoją prośbę dalej lub wskażemy, jak się z nimi skontaktować.",
 ]),
 ("Sklepy z aplikacjami i silnik gry", [
  "Apple i Google mogą przetwarzać dane zgodnie z własnymi politykami, gdy pobierasz grę. Gra powstała w silniku Unity; własne usługi analityczne Unity są wyłączone.",
 ]),
 ("Zmiany", [
  "Jeśli zmienią się zbierane przez nas dane lub usługi, z których korzystamy, zaktualizujemy tę stronę i najpierw poprosimy o wymaganą zgodę.",
 ]),
 ("Polityki prywatności stron trzecich", [LINKS]),
])

T["ru"] = ("Политика конфиденциальности", "Последнее обновление: 16 декабря 2026 г.", [
 ("Кто мы и на что распространяется эта политика", [
  "Эта политика относится к мобильной игре <strong>Brickwright</strong> (на турецком — USTA: Şehir Kur) на iPhone и iPad (App Store) и на Android (Google Play). Игру под именем Brick Bloom издаёт независимый разработчик; он является оператором данных. Контакты: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Там, где две платформы работают по-разному, мы указываем это пометками <strong>iOS</strong> и <strong>Android</strong>. Некоторые функции Android включаются только после того, как версия для Android для них настроена; в таких случаях мы пишем «когда эта функция включена на Android».",
 ]),
 ("Коротко", [
  "Аккаунта и регистрации нет. Мы никогда не спрашиваем ваше имя, адрес электронной почты или номер телефона, а собственных серверов у нас нет, поэтому мы не видим ваше сохранение. Игра использует следующие сервисы, каждый из которых описан ниже: Google Firebase Analytics (статистика использования), Google AdMob с Unity Ads через медиацию (необязательная реклама за награду), RevenueCat с App Store или Google Play (покупки), Apple Game Center или Google Play Games (таблицы лидеров и достижения) и iCloud или резервное копирование Android (копия вашего сохранения). Мы не продаём данные и не используем их, чтобы вас идентифицировать.",
 ]),
 ("Данные на устройстве и резервные копии", [
  "Ваш прогресс, монеты, самоцветы, настройки и введённое вами название компании хранятся в файле сохранения на вашем устройстве.",
  ["<strong>iOS:</strong> если iCloud включён, копия сохранения хранится в вашей собственной учётной записи iCloud (хранилище «ключ — значение» iCloud), чтобы вы могли продолжить на новом устройстве или после переустановки. Эту копию хранит Apple; мы её не видим.",
   "<strong>Android:</strong> игра разрешает автоматическое резервное копирование Android. Если резервное копирование включено, Android может сохранять файлы игры, включая сохранение, в ваш аккаунт Google и восстанавливать их при переустановке. Резервную копию хранит Google; мы её не видим."],
  "Удаление игры удаляет сохранение с устройства. Копия в iCloud или в резервной копии Google остаётся, пока вы не удалите её там (см. «Ваш выбор»).",
 ]),
 ("Реклама (Google AdMob и Unity Ads)", [
  "В игре есть только реклама за награду: объявление показывается лишь тогда, когда вы нажимаете кнопку, чтобы посмотреть его ради награды. Если рекламы нет, кнопки рекламы не показываются вообще. Рекламой управляет Google AdMob; часть объявлений может показывать Unity Ads через медиацию AdMob.",
  "Чтобы показывать и измерять рекламу и предотвращать мошенничество, Google (и Unity, когда она показывает объявление) может обрабатывать: рекламный идентификатор вашего устройства (см. ниже), IP-адрес и определяемое по нему примерное местоположение, сведения об устройстве и операционной системе, взаимодействие с рекламой и технические диагностические данные рекламного SDK. Каждая компания обрабатывает эти данные по своей собственной политике.",
  ["<strong>Форма согласия:</strong> там, где требуется согласие (например, в Европейской экономической зоне, Великобритании и Швейцарии), перед рекламой показывается форма согласия Google. Ваш выбор определяет, может ли реклама быть персонализированной, и действует также для Unity Ads и Firebase. Изменить его можно в любой момент в игре: {S} › {P} › {A}.",
   "<strong>iOS:</strong> игра запрашивает разрешение через запрос Apple App Tracking Transparency. Если вы откажетесь, реклама всё равно будет показываться, ваш рекламный идентификатор (IDFA) не передаётся, а ваши действия не отслеживаются между приложениями.",
   "<strong>Android:</strong> в Android нет запроса на отслеживание. Игра использует рекламный идентификатор Android (разрешение AD_ID). Вы можете сбросить или удалить его в настройках Android (см. «Ваш выбор»); после удаления приложения не получают рекламный идентификатор."],
  "Если вы увидели неуместную рекламу, нажмите в игре {S} › {D} › {R}. В открывшемся письме указаны версия приложения, операционная система, модель устройства, рекламный блок, а также идентификатор ответа и время последнего объявления; мы используем их только для того, чтобы сообщить о рекламе в Google и заблокировать её.",
 ]),
 ("Покупки", [
  "В игре продаются необязательные наборы самоцветов, разовые наборы и подписка {C}. Платежи обрабатывает магазин; данные вашей карты никогда не попадают ни к нам, ни в RevenueCat.",
  ["<strong>iOS:</strong> покупки проходят через App Store от Apple.",
   "<strong>Android:</strong> когда покупки включены на Android, они проходят через Google Play Billing."],
  "Чтобы проверять покупки и выдавать купленное, RevenueCat обрабатывает: случайно сгенерированный анонимный идентификатор пользователя, записи о покупках и транзакциях (товар, цена, валюта, дата, идентификатор транзакции в магазине), сведения об устройстве и приложении, а также IP-адрес. Это не связывается с вашим именем. Чтобы вернуть покупки на новом устройстве, нажмите {K} › {G} с тем же Apple ID или аккаунтом Google.",
 ]),
 ("Статистика использования (Google Firebase Analytics)", [
  "Чтобы улучшать игру, мы измеряем, как в неё играют. Firebase Analytics получает: игровые события (обучение, начало и завершение заказов, звёзды, уровень компании, пройденные регионы и подработки, траты самоцветов, открытие сундуков и магазина, начатые, завершённые или неудавшиеся покупки с указанием товара и цены, реклама за награду и доход от рекламы, этапы загрузки рекламы, по которым выявляются проблемы с рекламой, ответ на запрос разрешения на уведомления и открытия из уведомлений, отправки и дуэли, открытие экранов, таких как альбом, статистика и итоги года), простые свойства (диапазон прогресса, уровень компании, совершали ли вы покупку, язык игры) и то, что Firebase собирает автоматически: случайный идентификатор экземпляра приложения, модель устройства, операционную систему, язык, страну, определённую по IP-адресу, версию приложения и сведения о сеансах.",
  "Firebase может также считывать рекламный идентификатор: на <strong>iOS</strong> — только если вы разрешили отслеживание; на <strong>Android</strong> — если вы не удалили рекламный идентификатор. На <strong>Android</strong> Firebase может также считывать, откуда была установлена игра (Google Play install referrer).",
  "Название вашей компании и всё, что вы вводите, никогда не отправляется. Мы используем эти данные только в обобщённом виде и не для того, чтобы вас идентифицировать. Ваш выбор в форме согласия действует и для Firebase.",
 ]),
 ("Таблицы лидеров и достижения", [
  ["<strong>iOS — Game Center:</strong> если вы вошли в Game Center, ваши результаты (опыт компании, общее число звёзд, еженедельное событие) и достижения отправляются в Apple, а ваше имя в Game Center и результаты видны другим игрокам. Действует политика конфиденциальности Apple. Если вход не выполнен, игра работает так же, только без таблиц лидеров.",
   "<strong>Android — Google Play Games:</strong> когда Google Play Games включены на Android, те же результаты и достижения отправляются в Google Play Games Services, а имя вашего профиля Play Games и результаты видны другим игрокам. Действует политика конфиденциальности Google."],
 ]),
 ("Уведомления", [
  "Если вы разрешите, игра планирует локальные напоминания на вашем устройстве (сундук готов, начался особый день, ежедневная награда, энергия восстановлена и одно напоминание после 3 дней отсутствия). Разрешение запрашивается один раз, после вашей первой доставки. Напоминания создаются на устройстве; сервер не используется, и ничего не отправляется.",
 ]),
 ("Виджеты и другие функции устройства", [
  "Виджет на главном экране показывает название вашей компании, серию дней, состояние ежедневной награды, недельный заказ и задания. Его данные записываются только на ваше устройство.",
  ["<strong>iOS:</strong> есть также виджеты на экране «Домой» и на экране блокировки, Live Activity / Dynamic Island, Siri и «Команды», Пункт управления и приложение для Apple Watch. Watch получает ту же сводку напрямую с вашего iPhone. На устройствах с iOS 26 и Apple Intelligence письмо клиента пишет модель на устройстве; ничего не отправляется.",
   "<strong>Android:</strong> виджет на главном экране и ярлыки приложения (долгое нажатие на значок)."],
  "Ни одна из этих функций не отправляет нам данные.",
 ]),
 ("Отправка, дуэли и SharePlay", [
  "Когда вы делитесь фото города или итогами года, игра передаёт изображение и текст в меню «Поделиться» вашего устройства; куда это отправить, выбираете вы.",
  "Ссылка на дуэль содержит заказ, ваш результат матча, ваши звёзды и название вашей компании; всё это увидит каждый, кому вы её отправите. Ссылка открывает страницу на brick-bloom.github.io (GitHub Pages), которая только передаёт её игре и ничего не сохраняет. GitHub может фиксировать технические данные доступа, такие как IP-адрес, по своей собственной политике.",
  "<strong>Только iOS — SharePlay:</strong> во время «Строим вместе» в звонке FaceTime название вашей компании и ход строительства передаются участникам звонка через Apple SharePlay.",
 ]),
 ("Дети", [
  "Игра не предназначена для детей и сознательно не собирает персональные данные детей. Её содержание подходит всем (App Store 4+). Если вы считаете, что ребёнок передал нам персональные данные, напишите на {m}.",
 ]),
 ("Хранение", [
  ["<strong>Сохранение на устройстве:</strong> пока вы не удалите игру.",
   "<strong>Копия в iCloud / резервная копия Google:</strong> пока вы её не удалите, по правилам Apple или Google.",
   "<strong>Firebase Analytics:</strong> данные на уровне событий хранятся в течение срока хранения Google Analytics (по умолчанию 2 месяца), затем удаляются; сводные отчёты не содержат идентификаторов.",
   "<strong>AdMob и Unity Ads:</strong> по собственным правилам хранения каждой компании (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> анонимный идентификатор пользователя и записи о покупках хранятся, чтобы проверять покупки, повторно доставлять пропущенные покупки и обрабатывать возвраты, пока игра доступна или пока вы не попросите нас их удалить; бухгалтерское и налоговое законодательство может требовать хранить некоторые записи о транзакциях дольше.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> записи о платежах и результаты хранятся по политикам Apple и Google; мы не можем их удалить."],
 ]),
 ("Запросы на удаление", [
  "Поскольку аккаунта нет, у нас нет записей на ваше имя. Чтобы удалить записи о ваших покупках в RevenueCat, напишите на {m} и укажите номер заказа: на <strong>iOS</strong> — Order ID из письма-квитанции от Apple; на <strong>Android</strong> — номер заказа, начинающийся с GPA., из письма-квитанции Google Play. В течение 30 дней мы удалим запись клиента в RevenueCat и подтвердим это по электронной почте. После удаления прошлые покупки нельзя будет проверить повторно; уже выданные предметы это не затронет.",
  "Данные Firebase и рекламы не связаны с вашим именем, поэтому найти их по имени мы не можем. Сброс или удаление рекламного идентификатора разрывает связь с прежними рекламными данными; вы также можете воспользоваться инструментами Google или написать нам.",
 ]),
 ("Ваш выбор", [
  "В игре: согласие на рекламу {S} › {P} › {A} (показывается там, где требуется согласие); сообщить о рекламе {S} › {D} › {R}; восстановить покупки {K} › {G}.",
  ["<strong>iOS:</strong> отслеживание: Настройки iPhone › Конфиденциальность и безопасность › Трекинг; уведомления: Настройки › Уведомления › Brickwright; копия в iCloud: Настройки › [ваше имя] › iCloud; Game Center: Настройки › Game Center; подписки: Настройки › [ваше имя] › Подписки.",
   "<strong>Android:</strong> рекламный идентификатор: Настройки › Google › Реклама (на некоторых устройствах Настройки › Конфиденциальность › Реклама), где его можно сбросить или удалить; уведомления: Настройки › Приложения › Brickwright › Уведомления; резервная копия: Настройки › Google › Резервное копирование (на некоторых устройствах Настройки › Система › Резервное копирование); подписки: Google Play › профиль › Платежи и подписки › Подписки; Play Games: настройки Google Play Games."],
  "Названия меню могут немного отличаться в зависимости от устройства и версии системы.",
 ]),
 ("Международная передача", [
  "Поставщики (Google, Unity, RevenueCat, Apple) могут обрабатывать данные от нашего имени как поставщики услуг, по собственным договорам и условиям обработки данных, за пределами вашей страны (в том числе в США), с гарантиями, такими как стандартные договорные условия (GDPR) и статья 9 турецкого закона KVKK. Мы передаём этим сервисам не больше данных, чем нужно игре.",
 ]),
 ("Ваши права", [
  "По GDPR (ЕС/ЕЭЗ, Великобритания) вы вправе получать доступ, исправлять, удалять, ограничивать обработку, переносить данные, возражать и отзывать согласие, а также подать жалобу в орган по защите данных. Пользователи в Турции имеют права по статье 11 KVKK. Пишите на {m}; по данным, которые находятся у поставщиков, мы перешлём ваш запрос или подскажем, как с ними связаться.",
 ]),
 ("Магазины приложений и игровой движок", [
  "Apple и Google могут обрабатывать данные по своим собственным политикам, когда вы скачиваете игру. Игра сделана на движке Unity; собственные аналитические сервисы Unity отключены.",
 ]),
 ("Изменения", [
  "Если изменятся собираемые нами данные или используемые нами сервисы, мы обновим эту страницу и сначала запросим необходимое разрешение.",
 ]),
 ("Политики конфиденциальности третьих сторон", [LINKS]),
])

T["id"] = ("Kebijakan Privasi", "Terakhir diperbarui: 16 Desember 2026", [
 ("Siapa kami dan apa yang dicakup", [
  "Kebijakan ini berlaku untuk game seluler <strong>Brickwright</strong> (dalam bahasa Turki: USTA: Şehir Kur) di iPhone dan iPad (App Store) serta di Android (Google Play). Game ini diterbitkan sebagai Brick Bloom oleh pengembang individu yang menjadi pengendali data. Kontak: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Jika kedua platform bekerja secara berbeda, kami menyebutkannya dengan <strong>iOS</strong> dan <strong>Android</strong>. Beberapa fitur Android baru diaktifkan setelah versi Android disiapkan untuknya; untuk fitur itu kami menulis “saat fitur ini diaktifkan di Android”.",
 ]),
 ("Singkatnya", [
  "Tidak ada akun dan tidak ada pendaftaran. Kami tidak pernah meminta nama, alamat e-mail, atau nomor teleponmu, dan kami tidak menjalankan server sendiri, sehingga kami tidak bisa melihat data simpananmu. Game ini memakai layanan berikut, yang masing-masing dijelaskan di bawah: Google Firebase Analytics (statistik penggunaan), Google AdMob dengan Unity Ads lewat mediasi (iklan berhadiah yang opsional), RevenueCat dengan App Store atau Google Play (pembelian), Apple Game Center atau Google Play Games (papan peringkat dan pencapaian), serta iCloud atau pencadangan Android (salinan data simpananmu). Kami tidak menjual data dan tidak memakainya untuk mengidentifikasi dirimu.",
 ]),
 ("Data di perangkat dan pencadangan", [
  "Progres, koin, permata, pengaturan, dan nama perusahaan yang kamu ketik disimpan dalam file simpanan di perangkatmu.",
  ["<strong>iOS:</strong> jika iCloud aktif, salinan data simpanan disimpan di akun iCloud milikmu sendiri (penyimpanan kunci-nilai iCloud), sehingga kamu bisa melanjutkan di perangkat baru atau setelah menginstal ulang. Apple menyimpan salinan ini; kami tidak bisa melihatnya.",
   "<strong>Android:</strong> game ini mengizinkan pencadangan otomatis Android. Jika pencadangan aktif, Android dapat mencadangkan file game, termasuk data simpanan, ke akun Google-mu dan memulihkannya saat kamu menginstal ulang. Google menyimpan cadangan itu; kami tidak bisa melihatnya."],
  "Menghapus game akan menghapus data simpanan dari perangkat. Salinan di iCloud atau di cadangan Google tetap ada sampai kamu menghapusnya di sana (lihat “Pilihanmu”).",
 ]),
 ("Iklan (Google AdMob dan Unity Ads)", [
  "Game ini hanya memiliki iklan berhadiah: iklan baru ditampilkan jika kamu mengetuk tombol untuk menontonnya demi hadiah. Jika tidak ada iklan yang tersedia, tombol iklan tidak ditampilkan sama sekali. Iklan dikelola oleh Google AdMob; sebagian iklan dapat disajikan oleh Unity Ads lewat mediasi AdMob.",
  "Untuk menampilkan dan mengukur iklan serta mencegah kecurangan, Google (dan Unity saat menyajikan iklan) dapat memproses: ID iklan perangkatmu (lihat di bawah), alamat IP dan perkiraan lokasi yang diturunkan darinya, informasi perangkat dan sistem operasi, interaksi dengan iklan, serta diagnostik teknis dari SDK iklan. Setiap perusahaan memprosesnya sesuai kebijakannya sendiri.",
  ["<strong>Formulir persetujuan:</strong> di tempat yang mewajibkan persetujuan (misalnya di Wilayah Ekonomi Eropa, Inggris, dan Swiss), formulir persetujuan Google ditampilkan sebelum iklan. Pilihanmu menentukan apakah iklan boleh dipersonalisasi, dan juga berlaku untuk Unity Ads dan Firebase. Kamu bisa mengubahnya kapan saja di dalam game lewat {S} › {P} › {A}.",
   "<strong>iOS:</strong> game ini meminta izin lewat permintaan App Tracking Transparency dari Apple. Jika kamu menolak, iklan tetap muncul, ID iklanmu (IDFA) tidak dibagikan, dan kamu tidak dilacak lintas aplikasi.",
   "<strong>Android:</strong> Android tidak memiliki permintaan pelacakan. Game ini memakai ID iklan Android (izin AD_ID). Kamu bisa mengatur ulang atau menghapusnya di setelan Android (lihat “Pilihanmu”); setelah dihapus, aplikasi tidak menerima ID iklan."],
  "Jika kamu melihat iklan yang tidak pantas, ketuk {S} › {D} › {R} di dalam game. E-mail yang terbuka berisi versi aplikasi, sistem operasi, model perangkat, unit iklan, serta ID respons dan waktu iklan terakhir; kami memakainya hanya untuk melaporkan dan memblokir iklan itu ke Google.",
 ]),
 ("Pembelian", [
  "Game ini menjual paket permata opsional, paket sekali beli, dan langganan {C}. Pembayaran ditangani oleh toko; data kartumu tidak pernah sampai ke kami atau ke RevenueCat.",
  ["<strong>iOS:</strong> pembelian diproses lewat App Store Apple.",
   "<strong>Android:</strong> saat pembelian diaktifkan di Android, pembelian diproses lewat Google Play Billing."],
  "Untuk memverifikasi pembelian dan menyerahkan apa yang kamu beli, RevenueCat memproses: ID pengguna anonim yang dibuat secara acak, catatan pembelian dan transaksi (produk, harga, mata uang, tanggal, ID transaksi toko), informasi perangkat dan aplikasi, serta alamat IP. Data ini tidak ditautkan ke namamu. Untuk mendapatkan kembali pembelian di perangkat baru, ketuk {K} › {G} dengan Apple ID atau akun Google yang sama.",
 ]),
 ("Statistik penggunaan (Google Firebase Analytics)", [
  "Untuk meningkatkan game, kami mengukur bagaimana game dimainkan. Firebase Analytics menerima: kejadian dalam game (tutorial, awal dan akhir pesanan, bintang, level perusahaan, wilayah dan pekerjaan sampingan yang selesai, pengeluaran permata, pembukaan peti dan toko, pembelian yang dimulai, selesai, atau gagal beserta produk dan harga, iklan berhadiah dan pendapatan iklan, langkah pemuatan iklan yang dipakai untuk menemukan masalah iklan, jawaban atas izin notifikasi dan pembukaan dari notifikasi, berbagi dan duel, pembukaan layar seperti album, statistik, dan rekap tahunan), properti sederhana (rentang progres, level perusahaan, apakah kamu pernah melakukan pembelian, bahasa game), dan apa yang dikumpulkan Firebase secara otomatis: ID instans aplikasi acak, model perangkat, sistem operasi, bahasa, negara yang diturunkan dari alamat IP, versi aplikasi, dan informasi sesi.",
  "Firebase juga dapat membaca ID iklan: di <strong>iOS</strong> hanya jika kamu mengizinkan pelacakan; di <strong>Android</strong> kecuali kamu telah menghapus ID iklanmu. Di <strong>Android</strong>, Firebase juga dapat membaca dari mana game diinstal (Google Play install referrer).",
  "Nama perusahaanmu dan apa pun yang kamu ketik tidak pernah dikirim. Kami memakai data ini hanya secara agregat dan tidak untuk mengidentifikasi dirimu. Pilihanmu di formulir persetujuan juga berlaku untuk Firebase.",
 ]),
 ("Papan peringkat dan pencapaian", [
  ["<strong>iOS – Game Center:</strong> jika kamu masuk ke Game Center, skormu (XP perusahaan, total bintang, event mingguan) dan pencapaianmu dikirim ke Apple, dan nama Game Center serta skormu terlihat oleh pemain lain. Kebijakan privasi Apple berlaku. Jika kamu belum masuk, game tetap berjalan sama tanpa papan peringkat.",
   "<strong>Android – Google Play Games:</strong> saat Google Play Games diaktifkan di Android, skor dan pencapaian yang sama dikirim ke Google Play Games Services, dan nama profil Play Games serta skormu terlihat oleh pemain lain. Kebijakan privasi Google berlaku."],
 ]),
 ("Notifikasi", [
  "Jika kamu mengizinkan, game menjadwalkan pengingat lokal di perangkatmu (peti siap, hari spesial dimulai, hadiah harian, energi penuh, dan satu pengingat setelah 3 hari tidak bermain). Izin diminta satu kali, setelah pengirimanmu yang pertama. Pengingat dibuat di perangkat; tidak ada server yang dipakai dan tidak ada yang dikirim.",
 ]),
 ("Widget dan fitur perangkat lainnya", [
  "Widget layar utama menampilkan nama perusahaanmu, rentetan hari, status hadiah harian, pesanan mingguan, dan tugas. Datanya hanya ditulis di perangkatmu.",
  ["<strong>iOS:</strong> ada juga widget layar utama dan layar kunci, Live Activity / Dynamic Island, Siri dan Pintasan, Pusat Kontrol, serta aplikasi Apple Watch. Watch menerima ringkasan yang sama langsung dari iPhone-mu. Di perangkat iOS 26 dengan Apple Intelligence, surat pelanggan ditulis oleh model di perangkat; tidak ada yang dikirim.",
   "<strong>Android:</strong> widget layar utama dan pintasan aplikasi (tekan lama ikonnya)."],
  "Tidak satu pun dari fitur ini mengirim data ke kami.",
 ]),
 ("Berbagi, duel, dan SharePlay", [
  "Saat kamu membagikan foto kota atau rekap tahunanmu, game menyerahkan gambar dan teksnya ke lembar berbagi perangkatmu; kamu yang memilih ke mana itu dikirim.",
  "Tautan duel berisi pesanan, skor pertandinganmu, bintangmu, dan nama perusahaanmu; siapa pun yang kamu kirimi tautan itu dapat melihatnya. Tautan membuka halaman di brick-bloom.github.io (GitHub Pages) yang hanya meneruskannya ke game dan tidak menyimpan apa pun. GitHub dapat mencatat data akses teknis seperti alamat IP sesuai kebijakannya sendiri.",
  "<strong>Hanya iOS – SharePlay:</strong> selama “Bangun bersama” dalam panggilan FaceTime, nama perusahaan dan progres pembangunanmu dibagikan kepada orang-orang dalam panggilan lewat Apple SharePlay.",
 ]),
 ("Anak-anak", [
  "Game ini tidak ditujukan untuk anak-anak dan tidak dengan sengaja mengumpulkan data pribadi dari anak-anak. Isinya cocok untuk semua orang (App Store 4+). Jika kamu yakin seorang anak telah memberikan data pribadi kepada kami, tulis ke {m}.",
 ]),
 ("Penyimpanan", [
  ["<strong>Data simpanan di perangkatmu:</strong> sampai kamu menghapus game.",
   "<strong>Salinan iCloud / cadangan Google:</strong> sampai kamu menghapusnya, sesuai aturan Apple atau Google.",
   "<strong>Firebase Analytics:</strong> data tingkat kejadian disimpan selama periode retensi Google Analytics (secara default 2 bulan) lalu dihapus; laporan agregat tidak memuat pengenal.",
   "<strong>AdMob dan Unity Ads:</strong> sesuai aturan retensi masing-masing perusahaan (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> ID pengguna anonim dan catatan pembelian disimpan untuk memverifikasi pembelian, menyelesaikan penyerahan yang terlewat, dan menangani pengembalian dana, selama game tersedia atau sampai kamu meminta kami menghapusnya; hukum akuntansi dan pajak dapat mewajibkan sebagian catatan transaksi disimpan lebih lama.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> catatan pembayaran dan skor disimpan sesuai kebijakan Apple dan Google; kami tidak dapat menghapusnya."],
 ]),
 ("Permintaan penghapusan", [
  "Karena tidak ada akun, kami tidak menyimpan catatan atas namamu. Untuk menghapus catatan pembelianmu di RevenueCat, kirim e-mail ke {m} dengan nomor pesananmu: di <strong>iOS</strong> berupa Order ID dari e-mail tanda terima Apple; di <strong>Android</strong> berupa nomor pesanan yang diawali GPA. dari e-mail tanda terima Google Play. Dalam 30 hari kami menghapus catatan pelanggan RevenueCat dan mengonfirmasinya lewat e-mail. Setelah dihapus, pembelian sebelumnya tidak bisa diverifikasi ulang; item yang sudah diserahkan tidak terpengaruh.",
  "Data Firebase dan iklan tidak ditautkan ke namamu, sehingga kami tidak bisa mencarinya berdasarkan nama. Mengatur ulang atau menghapus ID iklanmu memutus tautan ke data iklan sebelumnya; kamu juga bisa memakai alat dari Google atau menulis kepada kami.",
 ]),
 ("Pilihanmu", [
  "Di dalam game: persetujuan iklan {S} › {P} › {A} (ditampilkan di tempat yang mewajibkan persetujuan); laporkan iklan {S} › {D} › {R}; pulihkan pembelian {K} › {G}.",
  ["<strong>iOS:</strong> pelacakan: Pengaturan iPhone › Privasi & Keamanan › Pelacakan; notifikasi: Pengaturan › Notifikasi › Brickwright; salinan iCloud: Pengaturan › [namamu] › iCloud; Game Center: Pengaturan › Game Center; langganan: Pengaturan › [namamu] › Langganan.",
   "<strong>Android:</strong> ID iklan: Setelan › Google › Iklan (di sebagian perangkat Setelan › Privasi › Iklan), tempat kamu bisa mengatur ulang atau menghapusnya; notifikasi: Setelan › Aplikasi › Brickwright › Notifikasi; pencadangan: Setelan › Google › Pencadangan (di sebagian perangkat Setelan › Sistem › Pencadangan); langganan: Google Play › profil › Pembayaran & langganan › Langganan; Play Games: setelan Google Play Games."],
  "Nama menu bisa sedikit berbeda menurut perangkat dan versi sistem.",
 ]),
 ("Transfer internasional", [
  "Penyedia (Google, Unity, RevenueCat, Apple) dapat memproses data atas nama kami sebagai penyedia layanan, berdasarkan kontrak dan ketentuan pemrosesan data mereka sendiri, di luar negaramu (termasuk di Amerika Serikat), dengan perlindungan seperti klausul kontrak standar (GDPR) dan Pasal 9 KVKK Turki. Kami tidak mengirim ke layanan ini data lebih banyak dari yang dibutuhkan game.",
 ]),
 ("Hakmu", [
  "Berdasarkan GDPR (UE/EEA, Inggris) kamu berhak atas akses, perbaikan, penghapusan, pembatasan, portabilitas, keberatan, dan penarikan persetujuan, serta dapat mengadu ke otoritas perlindungan datamu. Pengguna di Turki memiliki hak menurut Pasal 11 KVKK. Tulis ke {m}; untuk data yang dipegang penyedia, kami akan meneruskan permintaanmu atau memberi tahu cara menghubungi mereka.",
 ]),
 ("Toko aplikasi dan mesin game", [
  "Apple dan Google dapat memproses data sesuai kebijakan mereka sendiri saat kamu mengunduh game. Game ini dibuat dengan mesin Unity; layanan analitik Unity sendiri dimatikan.",
 ]),
 ("Perubahan", [
  "Jika data yang kami kumpulkan atau layanan yang kami pakai berubah, kami akan memperbarui halaman ini dan meminta izin yang diperlukan terlebih dahulu.",
 ]),
 ("Kebijakan privasi pihak ketiga", [LINKS]),
])

T["vi"] = ("Chính sách quyền riêng tư", "Cập nhật lần cuối: 16 tháng 12, 2026", [
 ("Chúng tôi là ai và chính sách này áp dụng cho gì", [
  "Chính sách này áp dụng cho game di động <strong>Brickwright</strong> (tiếng Thổ Nhĩ Kỳ là USTA: Şehir Kur) trên iPhone và iPad (App Store) và trên Android (Google Play). Game được phát hành dưới tên Brick Bloom bởi một nhà phát triển cá nhân, là bên kiểm soát dữ liệu. Liên hệ: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "Khi hai nền tảng hoạt động khác nhau, chúng tôi nêu rõ bằng <strong>iOS</strong> và <strong>Android</strong>. Một số tính năng trên Android chỉ được bật sau khi phiên bản Android được thiết lập cho tính năng đó; với các tính năng này, chúng tôi viết “khi tính năng này được bật trên Android”.",
 ]),
 ("Tóm tắt", [
  "Không có tài khoản và không cần đăng ký. Chúng tôi không bao giờ hỏi tên, địa chỉ e-mail hay số điện thoại của bạn, và chúng tôi không vận hành máy chủ riêng, nên không thể thấy dữ liệu lưu game của bạn. Game dùng các dịch vụ sau, mỗi dịch vụ được mô tả bên dưới: Google Firebase Analytics (thống kê sử dụng), Google AdMob cùng Unity Ads qua trung gian (quảng cáo nhận thưởng tùy chọn), RevenueCat với App Store hoặc Google Play (giao dịch mua), Apple Game Center hoặc Google Play Games (bảng xếp hạng và thành tích) và iCloud hoặc sao lưu Android (một bản sao dữ liệu lưu game của bạn). Chúng tôi không bán dữ liệu và không dùng dữ liệu để nhận dạng bạn.",
 ]),
 ("Dữ liệu trên thiết bị và bản sao lưu", [
  "Tiến trình, tiền xu, ngọc, cài đặt và tên công ty bạn nhập được lưu trong một tệp lưu game trên thiết bị của bạn.",
  ["<strong>iOS:</strong> nếu iCloud đang bật, một bản sao dữ liệu lưu game được giữ trong tài khoản iCloud của chính bạn (bộ nhớ khóa-giá trị của iCloud), để bạn có thể tiếp tục trên thiết bị mới hoặc sau khi cài đặt lại. Apple lưu bản sao này; chúng tôi không thể thấy nó.",
   "<strong>Android:</strong> game cho phép tính năng sao lưu tự động của Android. Nếu sao lưu đang bật, Android có thể sao lưu các tệp của game, gồm cả dữ liệu lưu game, lên tài khoản Google của bạn và khôi phục khi bạn cài đặt lại. Google lưu bản sao lưu; chúng tôi không thể thấy nó."],
  "Xóa game sẽ xóa dữ liệu lưu game khỏi thiết bị. Bản sao trên iCloud hoặc trong bản sao lưu Google vẫn còn cho đến khi bạn xóa ở đó (xem “Lựa chọn của bạn”).",
 ]),
 ("Quảng cáo (Google AdMob và Unity Ads)", [
  "Game chỉ có quảng cáo nhận thưởng: quảng cáo chỉ hiện khi bạn chạm vào nút để xem một quảng cáo lấy phần thưởng. Nếu không có quảng cáo nào, các nút quảng cáo hoàn toàn không hiển thị. Quảng cáo do Google AdMob quản lý; một số quảng cáo có thể do Unity Ads phân phối qua trung gian AdMob.",
  "Để hiển thị và đo lường quảng cáo cũng như ngăn gian lận, Google (và Unity khi Unity phân phối quảng cáo) có thể xử lý: mã định danh quảng cáo của thiết bị (xem bên dưới), địa chỉ IP và vị trí gần đúng suy ra từ đó, thông tin thiết bị và hệ điều hành, tương tác với quảng cáo, và dữ liệu chẩn đoán kỹ thuật từ SDK quảng cáo. Mỗi công ty xử lý dữ liệu này theo chính sách riêng của mình.",
  ["<strong>Biểu mẫu đồng ý:</strong> ở nơi yêu cầu sự đồng ý (ví dụ tại Khu vực Kinh tế Châu Âu, Vương quốc Anh và Thụy Sĩ), biểu mẫu đồng ý của Google được hiển thị trước quảng cáo. Lựa chọn của bạn quyết định quảng cáo có được cá nhân hóa hay không, và cũng áp dụng cho Unity Ads và Firebase. Bạn có thể đổi lựa chọn bất cứ lúc nào trong game tại {S} › {P} › {A}.",
   "<strong>iOS:</strong> game xin phép qua hộp thoại App Tracking Transparency của Apple. Nếu bạn từ chối, quảng cáo vẫn hiện, mã định danh quảng cáo (IDFA) của bạn không được chia sẻ và bạn không bị theo dõi giữa các ứng dụng.",
   "<strong>Android:</strong> Android không có hộp thoại theo dõi. Game dùng ID quảng cáo của Android (quyền AD_ID). Bạn có thể đặt lại hoặc xóa ID này trong cài đặt Android (xem “Lựa chọn của bạn”); khi đã xóa, các ứng dụng không nhận được ID quảng cáo."],
  "Nếu thấy một quảng cáo không phù hợp, hãy chạm {S} › {D} › {R} trong game. E-mail mở ra có phiên bản ứng dụng, hệ điều hành, kiểu thiết bị, đơn vị quảng cáo, cùng ID phản hồi và thời gian của quảng cáo gần nhất; chúng tôi chỉ dùng thông tin này để báo cáo và chặn quảng cáo đó với Google.",
 ]),
 ("Giao dịch mua", [
  "Game bán các gói ngọc tùy chọn, các gói mua một lần và gói đăng ký {C}. Thanh toán do cửa hàng xử lý; thông tin thẻ của bạn không bao giờ đến chúng tôi hay RevenueCat.",
  ["<strong>iOS:</strong> giao dịch mua được thực hiện qua App Store của Apple.",
   "<strong>Android:</strong> khi giao dịch mua được bật trên Android, chúng được thực hiện qua Google Play Billing."],
  "Để xác minh giao dịch mua và giao đúng thứ bạn đã mua, RevenueCat xử lý: một ID người dùng ẩn danh được tạo ngẫu nhiên, bản ghi mua hàng và giao dịch (sản phẩm, giá, đơn vị tiền tệ, ngày, ID giao dịch của cửa hàng), thông tin thiết bị và ứng dụng, và địa chỉ IP. Thông tin này không được liên kết với tên của bạn. Để lấy lại giao dịch mua trên thiết bị mới, hãy chạm {K} › {G} bằng cùng Apple ID hoặc tài khoản Google.",
 ]),
 ("Thống kê sử dụng (Google Firebase Analytics)", [
  "Để cải thiện game, chúng tôi đo cách game được chơi. Firebase Analytics nhận: các sự kiện trong game (hướng dẫn, bắt đầu và hoàn thành đơn hàng, số sao, cấp độ công ty, các khu vực và việc làm thêm đã hoàn thành, chi tiêu ngọc, mở rương và cửa hàng, giao dịch mua đã bắt đầu, hoàn tất hoặc thất bại kèm sản phẩm và giá, quảng cáo nhận thưởng và doanh thu quảng cáo, các bước tải quảng cáo dùng để tìm lỗi quảng cáo, câu trả lời về quyền thông báo và các lần mở từ thông báo, chia sẻ và đấu tay đôi, việc mở các màn hình như album, thống kê và tổng kết năm), các thuộc tính đơn giản (mức tiến trình, cấp độ công ty, bạn đã từng mua hàng hay chưa, ngôn ngữ của game) và những gì Firebase tự động thu thập: ID phiên bản ứng dụng ngẫu nhiên, kiểu thiết bị, hệ điều hành, ngôn ngữ, quốc gia suy ra từ địa chỉ IP, phiên bản ứng dụng và thông tin phiên.",
  "Firebase cũng có thể đọc mã định danh quảng cáo: trên <strong>iOS</strong> chỉ khi bạn cho phép theo dõi; trên <strong>Android</strong> trừ khi bạn đã xóa ID quảng cáo. Trên <strong>Android</strong>, Firebase cũng có thể đọc nơi game được cài đặt từ đâu (Google Play install referrer).",
  "Tên công ty của bạn và mọi thứ bạn nhập không bao giờ được gửi đi. Chúng tôi chỉ dùng dữ liệu này ở dạng tổng hợp và không dùng để nhận dạng bạn. Lựa chọn của bạn trong biểu mẫu đồng ý cũng áp dụng cho Firebase.",
 ]),
 ("Bảng xếp hạng và thành tích", [
  ["<strong>iOS – Game Center:</strong> nếu bạn đã đăng nhập Game Center, điểm số của bạn (XP công ty, tổng số sao, sự kiện hằng tuần) và thành tích được gửi đến Apple, và tên Game Center cùng điểm số của bạn hiển thị với những người chơi khác. Chính sách quyền riêng tư của Apple được áp dụng. Nếu bạn chưa đăng nhập, game vẫn chạy như thường, chỉ không có bảng xếp hạng.",
   "<strong>Android – Google Play Games:</strong> khi Google Play Games được bật trên Android, cùng những điểm số và thành tích đó được gửi đến Google Play Games Services, và tên hồ sơ Play Games cùng điểm số của bạn hiển thị với những người chơi khác. Chính sách quyền riêng tư của Google được áp dụng."],
 ]),
 ("Thông báo", [
  "Nếu bạn cho phép, game sẽ lên lịch các lời nhắc cục bộ trên thiết bị của bạn (rương đã sẵn sàng, ngày đặc biệt bắt đầu, phần thưởng hằng ngày, năng lượng đã đầy, và một lời nhắc sau 3 ngày vắng mặt). Quyền được hỏi một lần, sau lần giao hàng đầu tiên của bạn. Lời nhắc được tạo ngay trên thiết bị; không dùng máy chủ và không có gì được gửi đi.",
 ]),
 ("Widget và các tính năng khác của thiết bị", [
  "Widget trên màn hình chính hiển thị tên công ty, chuỗi ngày, trạng thái phần thưởng hằng ngày, đơn hàng trong tuần và các nhiệm vụ của bạn. Dữ liệu của widget chỉ được ghi trên thiết bị của bạn.",
  ["<strong>iOS:</strong> còn có widget trên màn hình chính và màn hình khóa, Live Activity / Dynamic Island, Siri và Phím tắt, Trung tâm điều khiển và ứng dụng Apple Watch. Watch nhận cùng bản tóm tắt đó trực tiếp từ iPhone của bạn. Trên thiết bị iOS 26 có Apple Intelligence, thư của khách hàng được viết bởi mô hình chạy trên thiết bị; không có gì được gửi đi.",
   "<strong>Android:</strong> một widget trên màn hình chính và lối tắt ứng dụng (nhấn giữ biểu tượng)."],
  "Không tính năng nào trong số này gửi dữ liệu cho chúng tôi.",
 ]),
 ("Chia sẻ, đấu tay đôi và SharePlay", [
  "Khi bạn chia sẻ ảnh thành phố hoặc bản tổng kết năm, game chuyển hình ảnh và văn bản cho bảng chia sẻ của thiết bị; bạn chọn nơi nó được gửi đến.",
  "Liên kết đấu tay đôi chứa đơn hàng, điểm trận đấu, số sao và tên công ty của bạn; bất kỳ ai bạn gửi liên kết đều có thể thấy những thông tin này. Liên kết mở một trang trên brick-bloom.github.io (GitHub Pages) chỉ chuyển nó cho game và không lưu gì cả. GitHub có thể ghi nhật ký dữ liệu truy cập kỹ thuật như địa chỉ IP theo chính sách riêng của GitHub.",
  "<strong>Chỉ iOS – SharePlay:</strong> trong “Xây dựng cùng nhau” khi đang gọi FaceTime, tên công ty và tiến độ xây dựng của bạn được chia sẻ với những người trong cuộc gọi qua Apple SharePlay.",
 ]),
 ("Trẻ em", [
  "Game không hướng đến trẻ em và không chủ ý thu thập dữ liệu cá nhân từ trẻ em. Nội dung phù hợp với mọi người (App Store 4+). Nếu bạn cho rằng một trẻ em đã cung cấp dữ liệu cá nhân cho chúng tôi, hãy viết đến {m}.",
 ]),
 ("Thời gian lưu trữ", [
  ["<strong>Dữ liệu lưu game trên thiết bị:</strong> cho đến khi bạn xóa game.",
   "<strong>Bản sao iCloud / bản sao lưu Google:</strong> cho đến khi bạn xóa, theo quy định của Apple hoặc Google.",
   "<strong>Firebase Analytics:</strong> dữ liệu ở mức sự kiện được giữ trong thời hạn lưu giữ của Google Analytics (mặc định 2 tháng) rồi bị xóa; báo cáo tổng hợp không chứa mã định danh.",
   "<strong>AdMob và Unity Ads:</strong> theo quy định lưu giữ riêng của từng công ty (<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> ID người dùng ẩn danh và bản ghi mua hàng được giữ để xác minh giao dịch mua, hoàn tất các lần giao hàng bị bỏ lỡ và xử lý hoàn tiền, chừng nào game còn được cung cấp hoặc cho đến khi bạn yêu cầu chúng tôi xóa; luật kế toán và thuế có thể yêu cầu giữ một số bản ghi giao dịch lâu hơn.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> bản ghi thanh toán và điểm số được giữ theo chính sách của Apple và Google; chúng tôi không thể xóa chúng."],
 ]),
 ("Yêu cầu xóa dữ liệu", [
  "Vì không có tài khoản, chúng tôi không lưu bản ghi nào dưới tên bạn. Để xóa bản ghi mua hàng của bạn tại RevenueCat, hãy gửi e-mail đến {m} kèm số đơn hàng: trên <strong>iOS</strong> là Order ID trong e-mail biên nhận của Apple; trên <strong>Android</strong> là số đơn hàng bắt đầu bằng GPA. trong e-mail biên nhận của Google Play. Trong vòng 30 ngày, chúng tôi sẽ xóa hồ sơ khách hàng RevenueCat và xác nhận bằng e-mail. Sau khi xóa, các giao dịch mua trước đó không thể được xác minh lại; các vật phẩm đã giao không bị ảnh hưởng.",
  "Dữ liệu Firebase và quảng cáo không được liên kết với tên của bạn nên chúng tôi không thể tìm theo tên. Đặt lại hoặc xóa mã định danh quảng cáo sẽ cắt liên kết với dữ liệu quảng cáo trước đó; bạn cũng có thể dùng các công cụ của Google hoặc viết thư cho chúng tôi.",
 ]),
 ("Lựa chọn của bạn", [
  "Trong game: đồng ý quảng cáo {S} › {P} › {A} (hiển thị ở nơi yêu cầu sự đồng ý); báo cáo quảng cáo {S} › {D} › {R}; khôi phục giao dịch mua {K} › {G}.",
  ["<strong>iOS:</strong> theo dõi: Cài đặt iPhone › Quyền riêng tư & Bảo mật › Theo dõi; thông báo: Cài đặt › Thông báo › Brickwright; bản sao iCloud: Cài đặt › [tên của bạn] › iCloud; Game Center: Cài đặt › Game Center; gói đăng ký: Cài đặt › [tên của bạn] › Gói đăng ký.",
   "<strong>Android:</strong> ID quảng cáo: Cài đặt › Google › Quảng cáo (trên một số thiết bị là Cài đặt › Quyền riêng tư › Quảng cáo), nơi bạn có thể đặt lại hoặc xóa ID này; thông báo: Cài đặt › Ứng dụng › Brickwright › Thông báo; sao lưu: Cài đặt › Google › Sao lưu (trên một số thiết bị là Cài đặt › Hệ thống › Sao lưu); gói đăng ký: Google Play › hồ sơ › Thanh toán và gói thuê bao › Gói thuê bao; Play Games: cài đặt Google Play Games."],
  "Tên menu có thể hơi khác tùy thiết bị và phiên bản hệ thống.",
 ]),
 ("Chuyển dữ liệu quốc tế", [
  "Các nhà cung cấp (Google, Unity, RevenueCat, Apple) có thể thay mặt chúng tôi xử lý dữ liệu với tư cách nhà cung cấp dịch vụ, theo hợp đồng và điều khoản xử lý dữ liệu của riêng họ, ngoài quốc gia của bạn (kể cả tại Hoa Kỳ), với các biện pháp bảo vệ như điều khoản hợp đồng tiêu chuẩn (GDPR) và Điều 9 của KVKK Thổ Nhĩ Kỳ. Chúng tôi không gửi cho các dịch vụ này nhiều dữ liệu hơn mức game cần.",
 ]),
 ("Quyền của bạn", [
  "Theo GDPR (EU/EEA, Anh), bạn có quyền truy cập, chỉnh sửa, xóa, hạn chế, di chuyển dữ liệu, phản đối và rút lại sự đồng ý, và có thể khiếu nại với cơ quan bảo vệ dữ liệu. Người dùng ở Thổ Nhĩ Kỳ có các quyền theo Điều 11 KVKK. Hãy viết đến {m}; với dữ liệu do nhà cung cấp nắm giữ, chúng tôi sẽ chuyển tiếp yêu cầu của bạn hoặc hướng dẫn cách liên hệ họ.",
 ]),
 ("Cửa hàng ứng dụng và công cụ làm game", [
  "Apple và Google có thể xử lý dữ liệu theo chính sách riêng của họ khi bạn tải game. Game được làm bằng công cụ Unity; các dịch vụ phân tích riêng của Unity đã bị tắt.",
 ]),
 ("Thay đổi", [
  "Nếu dữ liệu chúng tôi thu thập hoặc các dịch vụ chúng tôi dùng thay đổi, chúng tôi sẽ cập nhật trang này và xin quyền cần thiết trước.",
 ]),
 ("Chính sách quyền riêng tư của bên thứ ba", [LINKS]),
])

T["ja"] = ("プライバシーポリシー", "最終更新日：2026年12月16日", [
 ("運営者と本ポリシーの適用範囲", [
  "本ポリシーは、iPhone・iPad（App Store）およびAndroid（Google Play）向けのモバイルゲーム<strong>Brickwright</strong>（トルコ語名：USTA: Şehir Kur）に適用されます。本ゲームは個人開発者がBrick Bloomの名義で公開しており、この開発者がデータ管理者です。連絡先：{m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "2つのプラットフォームで動作が異なる場合は、<strong>iOS</strong>または<strong>Android</strong>と明記します。Androidの一部の機能は、Android版がその機能に対応した状態になってから有効になります。そのような機能については「Androidでこの機能が有効な場合」と記載します。",
 ]),
 ("要点", [
  "アカウントも登録もありません。お名前、メールアドレス、電話番号をお尋ねすることはなく、当方は独自のサーバーを運用していないため、お客様のセーブデータを見ることもできません。本ゲームでは次のサービスを利用しており、それぞれ後述します：Google Firebase Analytics（利用統計）、メディエーション経由でUnity Adsを含むGoogle AdMob（任意のリワード広告）、App StoreまたはGoogle Playと連携するRevenueCat（購入）、Apple Game CenterまたはGoogle Play Games（ランキングと実績）、iCloudまたはAndroidのバックアップ（セーブデータのコピー）。当方はデータを販売せず、お客様個人を特定するために使用することもありません。",
 ]),
 ("端末内のデータとバックアップ", [
  "進行状況、コイン、ジェム、設定、入力した会社名は、端末内のセーブファイルに保存されます。",
  ["<strong>iOS：</strong>iCloudがオンの場合、セーブデータのコピーがお客様自身のiCloudアカウント（iCloudキーバリューストレージ）に保存され、新しい端末への引き継ぎや再インストール後の続行ができます。このコピーはAppleが保管しており、当方は見ることができません。",
   "<strong>Android：</strong>本ゲームはAndroidの自動バックアップを許可しています。バックアップがオンの場合、Androidはセーブデータを含むゲームのファイルをお客様のGoogleアカウントにバックアップし、再インストール時に復元することがあります。バックアップはGoogleが保管しており、当方は見ることができません。"],
  "ゲームを削除すると、端末内のセーブデータは消去されます。iCloudやGoogleバックアップ内のコピーは、お客様がそこで削除するまで残ります（「お客様の選択」を参照）。",
 ]),
 ("広告（Google AdMobとUnity Ads）", [
  "本ゲームの広告はリワード広告のみで、報酬を得るために広告を見るボタンをお客様がタップしたときにだけ表示されます。表示できる広告がない場合、広告のボタンはまったく表示されません。広告はGoogle AdMobが管理しており、一部の広告はAdMobのメディエーションを通じてUnity Adsが配信することがあります。",
  "広告の表示と効果測定、不正の防止のために、Google（および広告を配信する場合はUnity）は次の情報を処理することがあります：端末の広告識別子（後述）、IPアドレスとそこから推定されるおおよその位置、端末とオペレーティングシステムの情報、広告の操作、広告SDKからの技術的な診断情報。各社は自社のポリシーに従ってこれらを処理します。",
  ["<strong>同意フォーム：</strong>同意が必要な地域（たとえば欧州経済領域、英国、スイス）では、広告の前にGoogleの同意フォームが表示されます。お客様の選択により、広告をパーソナライズしてよいかが決まり、この選択はUnity AdsとFirebaseにも適用されます。選択はいつでもゲーム内の{S} › {P} › {A}で変更できます。",
   "<strong>iOS：</strong>本ゲームは、Appleの「Appのトラッキングの透明性」の確認画面を通じて許可を求めます。許可しない場合でも広告は表示されますが、広告識別子（IDFA）は共有されず、アプリをまたいだトラッキングは行われません。",
   "<strong>Android：</strong>Androidにはトラッキングの確認画面がありません。本ゲームはAndroidの広告ID（AD_ID権限）を使用します。広告IDはAndroidの設定でリセットまたは削除できます（「お客様の選択」を参照）。削除すると、アプリは広告IDを受け取れなくなります。"],
  "不適切な広告を見つけた場合は、ゲーム内で{S} › {D} › {R}をタップしてください。開いたメールには、アプリのバージョン、オペレーティングシステム、端末のモデル、広告ユニット、直前の広告のレスポンスIDと時刻が含まれます。これらはGoogleに広告を報告してブロックするためにのみ使用します。",
 ]),
 ("購入", [
  "本ゲームでは、任意のジェムパック、買い切りパック、{C}サブスクリプションを販売しています。お支払いはストアが処理し、カード情報が当方やRevenueCatに届くことはありません。",
  ["<strong>iOS：</strong>購入はAppleのApp Storeを通じて行われます。",
   "<strong>Android：</strong>Androidで購入が有効な場合、購入はGoogle Play Billingを通じて行われます。"],
  "購入を確認して購入品をお届けするため、RevenueCatは次の情報を処理します：ランダムに生成された匿名のユーザーID、購入と取引の記録（商品、価格、通貨、日付、ストアの取引ID）、端末とアプリの情報、IPアドレス。これらはお名前とは結び付けられません。新しい端末で購入を復元するには、同じApple IDまたはGoogleアカウントで{K} › {G}をタップしてください。",
 ]),
 ("利用統計（Google Firebase Analytics）", [
  "ゲームを改善するため、プレイの状況を計測しています。Firebase Analyticsは次の情報を受け取ります：ゲーム内のイベント（チュートリアル、注文の開始と完了、スター、会社レベル、達成した地域とサイドジョブ、ジェムの使用、宝箱とショップを開いたこと、商品と価格を含む購入の開始・完了・失敗、リワード広告と広告収益、広告の問題を見つけるための広告読み込みの段階、通知許可への回答と通知から開いたこと、シェアと対決、アルバム・統計・年間まとめなどの画面を開いたこと）、簡単なプロパティ（進行度の区分、会社レベル、購入経験の有無、ゲームの言語）、そしてFirebaseが自動的に収集する情報（ランダムなアプリインスタンスID、端末モデル、オペレーティングシステム、言語、IPアドレスから推定される国、アプリのバージョン、セッション情報）。",
  "Firebaseは広告識別子を読み取ることもあります。<strong>iOS</strong>ではトラッキングを許可した場合のみ、<strong>Android</strong>では広告IDを削除していない場合に限ります。<strong>Android</strong>では、Firebaseがゲームのインストール元（Google Playのインストールリファラー）を読み取ることもあります。",
  "会社名や入力した内容が送信されることはありません。このデータは集計した形でのみ使用し、お客様個人を特定するためには使用しません。同意フォームでの選択はFirebaseにも適用されます。",
 ]),
 ("ランキングと実績", [
  ["<strong>iOS – Game Center：</strong>Game Centerにサインインしている場合、スコア（会社XP、獲得スター総数、週替わりイベント）と実績がAppleに送信され、Game Centerの名前とスコアは他のプレイヤーに表示されます。Appleのプライバシーポリシーが適用されます。サインインしていない場合も、ランキングが使えないだけで、ゲームは同じように遊べます。",
   "<strong>Android – Google Play Games：</strong>AndroidでGoogle Play Gamesが有効な場合、同じスコアと実績がGoogle Play Gamesサービスに送信され、Play Gamesのプロフィール名とスコアは他のプレイヤーに表示されます。Googleのプライバシーポリシーが適用されます。"],
 ]),
 ("通知", [
  "許可した場合、ゲームは端末上でローカルのリマインダーをスケジュールします（宝箱の準備完了、特別な日の開始、デイリー報酬、エネルギー満タン、3日間遊ばなかった場合のリマインダー1件）。許可のお願いは、初回の納品後に一度だけ表示されます。リマインダーは端末上で作成され、サーバーは使用せず、何も送信されません。",
 ]),
 ("ウィジェットとその他の端末機能", [
  "ホーム画面のウィジェットには、会社名、連続プレイ日数、デイリー報酬の状況、週替わりの注文とタスクが表示されます。そのデータは端末内にのみ書き込まれます。",
  ["<strong>iOS：</strong>ホーム画面とロック画面のウィジェット、ライブアクティビティ／ダイナミックアイランド、SiriとショートカットApp、コントロールセンター、Apple Watchアプリもあります。Watchは同じ概要をiPhoneから直接受け取ります。Apple Intelligenceに対応したiOS 26の端末では、お客様からの手紙を端末上のモデルが作成し、何も送信されません。",
   "<strong>Android：</strong>ホーム画面のウィジェットとアプリのショートカット（アイコンを長押し）があります。"],
  "これらのいずれも、当方にデータを送信することはありません。",
 ]),
 ("シェア、対決、SharePlay", [
  "街の写真や年間まとめをシェアすると、ゲームは画像とテキストを端末の共有シートに渡し、送り先はお客様が選びます。",
  "対決リンクには、注文、お客様のマッチスコア、スター数、会社名が含まれ、送った相手は誰でもこれらを見ることができます。リンクはbrick-bloom.github.io（GitHub Pages）のページを開き、そこでゲームに受け渡すだけで、何も保存しません。GitHubは、IPアドレスなどの技術的なアクセスデータを自社のポリシーに従って記録することがあります。",
  "<strong>iOSのみ – SharePlay：</strong>FaceTime通話中に「一緒に建てる」を使うと、会社名と建設の進行状況がAppleのSharePlayを通じて通話中の相手と共有されます。",
 ]),
 ("お子様", [
  "本ゲームはお子様を対象としておらず、お子様の個人データを意図的に収集することはありません。内容はどなたにも適しています（App Store 4+）。お子様が当方に個人データを提供したと思われる場合は、{m}までご連絡ください。",
 ]),
 ("保存期間", [
  ["<strong>端末内のセーブデータ：</strong>ゲームを削除するまで。",
   "<strong>iCloudのコピー／Googleバックアップ：</strong>お客様が削除するまで、AppleまたはGoogleの規則に従います。",
   "<strong>Firebase Analytics：</strong>イベント単位のデータはGoogle Analyticsの保持期間（初期設定は2か月）保存された後に削除されます。集計されたレポートに識別子は含まれません。",
   "<strong>AdMobとUnity Ads：</strong>各社の保存ルールに従います（<a href=\"https://policies.google.com/technologies/retention\">Google</a>）。",
   "<strong>RevenueCat：</strong>匿名のユーザーIDと購入記録は、購入の確認、届いていない購入品の再配信、返金への対応のために、ゲームが提供されている間、またはお客様が削除を依頼するまで保存されます。会計・税法により、一部の取引記録はそれより長く保存が必要な場合があります。",
   "<strong>Apple、Google、Game Center、Play Games：</strong>支払い記録とスコアはAppleとGoogleのポリシーに従って保存され、当方は削除できません。"],
 ]),
 ("削除のご依頼", [
  "アカウントがないため、当方にはお客様の名前で管理している記録はありません。RevenueCatにある購入記録の削除をご希望の場合は、注文番号を添えて{m}にメールしてください。<strong>iOS</strong>ではAppleのレシートメールに記載の注文ID、<strong>Android</strong>ではGoogle Playのレシートメールに記載の「GPA.」で始まる注文番号です。30日以内にRevenueCatの顧客レコードを削除し、メールでお知らせします。削除後は過去の購入を再確認できなくなりますが、すでに届いた購入品には影響しません。",
  "Firebaseと広告のデータはお名前に結び付いていないため、名前で探し出すことはできません。広告識別子をリセットまたは削除すると、過去の広告データとの結び付きが切れます。Googleのツールを使うか、当方にご連絡いただくこともできます。",
 ]),
 ("お客様の選択", [
  "ゲーム内：広告の同意は{S} › {P} › {A}（同意が必要な地域で表示）、広告の報告は{S} › {D} › {R}、購入の復元は{K} › {G}。",
  ["<strong>iOS：</strong>トラッキング：iPhoneの設定 › プライバシーとセキュリティ › トラッキング、通知：設定 › 通知 › Brickwright、iCloudのコピー：設定 › [お客様の名前] › iCloud、Game Center：設定 › Game Center、サブスクリプション：設定 › [お客様の名前] › サブスクリプション。",
   "<strong>Android：</strong>広告ID：設定 › Google › 広告（端末によっては設定 › プライバシー › 広告）で、リセットまたは削除できます。通知：設定 › アプリ › Brickwright › 通知、バックアップ：設定 › Google › バックアップ（端末によっては設定 › システム › バックアップ）、定期購入：Google Play › プロフィール › お支払いと定期購入 › 定期購入、Play Games：Google Play Gamesの設定。"],
  "メニュー名は、端末やシステムのバージョンによって多少異なる場合があります。",
 ]),
 ("国際的なデータ移転", [
  "事業者（Google、Unity、RevenueCat、Apple）は、サービス提供者として当方のためにデータを処理することがあり、それぞれの契約とデータ処理条件に基づき、標準契約条項（GDPR）やトルコKVKK第9条などの保護措置のもと、米国を含むお住まいの国の外で処理する場合があります。当方がこれらのサービスに送るデータは、ゲームに必要な範囲を超えません。",
 ]),
 ("お客様の権利", [
  "GDPR（EU/EEA、英国）では、アクセス、訂正、削除、制限、ポータビリティ、異議申立て、同意の撤回の権利があり、データ保護当局に苦情を申し立てることもできます。トルコの利用者にはKVKK第11条の権利があります。{m}までご連絡ください。事業者が保有するデータについては、ご依頼を転送するか、連絡方法をご案内します。",
 ]),
 ("アプリストアとゲームエンジン", [
  "ゲームをダウンロードする際、AppleとGoogleは各社のポリシーに従ってデータを処理することがあります。本ゲームはUnityエンジンで作られており、Unity独自の分析サービスはオフにしています。",
 ]),
 ("変更", [
  "収集するデータや利用するサービスが変わる場合は、このページを更新し、必要な許可を事前にお願いします。",
 ]),
 ("第三者のプライバシーポリシー", [LINKS]),
])

T["ko"] = ("개인정보 처리방침", "최종 업데이트: 2026년 12월 16일", [
 ("운영자 및 적용 범위", [
  "이 방침은 iPhone과 iPad(App Store), Android(Google Play)용 모바일 게임 <strong>Brickwright</strong>(터키어 이름: USTA: Şehir Kur)에 적용됩니다. 게임은 개인 개발자가 Brick Bloom 이름으로 배포하며, 이 개발자가 개인정보 처리자입니다. 문의: {m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "두 플랫폼에서 동작이 다른 부분은 <strong>iOS</strong>와 <strong>Android</strong>로 구분해 표시합니다. 일부 Android 기능은 Android 버전이 해당 기능을 지원하도록 준비된 뒤에야 켜집니다. 이런 기능에는 “Android에서 이 기능이 활성화된 경우”라고 적습니다.",
 ]),
 ("요약", [
  "계정도 가입 절차도 없습니다. 이름, 이메일 주소, 전화번호를 요구하지 않으며, 저희는 자체 서버를 운영하지 않으므로 여러분의 저장 데이터를 볼 수 없습니다. 게임은 다음 서비스를 사용하며, 각각 아래에서 설명합니다. Google Firebase Analytics(이용 통계), 미디에이션을 통해 Unity Ads를 함께 쓰는 Google AdMob(선택형 보상 광고), App Store 또는 Google Play와 연동되는 RevenueCat(구매), Apple Game Center 또는 Google Play Games(순위표와 업적), iCloud 또는 Android 백업(저장 데이터 사본). 저희는 데이터를 판매하지 않으며 여러분을 식별하는 데 사용하지 않습니다.",
 ]),
 ("기기 안의 데이터와 백업", [
  "진행 상황, 코인, 젬, 설정, 직접 입력한 회사 이름은 기기의 저장 파일에 보관됩니다.",
  ["<strong>iOS:</strong> iCloud가 켜져 있으면 저장 데이터의 사본이 여러분의 iCloud 계정(iCloud 키-값 저장소)에 보관되어, 새 기기에서나 재설치 후에도 이어서 할 수 있습니다. 이 사본은 Apple이 저장하며 저희는 볼 수 없습니다.",
   "<strong>Android:</strong> 게임은 Android 자동 백업을 허용합니다. 백업이 켜져 있으면 Android가 저장 데이터를 포함한 게임 파일을 여러분의 Google 계정에 백업하고, 재설치할 때 복원할 수 있습니다. 백업은 Google이 저장하며 저희는 볼 수 없습니다."],
  "게임을 삭제하면 기기의 저장 데이터가 지워집니다. iCloud나 Google 백업에 있는 사본은 직접 삭제할 때까지 남아 있습니다(“선택 사항” 참조).",
 ]),
 ("광고(Google AdMob 및 Unity Ads)", [
  "게임에는 보상 광고만 있습니다. 보상을 받기 위해 광고 보기 버튼을 직접 눌렀을 때만 광고가 표시됩니다. 표시할 광고가 없으면 광고 버튼은 아예 나타나지 않습니다. 광고는 Google AdMob이 관리하며, 일부 광고는 AdMob 미디에이션을 통해 Unity Ads가 제공할 수 있습니다.",
  "광고를 표시하고 성과를 측정하며 부정 행위를 막기 위해 Google(광고를 제공하는 경우 Unity 포함)은 다음 정보를 처리할 수 있습니다. 기기의 광고 식별자(아래 참조), IP 주소와 이를 통해 추정한 대략적인 위치, 기기 및 운영체제 정보, 광고 상호작용, 광고 SDK의 기술 진단 정보. 각 회사는 자사 방침에 따라 이를 처리합니다.",
  ["<strong>동의 양식:</strong> 동의가 필요한 지역(예: 유럽 경제 지역, 영국, 스위스)에서는 광고 전에 Google 동의 양식이 표시됩니다. 선택에 따라 맞춤 광고 허용 여부가 정해지며, 이 선택은 Unity Ads와 Firebase에도 적용됩니다. 언제든지 게임 안의 {S} › {P} › {A}에서 바꿀 수 있습니다.",
   "<strong>iOS:</strong> 게임은 Apple의 “앱 추적 투명성” 요청 창을 통해 허용 여부를 묻습니다. 거부해도 광고는 표시되지만 광고 식별자(IDFA)는 공유되지 않으며 앱 간 추적도 이루어지지 않습니다.",
   "<strong>Android:</strong> Android에는 추적 요청 창이 없습니다. 게임은 Android 광고 ID(AD_ID 권한)를 사용합니다. Android 설정에서 광고 ID를 재설정하거나 삭제할 수 있으며(“선택 사항” 참조), 삭제하면 앱이 광고 ID를 받지 못합니다."],
  "부적절한 광고를 보셨다면 게임 안에서 {S} › {D} › {R}을(를) 누르세요. 열리는 이메일에는 앱 버전, 운영체제, 기기 모델, 광고 단위, 마지막 광고의 응답 ID와 시각이 포함됩니다. 이 정보는 Google에 광고를 신고하고 차단하는 데에만 사용합니다.",
 ]),
 ("구매", [
  "게임은 선택형 젬 패키지, 일회성 패키지, {C} 구독을 판매합니다. 결제는 스토어가 처리하며 카드 정보는 저희나 RevenueCat에 전달되지 않습니다.",
  ["<strong>iOS:</strong> 구매는 Apple의 App Store를 통해 이루어집니다.",
   "<strong>Android:</strong> Android에서 구매가 활성화된 경우 구매는 Google Play Billing을 통해 이루어집니다."],
  "구매를 확인하고 구매한 항목을 지급하기 위해 RevenueCat은 다음 정보를 처리합니다. 무작위로 생성된 익명 사용자 ID, 구매 및 거래 기록(상품, 가격, 통화, 날짜, 스토어 거래 ID), 기기 및 앱 정보, IP 주소. 이 정보는 이름과 연결되지 않습니다. 새 기기에서 구매를 되찾으려면 같은 Apple ID 또는 Google 계정으로 {K} › {G}을(를) 누르세요.",
 ]),
 ("이용 통계(Google Firebase Analytics)", [
  "게임을 개선하기 위해 플레이 방식을 측정합니다. Firebase Analytics는 다음을 받습니다. 게임 내 이벤트(튜토리얼, 주문 시작과 완료, 별, 회사 레벨, 완료한 지역과 부업, 젬 사용, 상자와 상점 열기, 상품과 가격을 포함한 구매 시작·완료·실패, 보상 광고와 광고 수익, 광고 문제를 찾기 위한 광고 로딩 단계, 알림 권한 응답과 알림을 통한 실행, 공유와 대결, 앨범·통계·연간 요약 같은 화면 열기), 단순한 속성(진행 구간, 회사 레벨, 구매 경험 여부, 게임 언어), 그리고 Firebase가 자동으로 수집하는 정보(무작위 앱 인스턴스 ID, 기기 모델, 운영체제, 언어, IP 주소로 추정한 국가, 앱 버전, 세션 정보).",
  "Firebase는 광고 식별자를 읽을 수도 있습니다. <strong>iOS</strong>에서는 추적을 허용한 경우에만, <strong>Android</strong>에서는 광고 ID를 삭제하지 않은 경우에 해당합니다. <strong>Android</strong>에서는 Firebase가 게임이 설치된 경로(Google Play 설치 리퍼러)를 읽을 수도 있습니다.",
  "회사 이름과 직접 입력한 내용은 전송되지 않습니다. 이 데이터는 집계 형태로만 사용하며 여러분을 식별하는 데 사용하지 않습니다. 동의 양식에서의 선택은 Firebase에도 적용됩니다.",
 ]),
 ("순위표와 업적", [
  ["<strong>iOS – Game Center:</strong> Game Center에 로그인되어 있으면 점수(회사 XP, 총 별 수, 주간 이벤트)와 업적이 Apple로 전송되며, Game Center 이름과 점수는 다른 플레이어에게 보입니다. Apple의 개인정보 처리방침이 적용됩니다. 로그인하지 않은 경우 순위표만 없을 뿐 게임은 똑같이 동작합니다.",
   "<strong>Android – Google Play Games:</strong> Android에서 Google Play Games가 활성화된 경우 같은 점수와 업적이 Google Play Games 서비스로 전송되며, Play Games 프로필 이름과 점수는 다른 플레이어에게 보입니다. Google의 개인정보 처리방침이 적용됩니다."],
 ]),
 ("알림", [
  "허용하면 게임이 기기에서 로컬 알림을 예약합니다(상자 준비 완료, 특별한 날 시작, 일일 보상, 에너지 가득 참, 3일간 접속하지 않았을 때의 알림 1회). 권한은 첫 납품 후에 한 번만 요청합니다. 알림은 기기에서 만들어지며 서버를 사용하지 않고 아무것도 전송되지 않습니다.",
 ]),
 ("위젯 및 기타 기기 기능", [
  "홈 화면 위젯에는 회사 이름, 연속 접속일, 일일 보상 상태, 주간 주문과 과제가 표시됩니다. 이 데이터는 기기에만 기록됩니다.",
  ["<strong>iOS:</strong> 홈 화면 및 잠금 화면 위젯, 실시간 현황(Live Activity)/Dynamic Island, Siri와 단축어, 제어 센터, Apple Watch 앱도 있습니다. Watch는 같은 요약을 iPhone에서 직접 받습니다. Apple Intelligence를 지원하는 iOS 26 기기에서는 고객의 편지를 기기 안의 모델이 작성하며 아무것도 전송되지 않습니다.",
   "<strong>Android:</strong> 홈 화면 위젯과 앱 바로가기(아이콘을 길게 누르기)가 있습니다."],
  "이 중 어느 것도 저희에게 데이터를 보내지 않습니다.",
 ]),
 ("공유, 대결, SharePlay", [
  "도시 사진이나 연간 요약을 공유하면 게임은 이미지와 텍스트를 기기의 공유 시트에 넘기며, 어디로 보낼지는 여러분이 정합니다.",
  "대결 링크에는 주문, 여러분의 경기 점수, 별 수, 회사 이름이 들어 있으며, 링크를 받은 사람은 누구나 이를 볼 수 있습니다. 링크는 brick-bloom.github.io(GitHub Pages)의 페이지를 열어 게임에 전달하기만 하고 아무것도 저장하지 않습니다. GitHub는 IP 주소 같은 기술적인 접속 데이터를 자체 방침에 따라 기록할 수 있습니다.",
  "<strong>iOS 전용 – SharePlay:</strong> FaceTime 통화 중 “함께 짓기”를 사용하면 회사 이름과 건설 진행 상황이 Apple의 SharePlay를 통해 통화 참가자와 공유됩니다.",
 ]),
 ("어린이", [
  "게임은 어린이를 대상으로 하지 않으며 어린이의 개인정보를 알면서 수집하지 않습니다. 콘텐츠는 모든 사람에게 적합합니다(App Store 4+). 어린이가 저희에게 개인정보를 제공했다고 생각되면 {m}(으)로 알려 주세요.",
 ]),
 ("보관", [
  ["<strong>기기의 저장 데이터:</strong> 게임을 삭제할 때까지.",
   "<strong>iCloud 사본/Google 백업:</strong> 직접 삭제할 때까지, Apple 또는 Google의 규정에 따릅니다.",
   "<strong>Firebase Analytics:</strong> 이벤트 단위 데이터는 Google Analytics 보관 기간(기본 2개월) 동안 보관된 뒤 삭제되며, 집계 보고서에는 식별자가 없습니다.",
   "<strong>AdMob 및 Unity Ads:</strong> 각 회사의 보관 규정에 따릅니다(<a href=\"https://policies.google.com/technologies/retention\">Google</a>).",
   "<strong>RevenueCat:</strong> 익명 사용자 ID와 구매 기록은 구매 확인, 누락된 지급 처리, 환불 대응을 위해 게임이 제공되는 동안 또는 삭제를 요청할 때까지 보관됩니다. 회계 및 세법에 따라 일부 거래 기록은 더 오래 보관해야 할 수 있습니다.",
   "<strong>Apple, Google, Game Center, Play Games:</strong> 결제 기록과 점수는 Apple과 Google의 방침에 따라 보관되며 저희가 삭제할 수 없습니다."],
 ]),
 ("삭제 요청", [
  "계정이 없으므로 저희에게는 여러분의 이름으로 된 기록이 없습니다. RevenueCat에 있는 구매 기록을 삭제하려면 주문 번호와 함께 {m}(으)로 이메일을 보내 주세요. <strong>iOS</strong>에서는 Apple 영수증 이메일의 주문 ID, <strong>Android</strong>에서는 Google Play 영수증 이메일에서 GPA.로 시작하는 주문 번호입니다. 30일 이내에 RevenueCat 고객 레코드를 삭제하고 이메일로 확인해 드립니다. 삭제 후에는 과거 구매를 다시 확인할 수 없지만, 이미 지급된 항목에는 영향이 없습니다.",
  "Firebase와 광고 데이터는 이름과 연결되어 있지 않아 이름으로 찾을 수 없습니다. 광고 식별자를 재설정하거나 삭제하면 과거 광고 데이터와의 연결이 끊어집니다. Google의 도구를 사용하거나 저희에게 문의할 수도 있습니다.",
 ]),
 ("선택 사항", [
  "게임 안: 광고 동의 {S} › {P} › {A}(동의가 필요한 지역에서 표시), 광고 신고 {S} › {D} › {R}, 구매 복원 {K} › {G}.",
  ["<strong>iOS:</strong> 추적: iPhone 설정 › 개인정보 보호 및 보안 › 추적, 알림: 설정 › 알림 › Brickwright, iCloud 사본: 설정 › [내 이름] › iCloud, Game Center: 설정 › Game Center, 구독: 설정 › [내 이름] › 구독.",
   "<strong>Android:</strong> 광고 ID: 설정 › Google › 광고(일부 기기에서는 설정 › 개인 정보 보호 › 광고)에서 재설정하거나 삭제할 수 있습니다. 알림: 설정 › 앱 › Brickwright › 알림, 백업: 설정 › Google › 백업(일부 기기에서는 설정 › 시스템 › 백업), 구독: Google Play › 프로필 › 결제 및 정기 결제 › 정기 결제, Play Games: Google Play Games 설정."],
  "메뉴 이름은 기기와 시스템 버전에 따라 조금 다를 수 있습니다.",
 ]),
 ("국제 전송", [
  "제공업체(Google, Unity, RevenueCat, Apple)는 서비스 제공자로서 저희를 대신해 각자의 계약과 데이터 처리 약관에 따라, 표준계약조항(GDPR), 튀르키예 KVKK 제9조 등의 보호 장치 아래 미국을 포함해 거주 국가 밖에서 데이터를 처리할 수 있습니다. 저희는 이 서비스들에 게임에 필요한 것 이상의 데이터를 보내지 않습니다.",
 ]),
 ("이용자의 권리", [
  "GDPR(EU/EEA, 영국)에 따라 열람, 정정, 삭제, 처리 제한, 이동, 반대, 동의 철회의 권리가 있으며 데이터 보호 당국에 민원을 제기할 수 있습니다. 튀르키예 이용자는 KVKK 제11조의 권리를 가집니다. {m}(으)로 문의해 주세요. 제공업체가 보유한 데이터는 요청을 전달해 드리거나 연락 방법을 안내해 드립니다.",
 ]),
 ("앱 스토어와 게임 엔진", [
  "게임을 내려받을 때 Apple과 Google은 각사의 방침에 따라 데이터를 처리할 수 있습니다. 게임은 Unity 엔진으로 만들었으며, Unity 자체의 분석 서비스는 꺼져 있습니다.",
 ]),
 ("변경", [
  "수집하는 데이터나 사용하는 서비스가 바뀌면 이 페이지를 업데이트하고, 필요한 권한은 먼저 요청하겠습니다.",
 ]),
 ("제3자 개인정보 처리방침", [LINKS]),
])

T["zh"] = ("隐私政策", "最后更新：2026年12月16日", [
 ("我们是谁及适用范围", [
  "本政策适用于 iPhone 和 iPad（App Store）以及 Android（Google Play）上的手机游戏 <strong>Brickwright</strong>（土耳其语名称：USTA: Şehir Kur）。游戏由个人开发者以 Brick Bloom 的名义发行，该开发者为数据控制者。联系方式：{m} · <a href=\"https://brick-bloom.github.io/brickwright/\">brick-bloom.github.io/brickwright</a>",
  "两个平台上有差异的地方，我们会用 <strong>iOS</strong> 和 <strong>Android</strong> 标明。部分 Android 功能要等 Android 版本为其完成适配后才会开启；对这类功能，我们写作“在 Android 上启用该功能后”。",
 ]),
 ("简要说明", [
  "没有账号，也无需注册。我们从不索取你的姓名、邮箱地址或电话号码，也没有自己的服务器，因此看不到你的存档。游戏使用以下服务，下文分别说明：Google Firebase Analytics（使用统计）、通过聚合接入 Unity Ads 的 Google AdMob（可选的激励广告）、配合 App Store 或 Google Play 的 RevenueCat（购买）、Apple Game Center 或 Google Play Games（排行榜和成就），以及 iCloud 或 Android 备份（存档副本）。我们不出售数据，也不会用数据来识别你的身份。",
 ]),
 ("设备上的数据与备份", [
  "你的进度、金币、宝石、设置以及你输入的公司名称都保存在设备上的存档文件中。",
  ["<strong>iOS：</strong>如果开启了 iCloud，存档的副本会保存在你自己的 iCloud 账户中（iCloud 键值存储），这样你换新设备或重新安装后可以继续游戏。该副本由 Apple 存储，我们看不到。",
   "<strong>Android：</strong>游戏允许使用 Android 自动备份。如果备份已开启，Android 可能会把包括存档在内的游戏文件备份到你的 Google 账户，并在你重新安装时恢复。备份由 Google 存储，我们看不到。"],
  "删除游戏会移除设备上的存档。iCloud 或 Google 备份中的副本会一直保留，直到你在那里删除（参见“你的选择”）。",
 ]),
 ("广告（Google AdMob 和 Unity Ads）", [
  "游戏只有激励广告：只有当你点按按钮观看广告以换取奖励时，才会展示广告。如果没有可用的广告，广告按钮根本不会显示。广告由 Google AdMob 管理，部分广告可能由 Unity Ads 通过 AdMob 聚合接入投放。",
  "为了展示和衡量广告并防止欺诈，Google（以及由 Unity 投放广告时的 Unity）可能会处理：你设备的广告标识符（见下文）、IP 地址及据此推断的大致位置、设备和操作系统信息、广告互动，以及来自广告 SDK 的技术诊断信息。各公司依照各自的政策处理这些信息。",
  ["<strong>同意表单：</strong>在需要征得同意的地区（例如欧洲经济区、英国和瑞士），展示广告前会显示 Google 的同意表单。你的选择决定广告是否可以个性化，也同样适用于 Unity Ads 和 Firebase。你可以随时在游戏中的 {S} › {P} › {A} 更改。",
   "<strong>iOS：</strong>游戏通过 Apple 的“App 跟踪透明度”提示请求你的许可。如果你拒绝，广告仍会显示，但你的广告标识符（IDFA）不会被共享，也不会跨 App 跟踪你。",
   "<strong>Android：</strong>Android 没有跟踪提示。游戏使用 Android 广告 ID（AD_ID 权限）。你可以在 Android 设置中重置或删除它（参见“你的选择”）；删除后，应用将无法获取广告 ID。"],
  "如果你看到不当广告，请在游戏中点按 {S} › {D} › {R}。打开的邮件会包含应用版本、操作系统、设备型号、广告单元，以及最近一条广告的响应 ID 和时间；我们只用这些信息向 Google 举报并屏蔽该广告。",
 ]),
 ("购买", [
  "游戏出售可选的宝石包、一次性礼包和 {C} 订阅。付款由应用商店处理，你的银行卡信息不会到达我们或 RevenueCat。",
  ["<strong>iOS：</strong>购买通过 Apple 的 App Store 进行。",
   "<strong>Android：</strong>在 Android 上启用购买后，购买通过 Google Play Billing 进行。"],
  "为了核实购买并交付你买到的内容，RevenueCat 会处理：随机生成的匿名用户 ID、购买和交易记录（商品、价格、币种、日期、商店交易 ID）、设备和应用信息，以及 IP 地址。这些信息不会与你的姓名关联。要在新设备上找回购买内容，请使用同一个 Apple ID 或 Google 账户点按 {K} › {G}。",
 ]),
 ("使用统计（Google Firebase Analytics）", [
  "为了改进游戏，我们会衡量游戏的玩法。Firebase Analytics 会收到：游戏内事件（教程、订单开始与完成、星星、公司等级、已完成的地区和副业、宝石消耗、打开宝箱和商店、带商品和价格的购买开始/完成/失败、激励广告和广告收入、用于查找广告问题的广告加载步骤、通知权限的回答和从通知打开、分享和对决、打开相册、统计和年度回顾等界面）、简单属性（进度区间、公司等级、是否购买过、游戏语言），以及 Firebase 自动收集的信息：随机的应用实例 ID、设备型号、操作系统、语言、根据 IP 地址推断的国家或地区、应用版本和会话信息。",
  "Firebase 也可能读取广告标识符：在 <strong>iOS</strong> 上仅当你允许了跟踪；在 <strong>Android</strong> 上除非你删除了广告 ID。在 <strong>Android</strong> 上，Firebase 还可能读取游戏的安装来源（Google Play 安装引荐来源）。",
  "你的公司名称和你输入的任何内容都不会被发送。我们只以汇总方式使用这些数据，不会用它们来识别你的身份。你在同意表单中的选择同样适用于 Firebase。",
 ]),
 ("排行榜和成就", [
  ["<strong>iOS – Game Center：</strong>如果你已登录 Game Center，你的分数（公司 XP、星星总数、每周活动）和成就会发送给 Apple，你的 Game Center 名称和分数会被其他玩家看到。适用 Apple 的隐私政策。如果你没有登录，游戏照常运行，只是没有排行榜。",
   "<strong>Android – Google Play Games：</strong>在 Android 上启用 Google Play Games 后，同样的分数和成就会发送给 Google Play Games 服务，你的 Play Games 个人资料名称和分数会被其他玩家看到。适用 Google 的隐私政策。"],
 ]),
 ("通知", [
  "如果你允许，游戏会在你的设备上安排本地提醒（宝箱就绪、特别日开始、每日奖励、能量已满，以及离开 3 天后的一次提醒）。权限只会询问一次，在你的首次交付之后。提醒在设备上创建，不使用服务器，也不会发送任何内容。",
 ]),
 ("小组件和其他设备功能", [
  "主屏幕小组件会显示你的公司名称、连续天数、每日奖励状态、每周订单和任务。其数据只写入你的设备。",
  ["<strong>iOS：</strong>还有主屏幕和锁定屏幕小组件、实时活动 / 灵动岛、Siri 与快捷指令、控制中心以及 Apple Watch App。手表直接从你的 iPhone 接收相同的摘要。在支持 Apple Intelligence 的 iOS 26 设备上，客户来信由设备上的模型撰写，不会发送任何内容。",
   "<strong>Android：</strong>主屏幕小组件和应用快捷方式（长按图标）。"],
  "这些功能都不会向我们发送数据。",
 ]),
 ("分享、对决和 SharePlay", [
  "当你分享城市照片或年度回顾时，游戏会把图片和文字交给设备的分享面板，由你选择发送到哪里。",
  "对决链接包含订单、你的对局分数、你的星星数和你的公司名称；收到链接的任何人都能看到这些内容。该链接会打开 brick-bloom.github.io（GitHub Pages）上的一个页面，它只负责把链接传给游戏，不存储任何内容。GitHub 可能依照其自身政策记录 IP 地址等技术访问数据。",
  "<strong>仅限 iOS – SharePlay：</strong>在 FaceTime 通话中进行“一起建造”时，你的公司名称和建造进度会通过 Apple 的 SharePlay 与通话中的人共享。",
 ]),
 ("儿童", [
  "本游戏并非面向儿童，也不会有意收集儿童的个人数据。游戏内容适合所有人（App Store 4+）。如果你认为有儿童向我们提供了个人数据，请写信至 {m}。",
 ]),
 ("保存期限", [
  ["<strong>设备上的存档：</strong>直到你删除游戏。",
   "<strong>iCloud 副本 / Google 备份：</strong>直到你删除，按 Apple 或 Google 的规则处理。",
   "<strong>Firebase Analytics：</strong>事件级数据按 Google Analytics 的保留期限保存（默认 2 个月），之后删除；汇总报告不含标识符。",
   "<strong>AdMob 和 Unity Ads：</strong>按各公司自己的保留规则（<a href=\"https://policies.google.com/technologies/retention\">Google</a>）。",
   "<strong>RevenueCat：</strong>匿名用户 ID 和购买记录用于核实购买、补发未送达的内容和处理退款，在游戏上架期间或直到你要求我们删除为止；会计和税法可能要求某些交易记录保存更久。",
   "<strong>Apple、Google、Game Center、Play Games：</strong>付款记录和分数按 Apple 和 Google 的政策保存，我们无法删除。"],
 ]),
 ("删除请求", [
  "由于没有账号，我们没有以你的姓名登记的记录。如需删除 RevenueCat 中的购买记录，请带上你的订单号发邮件至 {m}：在 <strong>iOS</strong> 上是 Apple 收据邮件中的订单 ID；在 <strong>Android</strong> 上是 Google Play 收据邮件中以 GPA. 开头的订单号。我们会在 30 天内删除 RevenueCat 的客户记录，并通过邮件确认。删除后，过去的购买将无法再次核实；已经交付的内容不受影响。",
  "Firebase 和广告数据与你的姓名没有关联，因此我们无法按姓名查找。重置或删除你的广告标识符会切断它与过往广告数据的关联；你也可以使用 Google 的工具或写信给我们。",
 ]),
 ("你的选择", [
  "游戏内：广告同意 {S} › {P} › {A}（在需要征得同意的地区显示）；举报广告 {S} › {D} › {R}；恢复购买 {K} › {G}。",
  ["<strong>iOS：</strong>跟踪：iPhone 设置 › 隐私与安全性 › 跟踪；通知：设置 › 通知 › Brickwright；iCloud 副本：设置 › [你的姓名] › iCloud；Game Center：设置 › Game Center；订阅：设置 › [你的姓名] › 订阅。",
   "<strong>Android：</strong>广告 ID：设置 › Google › 广告（部分设备为设置 › 隐私 › 广告），可在此重置或删除；通知：设置 › 应用 › Brickwright › 通知；备份：设置 › Google › 备份（部分设备为设置 › 系统 › 备份）；订阅：Google Play › 个人资料 › 付款和订阅 › 订阅；Play Games：Google Play Games 设置。"],
  "菜单名称可能因设备和系统版本略有不同。",
 ]),
 ("跨境传输", [
  "服务商（Google、Unity、RevenueCat、Apple）可能作为服务提供方代我们处理数据，依照各自的合同和数据处理条款，在你所在国家或地区之外（包括美国）处理，并采取标准合同条款（GDPR）和土耳其 KVKK 第 9 条等保障措施。我们发送给这些服务的数据不会超出游戏所需。",
 ]),
 ("你的权利", [
  "根据 GDPR（欧盟/欧洲经济区、英国），你享有访问、更正、删除、限制处理、可携带、反对和撤回同意的权利，并可向所在地的数据保护机构投诉。土耳其用户享有 KVKK 第 11 条规定的权利。请写信至 {m}；对于服务商持有的数据，我们会转交你的请求，或告知你如何联系对方。",
 ]),
 ("应用商店和游戏引擎", [
  "你下载游戏时，Apple 和 Google 可能依照各自的政策处理数据。游戏使用 Unity 引擎制作；Unity 自带的分析服务已关闭。",
 ]),
 ("变更", [
  "如果我们收集的数据或使用的服务发生变化，我们会更新此页面，并先征求所需的权限。",
 ]),
 ("第三方隐私政策", [LINKS]),
])

assert list(T) == list(G), (list(T), list(G))
assert all(len(v[2]) == 19 for v in T.values()), [(k, len(v[2])) for k, v in T.items()]
e = html.escape


def doldur(s, dil):
    ayar, giz, reklam, destek, bildir, market, geri, kulup = G[dil][0]
    b = lambda x: f"<strong>{e(x)}</strong>"
    return (s.replace("{m}", f'<a href="mailto:{MAIL}">{MAIL}</a>').replace("{S}", b(ayar)).replace("{P}", b(giz))
            .replace("{A}", b(reklam)).replace("{D}", b(destek)).replace("{R}", b(bildir)).replace("{K}", b(market))
            .replace("{G}", b(geri)).replace("{C}", e(kulup)))


def blok(x, dil):
    if isinstance(x, list):
        return "<ul>\n" + "".join(f"<li>{doldur(i, dil)}</li>\n" for i in x) + "</ul>"
    return f"<p>{doldur(x, dil)}</p>"


def sayfa():
    nav = '<a href="../">Brickwright</a> · ' + " · ".join(f'<a href="#{d}">{e(G[d][1])}</a>' for d in G)
    bol = []
    for n, dil in enumerate(G):
        baslik, tarih, bolumler = T[dil]
        ic = f"<h1>Brickwright — {e(baslik)}</h1>\n<p class=\"meta\">{e(tarih)}</p>\n" + "\n".join(
            f"<h2>{i}. {e(h)}</h2>\n" + "\n".join(blok(x, dil) for x in parcalar) for i, (h, parcalar) in enumerate(bolumler, 1))
        sinif = ' class="lang"' if n else ""
        bol.append(f'<section id="{dil}" lang="{dil if dil != "zh" else "zh-Hans"}"{sinif}>\n{ic}\n</section>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brickwright — Privacy Policy</title>
<link rel="stylesheet" href="../../style.css">
</head>
<body>
<main>
<nav>{nav}</nav>

{chr(10).join(bol)}
</main>
</body>
</html>
"""


yol = os.path.join(KOK, "brickwright", "privacy", "index.html")
os.makedirs(os.path.dirname(yol), exist_ok=True)
open(yol, "w", encoding="utf-8").write(sayfa())
__import__("hukuk_tasarim").uygula(yol)  # site tasarımı
print("yazıldı:", yol)
