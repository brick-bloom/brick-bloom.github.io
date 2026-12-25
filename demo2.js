// Çerçeve içinde çalışan tarayıcı demosu . Oyun /<oyun>/demo/oyun/ altındadır; mağazadaki oyunlarda belirli süre sonunda uygulamayı önerir (sinir 0: süre yok).
(function () {
  "use strict";
  var G = window.DEMO, kutu = document.getElementById("demo"), perde = document.getElementById("d-perde"), cerceve = null, hazir = false, durdu = true, sure = 0, SINIR = G.sinir;
  function $(x) { return document.getElementById(x); }
  function olay(ad, ek) { if (window.gtag) gtag("event", ad, Object.assign({ oyun: G.oyun, transport_type: "beacon" }, ek)); }
  function goster(ad) { ["giris", "yukle", "durdu", "sonuc"].forEach(function (x) { $("d-" + x).hidden = x !== ad; }); perde.hidden = !ad; kutu.classList.toggle("oynuyor", !ad); }
  function duraklat(on) { durdu = on; if (cerceve && hazir) cerceve.contentWindow.postMessage({ duraklat: on }, location.origin); }
  function surdur() { goster(null); duraklat(false); if (cerceve) cerceve.focus({ preventScroll: true }); }
  function hata(n) { goster("giris"); $("d-oyna").hidden = true; $("d-hata").hidden = false; olay("demo_hata", { neden: String(n).slice(0, 90) }); }
  var dokunma = matchMedia("(pointer:coarse)").matches;
  function ilerle(p) { var y = Math.round(p * 100); $("d-cubuk").style.width = y + "%"; $("d-yuzde").textContent = G.m.yukleniyor.replace("{p}", y); }
  function tamEkran(on) { kutu.classList.toggle("tam", on); document.documentElement.classList.toggle("demo-acik", on); $("d-kapat").hidden = !on; }

  $("d-oyna").onclick = function () {
    if (cerceve) return; olay("demo_yukle"); if (dokunma) tamEkran(true);
    goster("yukle"); ilerle(0);
    cerceve = document.createElement("iframe"); cerceve.title = G.ad; cerceve.allow = "autoplay";
    cerceve.src = G.yol + "?dil=" + G.dil + (/[?&]sessiz=1/.test(location.search) ? "&sessiz=1" : "");
    kutu.insertBefore(cerceve, perde);
  };
  window.addEventListener("message", function (e) {
    if (!cerceve || e.source !== cerceve.contentWindow || e.origin !== location.origin || !e.data) return;
    if (e.data.demo === "yukle") ilerle(e.data.v);
    else if (e.data.demo === "hazir") { hazir = true; olay("demo_basladi"); if (document.hidden) { goster("durdu"); duraklat(true); } else surdur(); }
    else if (e.data.demo === "hata") hata(e.data.v);
  });
  setInterval(function () {
    if (durdu || !hazir || document.hidden) return;
    if (SINIR && ++sure >= SINIR) { sure = 0; duraklat(true); goster("sonuc"); $("d-tekrar").focus({ preventScroll: true }); olay("demo_bitti"); }
  }, 1000);
  $("d-tekrar").onclick = function () { olay("demo_tekrar"); if (dokunma) tamEkran(true); surdur(); };
  $("d-devam").onclick = function () { if (dokunma) tamEkran(true); surdur(); };
  $("d-kapat").onclick = function () { tamEkran(false); if (hazir && !durdu) { duraklat(true); goster("durdu"); } };
  document.addEventListener("visibilitychange", function () { if (document.hidden && hazir && !durdu) { duraklat(true); goster("durdu"); } });
  if (!window.WebAssembly || !document.createElement("canvas").getContext("webgl2")) hata("webgl2 yok");
})();
