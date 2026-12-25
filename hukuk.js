// Gizlilik, destek ve şartlar sayfaları: tek dil göster, içindekiler ve destek akordeonu kur.
// Dil sırası: adresteki çapa (#en, #pt-BR), tarayıcı dili, İngilizce, sayfadaki ilk dil. İzleme ya da çerez yok.
(function () {
  var kok = document.documentElement;
  kok.classList.add("js", "h-bekle");
  document.addEventListener("DOMContentLoaded", function () {
    try { kur(); } finally { kok.classList.remove("h-bekle"); }
  });

  function kur() {
    var kutular = [].slice.call(document.querySelectorAll(".h-dil"));
    if (!kutular.length) return;
    var asilBaslik = document.title;
    var destek = document.body.classList.contains("h-support");
    kutular.forEach(function (k) { destek ? akordeon(k) : icindekiler(k); });

    function dileGore(kod) {
      kod = kod.toLowerCase();
      if (/^zh-(tw|hk|mo|hant)/.test(kod)) kod = "zh-hant";
      var ana = kod.split("-")[0];
      return kutular.filter(function (k) { return k.dataset.dil.toLowerCase() === kod; })[0] ||
             kutular.filter(function (k) { return k.dataset.dil.toLowerCase().split("-")[0] === ana; })[0];
    }
    // Çapa bir dilse o dili, bölüm içindeki bir yerse onun dilini bulur.
    function capadan() {
      var id = decodeURIComponent(location.hash.slice(1));
      if (!id) return null;
      var el = document.getElementById(id), kutu = el && el.closest(".h-dil");
      if (kutu) return { kutu: kutu, el: /^[a-z]{2}(-\w+)?$/.test(id) ? null : el };
      kutu = /^[a-z]{2}(-\w+)?$/i.test(id) && dileGore(id);
      return kutu ? { kutu: kutu } : null;
    }
    function goster(kutu) {
      var dil = kutu.dataset.dil, bolum = kutu.querySelector("section");
      kutular.forEach(function (k) { k.hidden = k !== kutu; });
      kok.lang = bolum.lang || dil;
      var h1 = kutu.querySelector("h1");
      document.title = h1 ? h1.textContent : asilBaslik;
      document.querySelector(".h-kod").textContent = dil.split("-")[0].toUpperCase();
      var ana = dil.split("-")[0];
      document.querySelector(".marka").href = ana === "tr" ? "/" : "/" + (ana === "hi" ? "en" : ana) + "/"; // sitenin Hintçesi yok
      document.querySelectorAll(".dil li a").forEach(function (a) {
        if (a.getAttribute("href") === "#" + dil) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
      });
    }

    var c = capadan(), ilk = c && c.kutu;
    (navigator.languages || [navigator.language || "en"]).forEach(function (l) { ilk = ilk || dileGore(l); });
    goster(ilk || dileGore("en") || kutular[0]);
    git(c);
    // Tarayıcı çapaya yükleme bitene dek kendisi de kaydırır; son söz bizde olsun.
    addEventListener("load", function () { setTimeout(function () { git(c); }, 0); });

    function git(c) {
      if (!c) return;
      requestAnimationFrame(function () { c.el ? c.el.scrollIntoView({ behavior: "instant" }) : scrollTo({ top: 0, behavior: "instant" }); });
    }
    addEventListener("hashchange", function () {
      var c = capadan();
      if (!c) return;
      goster(c.kutu); git(c);
      document.querySelector(".dil").open = false;
    });
    document.addEventListener("click", function (o) {
      var menu = document.querySelector(".dil"), a = o.target.closest && o.target.closest("a");
      if (menu.open && !menu.contains(o.target)) menu.open = false;
      if (a && menu.contains(a) && a.hash === location.hash) menu.open = false;
      // Metin içindeki çapasız "../privacy/" bağlantısı okunan dilde açılsın.
      if (a && a.closest("section") && a.origin === location.origin && !a.hash && /\/(privacy|support|terms)\/$/.test(a.pathname))
        a.hash = a.closest(".h-dil").dataset.dil;
    });
  }

  function icindekiler(kutu) {
    var bolum = kutu.querySelector("section"), h = bolum.querySelectorAll("h2");
    if (h.length < 4) return;
    var d = document.createElement("details"), s = document.createElement("summary"), ul = document.createElement("ul");
    d.className = "h-ic"; s.textContent = kutu.dataset.ic;
    d.open = matchMedia("(min-width:961px)").matches;
    h.forEach(function (b, i) {
      b.id = b.id || "b-" + kutu.dataset.dil + "-" + (i + 1);
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = "#" + b.id; a.textContent = b.textContent;
      a.addEventListener("click", function () { if (!matchMedia("(min-width:961px)").matches) d.open = false; });
      li.appendChild(a); ul.appendChild(li);
    });
    d.append(s, ul);
    kutu.insertBefore(d, bolum);
    kutu.classList.add("h-iki");
    if (!("IntersectionObserver" in window)) return;
    var g = new IntersectionObserver(function (l) {
      l.forEach(function (x) {
        if (!x.isIntersecting) return;
        ul.querySelectorAll("a").forEach(function (a) {
          if (a.hash === "#" + x.target.id) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-70px 0px -75% 0px" });
    h.forEach(function (b) { g.observe(b); });
  }

  // Destek: her soru (.card ya da h2 + altındakiler) açılır satır olur.
  function akordeon(kutu) {
    var bolum = kutu.querySelector("section");
    [].slice.call(bolum.querySelectorAll("h2")).forEach(function (b) {
      var kart = b.closest(".card"), ic = [], n = b.nextElementSibling;
      while (n && n.tagName !== "H2" && !(n.classList.contains("card") && !kart)) { ic.push(n); n = n.nextElementSibling; }
      if (!ic.length) return; // "Sık sorulanlar" gibi ara başlık
      var d = document.createElement("details"), s = document.createElement("summary"), y = document.createElement("div");
      d.className = "h-soru"; s.innerHTML = b.innerHTML;
      ic.forEach(function (x) { y.appendChild(x); });
      d.append(s, y);
      (kart || b).replaceWith(d);
    });
    // Giriş yazısı yoksa ilk satır iletişim bilgisidir; açık gelsin.
    var ilk = bolum.querySelector("h1 + .h-soru");
    if (ilk) ilk.open = true;
  }
})();
