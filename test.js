// "Hangi oyun sana göre?" testi. Sayfa window.TEST verir: {sorular, puan, adlar, paylas, m}. Sonuç kartları sayfada gizli durur.
(function () {
  "use strict";
  var T = window.TEST, m = T.m, cevap = [], i = 0;
  function $(x) { return document.getElementById(x); }
  function olay(ad, ek) { if (window.gtag) gtag("event", ad, Object.assign({ transport_type: "beacon" }, ek)); }
  function ciz(odak) {
    var s = T.sorular[i], k = $("t-secenek");
    $("t-sayi").textContent = m.soru.replace("{i}", i + 1).replace("{n}", T.sorular.length);
    $("t-cubuk").style.width = i / T.sorular.length * 100 + "%";
    $("t-soru").textContent = s.s; $("t-geri").hidden = !i; k.textContent = "";
    s.c.forEach(function (c, n) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = c; b.setAttribute("aria-pressed", cevap[i] === n);
      b.onclick = function () { if (!i) olay("test_basla"); cevap[i] = n; cevap.length = i + 1; if (++i < T.sorular.length) ciz(true); else sonuc(); };
      k.appendChild(b);
    });
    if (odak) $("t-soru").focus({ preventScroll: true });
  }
  function sirala() {
    var p = {}; T.oyunlar.forEach(function (o) { p[o] = 0; });
    cevap.forEach(function (c, n) { var x = T.puan[n][c]; for (var o in x) p[o] += x[o] + (n === 3 ? .5 : 0); }); // eşitlikte seçilen yer belirler
    return T.oyunlar.slice().sort(function (a, b) { return p[b] - p[a]; });
  }
  function sonuc() {
    var s = sirala();
    $("t-sorular").hidden = true; $("t-sonuc").hidden = false;
    document.querySelectorAll(".t-oyun").forEach(function (x) { x.hidden = x.getAttribute("data-oyun") !== s[0]; });
    document.querySelectorAll(".t-ikinci .mini").forEach(function (x) { x.hidden = x.getAttribute("data-oyun") !== s[1]; });
    $("t-paylas").onclick = function () { paylas(s[0]); };
    $("t-sonuc").focus({ preventScroll: true });
    if ($("t-sonuc").getBoundingClientRect().top < 60) $("t-sonuc").scrollIntoView({ block: "center" });
    if (window.nisanVer) window.nisanVer("test");
    olay("test_sonuc", { oyun: s[0] });
  }
  function paylas(o) {
    var metin = m.paylas.replace("{ad}", T.adlar[o]) + "\n" + T.paylas; olay("test_paylas", { oyun: o });
    if (navigator.share && matchMedia("(pointer:coarse)").matches) { navigator.share({ text: metin }).catch(function () {}); return; }
    var b = $("t-paylas"), eski = b.getAttribute("data-metin");
    if (navigator.clipboard) navigator.clipboard.writeText(metin).then(function () { b.textContent = "✓ " + m.kopya; setTimeout(function () { b.textContent = eski; }, 2200); }, function () { window.prompt("", metin); });
    else window.prompt("", metin);
  }
  $("t-geri").onclick = function () { i--; ciz(true); };
  $("t-tekrar").onclick = function () { cevap = []; i = 0; $("t-sonuc").hidden = true; $("t-sorular").hidden = false; ciz(true); };
  ciz();
})();
