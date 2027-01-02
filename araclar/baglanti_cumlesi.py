#!/usr/bin/env python3
"""Arkadaşa gönderilen bağlantılar için gizlilik sayfalarına birer cümle koyar (2 Ocak 2027).

`hukuk_tasarim.uygula` her gizlilik sayfasında çağırır; cümle zaten varsa yeniden eklemez, o yüzden `*_hukuk.py` betikleri yeniden koşsa da kalır.
Doğruluğu: ad, imza, kelime ve skor bağlantının `#` sonrasında durur; tarayıcı bu bölümü sunucuya göndermez, site.js ölçüme de katmaz.
"""
import re

# slug: (cümlenin arkasına geleceği madde, baştan sayılır: h1/h2/p/li; dil -> cümle)
CUMLE = {
"casebound": (6, {
 "tr": "Arkadaş vakasında yazdığınız adlar yalnız cihazınızda ve sizin gönderdiğiniz bağlantıda durur; bize gelmez.",
 "en": "Names you type for a friends’ case stay on your device and in the link you send; we never receive them.",
 "de": "Namen, die Sie für einen Freundesfall eingeben, bleiben auf Ihrem Gerät und in dem Link, den Sie senden; wir erhalten sie nie.",
 "es": "Los nombres que escribe para un caso entre amigos se quedan en su dispositivo y en el enlace que envía; nunca los recibimos.",
 "fr": "Les noms saisis pour une affaire entre amis restent sur votre appareil et dans le lien que vous envoyez ; nous ne les recevons jamais.",
 "it": "I nomi che scrivi per un caso tra amici restano sul tuo dispositivo e nel link che invii; noi non li riceviamo mai.",
 "pt": "Os nomes que você digita em um caso entre amigos ficam no seu dispositivo e no link que você envia; nós nunca os recebemos.",
 "nl": "Namen die je voor een vriendenzaak invoert, blijven op je apparaat en in de link die je verstuurt; wij ontvangen ze nooit.",
 "pl": "Imiona wpisane w sprawie dla przyjaciół pozostają na Twoim urządzeniu i w wysyłanym linku; nigdy ich nie otrzymujemy.",
 "ru": "Имена, введённые для дела с друзьями, остаются на вашем устройстве и в ссылке, которую вы отправляете; мы их не получаем.",
 "id": "Nama yang Anda ketik untuk kasus teman tetap berada di perangkat Anda dan di tautan yang Anda kirim; kami tidak pernah menerimanya.",
 "vi": "Tên bạn nhập cho vụ án bạn bè chỉ nằm trên thiết bị của bạn và trong liên kết bạn gửi; chúng tôi không bao giờ nhận được.",
 "ja": "友だちの事件に入力した名前は、お使いの端末とあなたが送るリンクの中だけに残り、当方には届きません。",
 "ko": "친구 사건에 입력한 이름은 사용자의 기기와 사용자가 보내는 링크에만 남으며, 저희에게 전송되지 않습니다.",
 "zh": "您在好友案件中输入的名字只保存在您的设备上和您发送的链接里，我们不会收到。",
}),
"griddleroad": (5, {
 "tr": "Tarifinize yazdığınız ad ve imza yalnız cihazınızda ve sizin gönderdiğiniz bağlantıda durur; bize gelmez.",
 "en": "The recipe name and signature you type stay on your device and in the link you send; we never receive them.",
}),
"fiber-oceans": (7, {
 "tr": "Yarış ya da deniz bağlantısına yazdığın adlar yalnız gönderdiğin bağlantıda durur, bize gelmez. Game Center arkadaş listen cihazından çıkmaz.",
 "en": "The names you add to a race or sea link stay in the link you send and never reach us. Your Game Center friends list never leaves your device.",
 "de": "Namen, die du einem Renn- oder Meer-Link hinzufügst, bleiben in dem Link, den du sendest, und erreichen uns nie. Deine Game-Center-Freundesliste verlässt dein Gerät nicht.",
 "es": "Los nombres que añades a un enlace de carrera o de mar se quedan en el enlace que envías y nunca nos llegan. Tu lista de amigos de Game Center no sale de tu dispositivo.",
 "fr": "Les noms que tu ajoutes à un lien de course ou de mer restent dans le lien que tu envoies et ne nous parviennent jamais. Ta liste d’amis Game Center ne quitte pas ton appareil.",
 "it": "I nomi che aggiungi a un link di gara o di mare restano nel link che invii e non arrivano mai a noi. La tua lista di amici di Game Center non lascia il tuo dispositivo.",
 "pt": "Os nomes que você coloca em um link de corrida ou de mar ficam no link que você envia e nunca chegam até nós. Sua lista de amigos do Game Center não sai do seu dispositivo.",
 "nl": "Namen die je aan een race- of zeelink toevoegt, blijven in de link die je verstuurt en bereiken ons nooit. Je Game Center-vriendenlijst verlaat je apparaat niet.",
 "pl": "Imiona dodane do linku z wyścigiem lub morzem pozostają w wysyłanym linku i nigdy do nas nie trafiają. Twoja lista znajomych z Game Center nie opuszcza urządzenia.",
 "ru": "Имена, которые ты добавляешь в ссылку на гонку или море, остаются в отправленной ссылке и не попадают к нам. Список друзей Game Center не покидает твоё устройство.",
 "id": "Nama yang kamu tambahkan ke tautan balapan atau laut tetap di tautan yang kamu kirim dan tidak pernah sampai ke kami. Daftar teman Game Center-mu tidak keluar dari perangkatmu.",
 "vi": "Tên bạn thêm vào liên kết cuộc đua hoặc vùng biển chỉ nằm trong liên kết bạn gửi và không bao giờ đến chúng tôi. Danh sách bạn bè Game Center không rời khỏi thiết bị của bạn.",
 "ja": "レースや海のリンクに入れた名前は、あなたが送るリンクの中だけに残り、私たちには届きません。Game Centerの友だちリストが端末の外に出ることはありません。",
 "ko": "경주나 바다 링크에 넣은 이름은 네가 보내는 링크에만 남고 우리에게 오지 않아. Game Center 친구 목록은 기기 밖으로 나가지 않아.",
 "zh": "你在比赛或海域链接里填写的名字只留在你发送的链接中，不会传给我们。你的 Game Center 好友列表不会离开你的设备。",
}),
"kokofactory": (5, {
 "tr": "Çikolatanı arkadaşına yollarsan çikolatanın adı ve istersen eklediğin imza yalnız paylaştığın bağlantının içinde gider; bize, sitemize ya da ölçüm hizmetlerine gönderilmez.",
 "en": "If you send your chocolate to a friend, its name and your optional signature travel only inside the link you share; they are not sent to us, our website or our analytics services.",
 "de": "Wenn du deine Schokolade an einen Freund schickst, reisen ihr Name und deine optionale Unterschrift nur in dem Link, den du teilst; sie werden weder an uns noch an unsere Website oder unsere Analysedienste gesendet.",
 "fr": "Si tu envoies ton chocolat à un ami, son nom et ta signature facultative voyagent uniquement dans le lien que tu partages ; ils ne sont envoyés ni à nous, ni à notre site, ni à nos services de mesure.",
 "es": "Si envías tu chocolate a un amigo, su nombre y tu firma opcional viajan solo dentro del enlace que compartes; no se envían a nosotros, ni a nuestra web, ni a nuestros servicios de análisis.",
 "pt": "Se você envia seu chocolate a um amigo, o nome dele e sua assinatura opcional vão apenas dentro do link que você compartilha; não são enviados a nós, ao nosso site nem aos nossos serviços de análise.",
 "it": "Se mandi il tuo cioccolato a un amico, il suo nome e la tua firma facoltativa viaggiano solo dentro il link che condividi; non vengono inviati a noi, al nostro sito o ai nostri servizi di analisi.",
 "ja": "チョコを友だちに送ると、チョコの名前と任意の署名は共有するリンクの中だけで届きます。私たち、私たちのサイト、解析サービスには送信されません。",
 "ko": "초콜릿을 친구에게 보내면 초콜릿 이름과 선택해서 넣은 서명은 공유하는 링크 안에만 담깁니다. 저희나 저희 웹사이트, 분석 서비스로는 전송되지 않습니다.",
 "zh-Hant": "把巧克力送給朋友時，它的名字和你選填的簽名只會放在你分享的連結裡，不會傳給我們、我們的網站或分析服務。",
 "hi": "अगर आप अपनी चॉकलेट किसी दोस्त को भेजते हैं, तो उसका नाम और आपका वैकल्पिक हस्ताक्षर सिर्फ़ आपके साझा किए गए लिंक के अंदर जाते हैं; वे हमें, हमारी वेबसाइट या हमारी एनालिटिक्स सेवाओं को नहीं भेजे जाते।",
 "id": "Jika kamu mengirim cokelatmu ke teman, namanya dan tanda tangan opsionalmu hanya ada di dalam tautan yang kamu bagikan; tidak dikirim ke kami, situs kami, atau layanan analitik kami.",
}),
"dugum": (6, {
 "tr": "Arkadaşına sorduğun kelime yalnız paylaştığın bağlantının içinde durur; bize gönderilmez.",
 "en": "A word you ask a friend to guess stays inside the link you share; it is not sent to us.",
 "de": "Ein Wort, das du einen Freund erraten lässt, bleibt in dem Link, den du teilst; es wird nicht an uns gesendet.",
 "es": "La palabra que le propones a un amigo se queda dentro del enlace que compartes; no se nos envía.",
 "fr": "Le mot que tu fais deviner à un ami reste dans le lien que tu partages ; il ne nous est pas envoyé.",
 "it": "La parola che fai indovinare a un amico resta nel link che condividi; non viene inviata a noi.",
 "pt": "A palavra que você pede para um amigo adivinhar fica dentro do link que você compartilha; ela não é enviada para nós.",
 "nl": "Een woord dat je een vriend laat raden, blijft in de link die je deelt; het wordt niet naar ons gestuurd.",
 "pl": "Słowo, które zadajesz znajomemu, pozostaje w udostępnianym linku; nie jest do nas wysyłane.",
 "ru": "Слово, которое ты загадываешь другу, остаётся внутри отправленной ссылки; нам оно не передаётся.",
 "id": "Kata yang kamu minta ditebak temanmu tetap berada di dalam tautan yang kamu bagikan; kata itu tidak dikirim ke kami.",
 "vi": "Từ bạn đố bạn bè chỉ nằm trong liên kết bạn chia sẻ; nó không được gửi cho chúng tôi.",
 "ja": "友だちに出題した言葉は、共有するリンクの中だけに残り、私たちには送信されません。",
 "ko": "친구에게 낸 단어는 공유하는 링크 안에만 있으며 저희에게 전송되지 않습니다.",
 "zh": "你出给好友猜的单词只保存在你分享的链接里，不会发送给我们。",
}),
"magnethaul": (9, {
 "tr": "Arkadaş yarışı bağlantısında yalnız saha ve puan vardır; adınız ya da cihaz bilginiz yoktur.",
 "en": "A friend race link holds only the field and the score, never your name or device details.",
 "de": "Ein Link zum Freundesrennen enthält nur das Feld und die Punktzahl, nie Ihren Namen oder Gerätedaten.",
 "es": "Un enlace de carrera entre amigos contiene solo el campo y la puntuación, nunca su nombre ni datos del dispositivo.",
 "fr": "Un lien de course entre amis contient uniquement le terrain et le score, jamais votre nom ni des informations sur votre appareil.",
 "it": "Un link di gara tra amici contiene solo il campo e il punteggio, mai il tuo nome o i dati del dispositivo.",
 "pt": "Um link de corrida entre amigos contém apenas o campo e a pontuação, nunca seu nome ou dados do dispositivo.",
 "nl": "Een link voor een vriendenrace bevat alleen het veld en de score, nooit je naam of apparaatgegevens.",
 "pl": "Link do wyścigu ze znajomym zawiera tylko pole i wynik, nigdy Twoje imię ani dane urządzenia.",
 "ru": "Ссылка на гонку с другом содержит только поле и счёт и никогда не содержит ваше имя или данные устройства.",
 "id": "Tautan balapan teman hanya berisi arena dan skor, tidak pernah nama atau detail perangkat Anda.",
 "vi": "Liên kết đua với bạn bè chỉ chứa khu vực và điểm số, không bao giờ có tên hay thông tin thiết bị của bạn.",
 "ja": "友だちレースのリンクに含まれるのはフィールドとスコアだけで、お名前や端末情報は含まれません。",
 "ko": "친구 경주 링크에는 구역과 점수만 들어 있으며, 이름이나 기기 정보는 들어 있지 않습니다.",
 "zh": "好友比赛链接只包含场地和分数，绝不包含您的姓名或设备信息。",
}),
"kacakaslan": (23, {
 "tr": "Parkur bağlantısı parkuru, o parkurdaki koşunuzu, kuranın ve gönderenin rastgele numarasını, yazdıysanız parkurun adını ve adınızı taşır. Bunlar bağlantının içinde kalır, bize gönderilmez.",
 "en": "A course link carries the course, your run on it, random numbers for its maker and sender and, if you typed them, the course name and your name. All of this stays inside the link and is not sent to us.",
 "de": "Ein Parcours-Link enthält den Parcours, deinen Lauf darauf, Zufallsnummern für Ersteller und Absender und, falls du sie eingegeben hast, den Namen des Parcours und deinen Namen. All das bleibt im Link und wird nicht an uns gesendet.",
 "es": "Un enlace de circuito contiene el circuito, tu carrera en él, números aleatorios de quien lo creó y de quien lo envía y, si los escribiste, el nombre del circuito y tu nombre. Todo esto se queda dentro del enlace y no se nos envía.",
 "fr": "Un lien de parcours contient le parcours, ta course dessus, des numéros aléatoires pour son créateur et son expéditeur et, si tu les as saisis, le nom du parcours et ton nom. Tout cela reste dans le lien et ne nous est pas envoyé.",
 "it": "Un link del percorso contiene il percorso, la tua corsa, numeri casuali per chi lo ha creato e per chi lo invia e, se li hai scritti, il nome del percorso e il tuo nome. Tutto questo resta nel link e non viene inviato a noi.",
 "pt": "Um link de percurso contém o percurso, a sua corrida nele, números aleatórios de quem o criou e de quem o envia e, se você os digitou, o nome do percurso e o seu nome. Tudo isso fica dentro do link e não é enviado para nós.",
 "nl": "Een parcourslink bevat het parcours, jouw run erop, willekeurige nummers voor de maker en de afzender en, als je die hebt ingevuld, de naam van het parcours en je naam. Dit alles blijft in de link en wordt niet naar ons gestuurd.",
 "pl": "Link do toru zawiera tor, Twój bieg na nim, losowe numery twórcy i nadawcy oraz, jeśli je wpiszesz, nazwę toru i Twoje imię. Wszystko to pozostaje w linku i nie jest do nas wysyłane.",
 "ru": "Ссылка на трассу содержит саму трассу, ваш забег по ней, случайные номера создателя и отправителя и, если вы их ввели, название трассы и ваше имя. Всё это остаётся внутри ссылки и нам не передаётся.",
 "id": "Tautan lintasan berisi lintasannya, larimu di lintasan itu, nomor acak pembuat dan pengirimnya, serta nama lintasan dan namamu jika kamu mengetiknya. Semua ini tetap di dalam tautan dan tidak dikirim ke kami.",
 "vi": "Liên kết đường chạy chứa đường chạy, lượt chạy của bạn trên đó, số ngẫu nhiên của người tạo và người gửi, cùng tên đường chạy và tên của bạn nếu bạn đã nhập. Tất cả chỉ nằm trong liên kết và không được gửi cho chúng tôi.",
 "ja": "コースのリンクに含まれるのは、コース、そのコースでのお客様の走り、作成者と送信者のランダムな番号、入力した場合はコース名とお名前です。これらはリンクの中だけに残り、当方には送信されません。",
 "ko": "코스 링크에는 코스, 그 코스에서의 달리기 기록, 만든 사람과 보낸 사람의 무작위 번호, 그리고 입력한 경우 코스 이름과 본인 이름이 담깁니다. 이 내용은 모두 링크 안에만 있으며 저희에게 전송되지 않습니다.",
 "zh": "赛道链接包含赛道本身、你在赛道上的跑步记录、制作者和发送者的随机编号，以及你填写过的赛道名称和你的名字。这些内容只保存在链接里，不会发送给我们。",
}),
"thunder-rods": (21, {
 "tr": "Beste bağlantısı besteyi, yakalama sonucunuzu, besteleyenin ve gönderenin rastgele numarasını, yazdıysanız bestenin adını ve takma adınızı taşır. Bunlar bağlantının içinde kalır, bize gönderilmez.",
 "en": "A composed-storm link carries the storm, your catch result, random numbers for its composer and sender and, if you typed them, the storm’s name and your nickname. All of this stays inside the link and is not sent to us.",
 "de": "Ein Link zu einem komponierten Sturm enthält den Sturm, dein Fangergebnis, Zufallsnummern für Komponist und Absender und, falls du sie eingegeben hast, den Namen des Sturms und deinen Spitznamen. All das bleibt im Link und wird nicht an uns gesendet.",
 "es": "Un enlace de tormenta compuesta contiene la tormenta, tu resultado, números aleatorios de quien la compuso y de quien la envía y, si los escribiste, el nombre de la tormenta y tu apodo. Todo esto se queda dentro del enlace y no se nos envía.",
 "fr": "Un lien d’orage composé contient l’orage, ton résultat, des numéros aléatoires pour son compositeur et son expéditeur et, si tu les as saisis, le nom de l’orage et ton pseudo. Tout cela reste dans le lien et ne nous est pas envoyé.",
 "it": "Un link di una tempesta composta contiene la tempesta, il tuo risultato, numeri casuali per chi l’ha composta e per chi la invia e, se li hai scritti, il nome della tempesta e il tuo soprannome. Tutto questo resta nel link e non viene inviato a noi.",
 "pt": "Um link de tempestade composta contém a tempestade, o seu resultado, números aleatórios de quem a compôs e de quem a envia e, se você os digitou, o nome da tempestade e o seu apelido. Tudo isso fica dentro do link e não é enviado para nós.",
 "nl": "Een link naar een gecomponeerde storm bevat de storm, je vangresultaat, willekeurige nummers voor de componist en de afzender en, als je die hebt ingevuld, de naam van de storm en je bijnaam. Dit alles blijft in de link en wordt niet naar ons gestuurd.",
 "pl": "Link do skomponowanej burzy zawiera burzę, Twój wynik, losowe numery kompozytora i nadawcy oraz, jeśli je wpiszesz, nazwę burzy i Twój pseudonim. Wszystko to pozostaje w linku i nie jest do nas wysyłane.",
 "ru": "Ссылка на сочинённую грозу содержит саму грозу, ваш результат, случайные номера автора и отправителя и, если вы их ввели, название грозы и ваш псевдоним. Всё это остаётся внутри ссылки и нам не передаётся.",
 "id": "Tautan badai gubahan berisi badainya, hasil tangkapanmu, nomor acak penggubah dan pengirimnya, serta nama badai dan nama panggilanmu jika kamu mengetiknya. Semua ini tetap di dalam tautan dan tidak dikirim ke kami.",
 "vi": "Liên kết cơn bão tự soạn chứa cơn bão, kết quả bắt sét của bạn, số ngẫu nhiên của người soạn và người gửi, cùng tên cơn bão và biệt danh của bạn nếu bạn đã nhập. Tất cả chỉ nằm trong liên kết và không được gửi cho chúng tôi.",
 "ja": "作ったストームのリンクに含まれるのは、ストーム、お客様のキャッチ結果、作曲者と送信者のランダムな番号、入力した場合はストーム名とニックネームです。これらはリンクの中だけに残り、当方には送信されません。",
 "ko": "직접 만든 폭풍 링크에는 폭풍, 이용자의 잡기 결과, 만든 사람과 보낸 사람의 무작위 번호, 그리고 입력한 경우 폭풍 이름과 별명이 담깁니다. 이 내용은 모두 링크 안에만 있으며 저희에게 전송되지 않습니다.",
 "zh": "自编风暴链接包含风暴本身、你的捕捉结果、编排者和发送者的随机编号，以及你填写过的风暴名称和你的昵称。这些内容只保存在链接里，不会发送给我们。",
}),
}
MADDE = re.compile(r"<(h1|h2|h3|p|li)\b[^>]*>.*?</\1>", re.S)


def ekle(s, slug):
    if slug not in CUMLE:
        return s
    sira, t = CUMLE[slug]

    def bolum(m):
        b = m.group(0)
        if 'class="baglanti"' in b or m.group(1) not in t:
            return b
        x = list(MADDE.finditer(b))[sira]
        return b[:x.end()] + f'\n<{x.group(1)} class="baglanti">{t[m.group(1)]}</{x.group(1)}>' + b[x.end():]
    return re.sub(r'<section\b[^>]*\bid="([^"]+)".*?</section>', bolum, s, flags=re.S)
