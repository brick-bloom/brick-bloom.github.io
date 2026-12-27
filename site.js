// Tarayıcı dili sayfa dilinden farklıysa ve o dilde sayfa varsa küçük bir öneri gösterir. Otomatik yönlendirme yapmaz.
(function () {
  var o = window.DIL_ONERI || {}, kutu = document.getElementById("dil-oneri");
  if (!kutu) return;
  try { if (localStorage.getItem("dil-oneri-kapali")) return; } catch (e) {}
  var sayfa = document.documentElement.lang;
  var tercih = (navigator.languages || [navigator.language || ""]).map(function (l) { return l.slice(0, 2).toLowerCase(); });
  for (var i = 0; i < tercih.length; i++) {
    if (tercih[i] === sayfa) return;
    var h = o[tercih[i]];
    if (h) {
      var a = document.createElement("a"); a.href = h.url + location.hash; a.textContent = h.metin + " →"; a.lang = tercih[i];
      var x = document.createElement("button"); x.type = "button"; x.textContent = "×"; x.setAttribute("aria-label", "Close");
      x.onclick = function () { kutu.hidden = true; try { localStorage.setItem("dil-oneri-kapali", "1"); } catch (e) {} };
      kutu.appendChild(a); kutu.appendChild(x); kutu.hidden = false; return;
    }
  }
})();

(function () {
  var hareketsiz = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var betik = document.querySelector("script[data-kapat]");
  var kapatYazi = betik ? betik.getAttribute("data-kapat") : "Close";

  // Kaydırınca belirme
  var belir = document.querySelectorAll(".belir");
  if ("IntersectionObserver" in window && !hareketsiz) {
    var g = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("gorunur"); g.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    belir.forEach(function (el) { g.observe(el); });
  } else belir.forEach(function (el) { el.classList.add("gorunur"); });

  // Kart video önizlemesi: masaüstünde üzerine gelince, dokunmatikte dokununca oynar
  document.querySelectorAll(".onizleme").forEach(function (k) {
    var v = k.querySelector("video");
    function oynat() { if (!v.src) v.src = v.getAttribute("data-src"); k.classList.add("oynuyor"); var p = v.play(); if (p) p.catch(function () {}); }
    function durdur() { v.pause(); k.classList.remove("oynuyor"); }
    var kart = k.closest(".kart");
    if (window.matchMedia("(hover: hover)").matches) {
      kart.addEventListener("mouseenter", oynat); kart.addEventListener("mouseleave", durdur);
    }
    k.addEventListener("click", function () { v.paused ? oynat() : durdur(); });
  });

  // Ekran görüntüsü görüntüleyici
  var gruplar = document.querySelectorAll(".galeri, .serit");
  if (gruplar.length) {
    var kutu = document.createElement("div");
    kutu.className = "bakici"; kutu.hidden = true; kutu.setAttribute("role", "dialog"); kutu.setAttribute("aria-modal", "true");
    kutu.innerHTML = '<button class="b-kapat" type="button">×</button><button class="b-onceki" type="button" aria-label="‹">‹</button><img alt=""><button class="b-sonraki" type="button" aria-label="›">›</button>';
    kutu.querySelector(".b-kapat").setAttribute("aria-label", kapatYazi);
    document.body.appendChild(kutu);
    var resim = kutu.querySelector("img"), liste = [], i = 0, onceki = null;
    function goster(n) { i = (n + liste.length) % liste.length; resim.src = liste[i].src; resim.alt = liste[i].alt; }
    function ac(l, n) { liste = l; onceki = document.activeElement; goster(n); kutu.hidden = false; document.body.style.overflow = "hidden"; kutu.querySelector(".b-kapat").focus(); }
    function kapat() { kutu.hidden = true; document.body.style.overflow = ""; if (onceki) onceki.focus(); }
    gruplar.forEach(function (gr) {
      var res = Array.prototype.slice.call(gr.querySelectorAll("img"));
      res.forEach(function (r, n) {
        r.tabIndex = 0; r.style.cursor = "zoom-in";
        r.addEventListener("click", function () { ac(res, n); });
        r.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); ac(res, n); } });
      });
    });
    kutu.querySelector(".b-kapat").onclick = kapat;
    kutu.querySelector(".b-onceki").onclick = function () { goster(i - 1); };
    kutu.querySelector(".b-sonraki").onclick = function () { goster(i + 1); };
    kutu.addEventListener("click", function (e) { if (e.target === kutu) kapat(); });
    document.addEventListener("keydown", function (e) {
      if (kutu.hidden) return;
      if (e.key === "Escape") kapat(); else if (e.key === "ArrowLeft") goster(i - 1); else if (e.key === "ArrowRight") goster(i + 1);
    });
    var x0 = null;
    kutu.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    kutu.addEventListener("touchend", function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) goster(i + (dx < 0 ? 1 : -1)); x0 = null; });
  }

  // Telefonda, ana indirme düğmesi görünmeyince alttaki sabit çubuk
  var cubuk = document.getElementById("yapiskan"), ana = document.getElementById("ana-indir");
  if (cubuk && ana && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { cubuk.hidden = es[0].isIntersecting || es[0].boundingClientRect.top > 0; }).observe(ana);
  }
})();

