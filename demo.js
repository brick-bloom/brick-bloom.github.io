// Kaçak Aslan tarayıcı demosu. Oyun Unity WebGL derlemesidir (Aslan deposu, tools/web-demo); menü, duraklatma ve sonuç ekranları bu sayfadadır.
(function () {
  "use strict";
  var G = window.DEMO, m = G.m, kutu = document.getElementById("demo"), perde = document.getElementById("d-perde"), oyun = null, calisiyor = false, basladi = false;
  function $(x) { return document.getElementById(x); }
  function olay(ad, ek) { if (window.gtag) gtag("event", ad, Object.assign({ oyun: G.oyun, transport_type: "beacon" }, ek)); }
  function goster(ad) { ["giris", "yukle", "durdu", "sonuc"].forEach(function (x) { $("d-" + x).hidden = x !== ad; }); perde.hidden = !ad; kutu.classList.toggle("oynuyor", !ad); }
  function gonder(ad, v) { if (v === undefined) oyun.SendMessage("WebDemo", ad); else oyun.SendMessage("WebDemo", ad, v); }
  var dokunma = matchMedia("(pointer:coarse)").matches, sessiz = /[?&]sessiz=1/.test(location.search), tuval; // ?sessiz=1: denetimde ses kapalı

  function hata(e) { goster("giris"); $("d-oyna").hidden = true; $("d-hata").hidden = false; olay("demo_hata", { neden: String(e && e.message || e).slice(0, 90) }); }

  function metinler() {
    var h = Object.assign({}, m.hud || {});
    if (!dokunma) { h["tut.swipe"] = "←  →"; h["tut.jump"] = "↑"; h["tut.slide"] = "↓"; }
    return G.dil + "\n" + Object.keys(h).map(function (k) { return k + "=" + h[k]; }).join("\n");
  }

  window.webDemoOlay = function (ad, veri) {
    if (ad === "kosu") { calisiyor = true; goster(null); tuval.focus({ preventScroll: true }); }
    else if (ad === "durdu") { calisiyor = false; goster("durdu"); $("d-devam").focus({ preventScroll: true }); }
    else if (ad === "kalite") olay("demo_kalite", { kademe: veri });
    else if (ad === "hazir") hazir();
    else if (ad === "bitti") {
      calisiyor = false; var s = JSON.parse(veri);
      $("d-bas").textContent = s.tamam ? m.tamam : s.neden === "caught" ? m.yakalandi : m.carpti;
      $("d-mesafe").textContent = s.mesafe + " m"; $("d-coin").textContent = s.coin; $("d-rekor").hidden = !s.rekor || !s.mesafe;
      goster("sonuc"); $("d-tekrar").focus({ preventScroll: true });
      olay("demo_bitti", { mesafe: s.mesafe, tamam: s.tamam });
    }
  };
  var ornekHazir, unityHazir = false;
  function hazir() { unityHazir = true; belki(); }
  function belki() { if (unityHazir && ornekHazir && !oyun) { oyun = kutu.unity = ornekHazir; gonder("Metinler", metinler()); if (sessiz) gonder("Ses", 0); gonder("Basla"); olay("demo_basladi"); } }

  function oyna() {
    if (basladi) return; basladi = true; olay("demo_yukle");
    // Telefonda demo bütün ekranı kaplar; kapatınca sayfa geri gelir.
    if (dokunma) { kutu.classList.add("tam"); document.documentElement.classList.add("demo-acik"); $("d-kapat").hidden = false; }
    goster("yukle"); ilerle(0);
    var b = document.createElement("script"); b.src = G.yol + "demo.loader.js";
    b.onerror = hata;
    b.onload = function () {
      createUnityInstance(tuval, {
        dataUrl: G.yol + "demo.data.unityweb", frameworkUrl: G.yol + "demo.framework.js.unityweb", codeUrl: G.yol + "demo.wasm.unityweb",
        companyName: "Brick Bloom", productName: "Kacak Aslan Demo", productVersion: G.surum,
        devicePixelRatio: Math.min(window.devicePixelRatio || 1, dokunma ? 1.5 : 2), autoSyncPersistentDataPath: true,
        showBanner: function (t, tur) { if (tur === "error") hata(t); }
      }, ilerle).then(function (o) { ornekHazir = o; belki(); }).catch(hata);
    };
    document.body.appendChild(b);
  }
  function ilerle(p) { var y = Math.round(p * 100); $("d-cubuk").style.width = y + "%"; $("d-yuzde").textContent = m.yukleniyor.replace("{p}", y); }

  tuval = $("d-tuval");
  $("d-oyna").onclick = oyna;
  $("d-tekrar").onclick = function () { tuval.focus({ preventScroll: true }); gonder("Basla"); olay("demo_tekrar"); };
  $("d-devam").onclick = function () { tuval.focus({ preventScroll: true }); gonder("Devam"); };
  $("d-kapat").onclick = function () { if (oyun && calisiyor) gonder("Durdur"); kutu.classList.remove("tam"); document.documentElement.classList.remove("demo-acik"); this.hidden = true; };
  document.addEventListener("visibilitychange", function () { if (oyun) { if (document.hidden && calisiyor) gonder("Durdur"); gonder("Ses", document.hidden || sessiz ? 0 : 1); } });
  tuval.addEventListener("blur", function () { if (oyun && calisiyor && !dokunma) gonder("Durdur"); });
  // Sayfa ok tuşlarıyla kaymasın (yalnız koşarken)
  window.addEventListener("keydown", function (e) { if (calisiyor && /^(Arrow|Space| )/.test(e.key)) e.preventDefault(); });
  if (!window.WebAssembly || !document.createElement("canvas").getContext("webgl2")) hata("webgl2 yok");
})();
