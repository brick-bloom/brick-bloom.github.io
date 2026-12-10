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