// Ziyaret istatistikleri: onay çubuğu ve tıklama olayları (Google Analytics)
(function () {
  if (!window.gtag) return;
  function olay(ad, p) { p = p || {}; p.transport_type = "beacon"; gtag("event", ad, p); }

  var m = window.OLCUM, secim = null;
  try { secim = localStorage.getItem("olcum"); } catch (e) {}
  if (m && !secim) {
    var c = document.createElement("div");
    c.className = "olcum"; c.setAttribute("role", "region"); c.setAttribute("aria-label", "Analytics");
    var p = document.createElement("p"); p.textContent = m.olcum; c.appendChild(p);
    [["evet", m.tamam], ["hayir", m.hayir]].forEach(function (d) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = d[1]; b.className = "o-" + d[0];
      b.onclick = function () {
        try { localStorage.setItem("olcum", d[0]); } catch (e) {}
        gtag("consent", "update", { analytics_storage: d[0] === "evet" ? "granted" : "denied" });
        c.remove();
      };
      c.appendChild(b);
    });
    document.body.appendChild(c);
  }

  function konum(el) {
    if (el.closest("#yapiskan")) return "yapiskan";
    if (el.closest("#ana-indir")) return "oyun_sayfasi";
    if (el.closest(".vitrin")) return "vitrin";
    if (el.closest(".kart")) return "kart";
    if (el.closest(".mini-izgara")) return "diger_oyunlar";
    return "diger";
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (a) {
      var y = a.pathname.match(/^\/([^\/]+)\/i\/([^\/]+)\/?$/);
      if (y) return olay("indir_tikla", { oyun: y[1], kaynak: y[2], konum: konum(a) });
      if (a.closest(".dil ul")) return olay("dil_sec", { dil: a.getAttribute("hreflang") });
      if (a.closest("#dil-oneri")) return olay("dil_oneri", { dil: a.lang });
      if (a.classList.contains("d-kart")) return olay("duvar_indir", { oyun: a.getAttribute("data-oyun"), dosya: a.getAttribute("download") });
      if (a.closest(".sosyal")) return olay("sosyal_tikla", { ag: a.getAttribute("aria-label") || a.textContent });
    }
    var on = e.target.closest && e.target.closest(".onizleme");
    if (on) { var k = on.closest(".kart"); olay("video_onizleme", { oyun: k ? k.id : "" }); }
    if (e.target.matches && e.target.matches(".galeri img, .serit img")) olay("ekran_ac", { sira: Array.prototype.indexOf.call(e.target.closest(".galeri, .serit").querySelectorAll("img"), e.target) + 1 });
  }, true);
})();

// Günlük bulmaca kartlarında seri: ilerleme bu tarayıcıda (gunluk.js yazar)
(function () {
  var d = new Date(), no = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(2026, 11, 22)) / 864e5) + 1;
  document.querySelectorAll(".g-seri").forEach(function (y) {
    var s = null; try { s = JSON.parse(localStorage.getItem("gunluk-" + y.getAttribute("data-tur") + "-seri")); } catch (e) {}
    if (!s || !s.seri || s.son < no - 1) return;
    y.textContent = (s.son === no ? "✓ " + y.getAttribute("data-tamam") + " · " : "") + "🔥 " + y.getAttribute("data-gun").replace("{n}", s.seri);
    if (s.son !== no) y.title = y.getAttribute("data-bekliyor");
    y.hidden = false;
  });
})();

// Çevrimdışı açılış (sw.js) ve ana ekrana ekleme
(function () {
  if (!("serviceWorker" in navigator) || !/^(https:|http:\/\/(localhost|127\.))/.test(location.href)) return;
  window.addEventListener("load", function () {
    navigator.serviceWorker.register("/sw.js").then(function () { return navigator.serviceWorker.ready; }).then(function (k) {
      if (navigator.serviceWorker.controller || !k.active) return;
      // İlk ziyarette bu sayfa işçiden geçmedi; açılan sayfayı ve parçalarını ona bildir.
      var l = performance.getEntriesByType("resource").map(function (r) { return r.name; });
      k.active.postMessage({ sakla: [location.href.split("#")[0]].concat(l) });
    }).catch(function () {});
  });
  var kutu = document.querySelector(".ekle"); if (!kutu) return;
  if (matchMedia("(display-mode: standalone)").matches || navigator.standalone) return;
  var dugme = kutu.querySelector("button"), istem = null;
  function olay(ad) { if (window.gtag) gtag("event", ad); }
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); istem = e; kutu.hidden = false; });
  window.addEventListener("appinstalled", function () { kutu.hidden = true; olay("ana_ekrana_eklendi"); });
  var u = navigator.userAgent, ios = /iPhone|iPad/.test(u) || (/Macintosh/.test(u) && navigator.maxTouchPoints > 1);
  if (ios && /Safari/.test(u) && !/CriOS|FxiOS|EdgiOS/.test(u)) kutu.hidden = false;
  dugme.addEventListener("click", function () {
    olay("ana_ekran_tikla");
    if (istem) { istem.prompt(); istem = null; kutu.hidden = true; }
    else { kutu.querySelector(".ekle-ios").hidden = false; dugme.hidden = true; }
  });
})();

// Rozetler: yalnız bu tarayıcıda durur. nisanVer(ad) ilk kazanışta küçük bir bildirim gösterir.
(function () {
  var b = document.querySelector("script[data-nisan]"), v = {};
  try { v = JSON.parse(localStorage.getItem("nisan")) || {}; } catch (e) {}
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function ver(ad, sessiz) {
    if (v[ad]) return; v[ad] = Date.now();
    try { localStorage.setItem("nisan", JSON.stringify(v)); } catch (e) { return; }
    if (window.gtag) gtag("event", "rozet", { rozet: ad });
    if (sessiz || !b) return;
    var a = document.querySelector(".nisan-yeni") || document.createElement("a");
    a.className = "nisan-yeni"; a.href = b.getAttribute("data-nisan-yol"); a.textContent = "🏅 " + b.getAttribute("data-nisan") + " →"; a.setAttribute("role", "status");
    document.body.appendChild(a); clearTimeout(a.z); a.z = setTimeout(function () { a.remove(); }, 7000);
  }
  function seriler(sessiz) {
    ["vaka", "tac", "nono", "sudoku", "ikili", "kopru"].forEach(function (t) {
      var s = oku("gunluk-" + t + "-seri"); if (!s || !s.seri) return;
      ver(t, sessiz); if (s.seri >= 3) ver("seri3", sessiz); if (s.seri >= 7) ver("seri7", sessiz);
    });
  }
  window.nisanVer = function (ad) { ver(ad); seriler(); };
  seriler(true); // rozetlerden önce çözülmüş bulmacalar da sayılsın
  var y = location.pathname.match(/([^\/]+)\/demo\/$/), d = document.getElementById("d-oyna");
  if (y && d) d.addEventListener("click", function () {
    var l = oku("denenen") || []; if (l.indexOf(y[1]) < 0) l.push(y[1]);
    try { localStorage.setItem("denenen", JSON.stringify(l)); } catch (e) {}
    if (l.length >= 3) ver("deneme");
  });
})();

// Tarihler ziyaretçinin dilinde yazılır (betik kapalıysa 2027-01-31 biçiminde kalır).
document.querySelectorAll("time[data-yerel]").forEach(function (t) {
  t.textContent = new Date(t.dateTime + "T12:00:00").toLocaleDateString(document.documentElement.lang, { day: "numeric", month: "long", year: "numeric" });
});
