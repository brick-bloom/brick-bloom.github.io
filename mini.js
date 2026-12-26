// Yapboz, hafıza oyunu, kart hazırlama ve rozetler. Sayfa window.MINI verir: {tur, ...}. Her şey tarayıcıda olur, sunucuya bir şey gitmez.
(function () {
  var G = window.MINI, m = G.m;
  function $(i) { return document.getElementById(i); }
  function el(t, c, y) { var x = document.createElement(t); if (c) x.className = c; if (y != null) x.textContent = y; return x; }
  function olay(ad, ek) { if (window.gtag) gtag("event", ad, Object.assign({ transport_type: "beacon" }, ek)); }
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function nisan(id) { if (window.nisanVer) window.nisanVer(id); }
  function karistir(l) { for (var i = l.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = l[i]; l[i] = l[j]; l[j] = t; } return l; }
  function sureYaz(s) { return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); }
  function gonder(metin) {
    if (navigator.share) return navigator.share({ text: metin }).catch(function () {});
    navigator.clipboard.writeText(metin).then(function () { var d = $("m-durum"); if (d) d.textContent = m.kopya; });
  }

  // Süre yalnız sayfa görünürken ve ilk hamleden sonra işler.
  var sure = 0, hamle = 0, saat = null;
  function goster() { $("m-sure").textContent = sureYaz(sure); $("m-hamle").textContent = hamle; }
  function basla() { if (!saat) saat = setInterval(function () { if (!document.hidden) { sure++; goster(); } }, 1000); }
  function dur() { clearInterval(saat); saat = null; }
  function sifirla() { dur(); sure = hamle = 0; goster(); $("m-bitti").hidden = true; }
  function secenek(kutu, secili, degis) {
    var b = kutu.querySelectorAll("button");
    function isaretle(v) { b.forEach(function (x) { x.setAttribute("aria-pressed", x.value === String(v)); }); }
    b.forEach(function (x) { x.onclick = function () { isaretle(x.value); degis(x.value); }; });
    isaretle(secili);
  }
  // Rekor: önce az hamle, eşitse kısa süre.
  function rekor(anahtar) {
    var r = oku(anahtar), yeni = !r || hamle < r[0] || (hamle === r[0] && sure < r[1]);
    if (yeni) yaz(anahtar, r = [hamle, sure]);
    return m.rekor + ": " + m.hamle + " " + r[0] + " · " + sureYaz(r[1]);
  }
  function bitir(anahtar, paylas) {
    dur(); $("m-ozet").textContent = m.hamle + " " + hamle + " · " + sureYaz(sure); $("m-rekor").textContent = rekor(anahtar);
    $("m-bitti").hidden = false; $("m-bitti").scrollIntoView({ block: "nearest", behavior: "smooth" });
    $("m-paylas").onclick = function () { olay(G.tur + "_paylas"); gonder(paylas + "\n" + m.hamle + " " + hamle + " · ⏱ " + sureYaz(sure) + "\n" + G.sayfa + "?utm_source=paylas&utm_medium=" + G.tur); };
  }

  function yapboz() {
    var bugun = new Date(), gun = Math.round(Date.UTC(bugun.getFullYear(), bugun.getMonth(), bugun.getDate()) / 864e5);
    var gunluk = gun % G.resimler.length, resim = gunluk, n = 5, tahta = $("m-tahta"), dizi = [], secili = -1, kilit = false;
    var parcalar = [];
    $("m-bugun").textContent = new Intl.DateTimeFormat(G.dil, { day: "numeric", month: "long" }).format(bugun);
    function adres() { return "/medya/kare/" + G.resimler[resim].ad + ".webp"; }
    function yer(i) { return dizi[i] === i; }
    function boya(i) {
      var p = parcalar[i], d = dizi[i];
      p.style.backgroundPosition = (d % n) / (n - 1) * 100 + "% " + Math.floor(d / n) / (n - 1) * 100 + "%";
      p.classList.toggle("yerinde", yer(i)); p.classList.toggle("secili", i === secili);
      p.setAttribute("aria-label", d + 1 + (yer(i) ? " ✓" : ""));
    }
    function degistir(a, b) {
      if (a === b || yer(a) || yer(b)) return;
      var t = dizi[a]; dizi[a] = dizi[b]; dizi[b] = t; hamle++; basla(); goster(); secili = -1; boya(a); boya(b);
      if (dizi.every(function (x, i) { return x === i; })) {
        kilit = true; tahta.classList.add("tamam"); var r = G.resimler[resim];
        $("m-oyun").href = r.url; $("m-oyun").textContent = r.oyun + " →";
        bitir("yapboz-" + r.ad + "-" + n, G.baslik + " 🧩 " + r.oyun + " · " + n * n); olay("yapboz_bitti", { oyun: r.slug, parca: n * n });
        nisan("yapboz"); if (n === 7) nisan("yapbozzor");
      }
    }
    function sec(i) {
      if (kilit || yer(i)) return;
      if (secili < 0) { secili = i; boya(i); } else if (secili === i) { secili = -1; boya(i); } else degistir(secili, i);
    }
    function kur() {
      sifirla(); kilit = false; secili = -1; tahta.classList.remove("tamam"); tahta.textContent = "";
      tahta.style.gridTemplateColumns = "repeat(" + n + ",1fr)"; tahta.style.setProperty("--resim", "url(" + adres() + ")"); tahta.style.setProperty("--olcu", n * 100 + "%");
      $("m-tam").src = adres(); dizi = [];
      for (var i = 0; i < n * n; i++) dizi.push(i);
      // Başta hiçbir parça yerinde olmasın: karışık bir sırayı bir kaydır.
      var s = karistir(dizi.slice()); s.forEach(function (x, k) { dizi[x] = s[(k + 1) % s.length]; });
      parcalar = dizi.map(function (_, k) {
        var p = el("button", "parca"); p.type = "button"; p.onclick = function (e) { if (e.detail === 0) sec(k); }; tahta.appendChild(p); return p;
      });
      parcalar.forEach(function (_, k) { boya(k); });
      document.querySelectorAll("#m-resimler button").forEach(function (b, k) { b.setAttribute("aria-pressed", k === resim); });
    }
    // Dokunma ve sürükleme aynı yerden: az oynadıysa seçim, çok oynadıysa bırakılan parçayla yer değiştirir.
    var tut = null;
    tahta.addEventListener("pointerdown", function (e) {
      var i = parcalar.indexOf(e.target); if (i < 0 || kilit || yer(i) || tut) return;
      tut = { i: i, x: e.clientX, y: e.clientY, oynadi: false, id: e.pointerId }; tahta.setPointerCapture(e.pointerId);
    });
    tahta.addEventListener("pointermove", function (e) {
      if (!tut || e.pointerId !== tut.id) return;
      var dx = e.clientX - tut.x, dy = e.clientY - tut.y, p = parcalar[tut.i];
      if (!tut.oynadi && Math.hypot(dx, dy) < 8) return;
      tut.oynadi = true; p.classList.add("tasiniyor"); p.style.transform = "translate(" + dx + "px," + dy + "px) scale(1.06)";
    });
    function birak(e, iptal) {
      if (!tut || e.pointerId !== tut.id) return;
      var t = tut, p = parcalar[t.i]; tut = null; p.classList.remove("tasiniyor"); p.style.transform = "";
      if (iptal) return;
      if (!t.oynadi) return sec(t.i);
      var k = tahta.getBoundingClientRect(), x = Math.floor((e.clientX - k.left) / k.width * n), y = Math.floor((e.clientY - k.top) / k.height * n);
      if (secili >= 0) { var s = secili; secili = -1; boya(s); }
      if (x >= 0 && y >= 0 && x < n && y < n) degistir(t.i, y * n + x);
    }
    tahta.addEventListener("pointerup", function (e) { birak(e); });
    tahta.addEventListener("pointercancel", function (e) { birak(e, true); });
    secenek($("m-boy"), n, function (v) { n = +v; kur(); });
    document.querySelectorAll("#m-resimler button").forEach(function (b, k) {
      if (k === gunluk) b.classList.add("bugunku");
      b.onclick = function () { resim = k; kur(); tahta.scrollIntoView({ block: "center", behavior: "smooth" }); };
    });
    $("m-tekrar").onclick = kur; $("m-yeniden").onclick = function () { resim = (resim + 1) % G.resimler.length; kur(); tahta.scrollIntoView({ block: "center", behavior: "smooth" }); };
    $("m-bak").onclick = function () { var a = this.getAttribute("aria-pressed") !== "true"; this.setAttribute("aria-pressed", a); $("m-tam").hidden = !a; };
    kur();
  }

  function hafiza() {
    var cift = 8, tahta = $("m-tahta"), acik = [], kalan = 0, bekle = null;
    function kapat() { clearTimeout(bekle); bekle = null; acik.forEach(function (k) { k.classList.remove("acik"); k.setAttribute("aria-label", "?"); }); acik = []; }
    function ac(k) {
      if (k.classList.contains("acik")) return;
      if (bekle) kapat();
      basla(); k.classList.add("acik"); k.setAttribute("aria-label", k.oyun.oyun); acik.push(k);
      if (acik.length < 2) return;
      hamle++; goster();
      if (acik[0].oyun === acik[1].oyun) {
        acik.forEach(function (x) { x.classList.add("eslesti"); }); acik = []; $("m-durum").textContent = "✓ " + k.oyun.oyun;
        if (!--kalan) { tahta.classList.add("tamam"); bitir("hafiza-" + cift, G.baslik + " 🃏 " + cift + "×2"); olay("hafiza_bitti", { cift: cift }); nisan("hafiza"); if (cift === 12) nisan("hafizazor"); }
      } else bekle = setTimeout(kapat, 950);
    }
    function kur() {
      clearTimeout(bekle); bekle = null; acik = []; sifirla(); kalan = cift; tahta.textContent = ""; $("m-durum").textContent = ""; tahta.className = "hafiza c" + cift;
      var l = karistir(G.oyunlar.slice()).slice(0, cift);
      karistir(l.concat(l)).forEach(function (o) {
        var k = el("button", "h-kart"), ic = el("span"), r = el("img"); k.type = "button"; k.oyun = o; k.setAttribute("aria-label", "?");
        r.src = "/" + o.slug + "/medya/ikon.png"; r.alt = ""; r.draggable = false; ic.appendChild(el("i")); ic.appendChild(r); k.appendChild(ic); k.onclick = function () { ac(k); }; tahta.appendChild(k);
      });
    }
    secenek($("m-boy"), cift, function (v) { cift = +v; kur(); });
    $("m-tekrar").onclick = $("m-yeniden").onclick = function () { kur(); tahta.scrollIntoView({ block: "center", behavior: "smooth" }); };
    kur();
  }

  function kart() {
    var tuval = $("k-tuval"), c = tuval.getContext("2d"), E = 1080, B = 1350, yazi = 0, resim = 0, im = new Image(), YAZI = "ui-rounded,-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif";
    // Boşluksuz dillerde harf harf, diğerlerinde sözcük sözcük böler.
    function satirla(metin, en) {
      var l = [], s = "";
      (/[\u3040-\u30ff\u4e00-\u9fff]/.test(metin) ? Array.from(metin) : metin.split(/(\s+)/)).forEach(function (p) {
        if (s && c.measureText(s + p).width > en) { l.push(s.trim()); s = p.trim() ? p : ""; } else s += p;
        while (c.measureText(s).width > en) { var k = s.length - 1; while (k > 1 && c.measureText(s.slice(0, k)).width > en) k--; l.push(s.slice(0, k)); s = s.slice(k); }
      });
      if (s.trim()) l.push(s.trim());
      return l;
    }
    function ciz() {
      c.fillStyle = "#fffdf8"; c.fillRect(0, 0, E, B);
      if (im.complete && im.naturalWidth) c.drawImage(im, 0, 0, im.naturalWidth, im.naturalHeight * .9, 0, 0, E, E * .9);
      c.fillStyle = "#b5472b"; c.fillRect(0, 972, E, 10);
      c.textAlign = "center"; c.fillStyle = "#241f1b";
      var not = $("k-not").value.trim(), boy = 92, bas = G.yazilar[yazi];
      do { c.font = "800 " + boy + "px " + YAZI; boy -= 4; } while (boy > 40 && c.measureText(bas).width > 960);
      if (!not) c.fillText(bas, E / 2, 1172);
      else {
        c.fillText(bas, E / 2, 1076); c.fillStyle = "#6a6158"; var b = 42, l;
        do { c.font = "500 " + b + "px " + YAZI; l = satirla(not, 940); b -= 2; } while (l.length > 3 && b > 26);
        l = l.slice(0, 4); var ara = (b + 2) * 1.28, y = 1212 - (l.length - 1) * ara / 2; l.forEach(function (x, i) { c.fillText(x, E / 2, y + i * ara); });
      }
      c.font = "600 24px " + YAZI; c.fillStyle = "#a3988a"; c.fillText(G.imza, E / 2, 1322);
      tuval.setAttribute("aria-label", bas + (not ? " " + not : ""));
    }
    function sec(k, yeni) { document.querySelectorAll(k + " button").forEach(function (b, i) { b.setAttribute("aria-pressed", i === yeni); }); }
    function resimSec(i) { resim = i; sec("#m-resimler", i); im = new Image(); im.onload = ciz; im.src = "/medya/kare/" + G.resimler[i].ad + ".webp"; }
    document.querySelectorAll("#m-resimler button").forEach(function (b, i) { b.onclick = function () { resimSec(i); }; });
    document.querySelectorAll("#k-yazilar button").forEach(function (b, i) { b.onclick = function () { yazi = i; sec("#k-yazilar", i); ciz(); }; });
    $("k-not").addEventListener("input", ciz);
    function dosya(f) { tuval.toBlob(function (b) { f(new File([b], "brick-bloom-card.png", { type: "image/png" })); }, "image/png"); }
    function bitti(yol) { olay("kart_hazir", { oyun: G.resimler[resim].slug, yazi: yazi, yol: yol }); nisan("kart"); }
    $("k-indir").onclick = function () {
      dosya(function (d) { var a = el("a"); a.href = URL.createObjectURL(d); a.download = d.name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 5e3); bitti("indir"); });
    };
    // Paylaşma yalnız resim paylaşabilen tarayıcıda görünür. Dosya önceden hazırlanır: iPhone, dokunuştan sonra beklemeyi kabul etmez.
    var p = $("k-paylas"), hazir = null;
    if (navigator.canShare && navigator.canShare({ files: [new File([""], "a.png", { type: "image/png" })] })) {
      p.hidden = false; var asil = ciz, bek; ciz = function () { asil(); hazir = null; clearTimeout(bek); bek = setTimeout(function () { dosya(function (d) { hazir = d; }); }, 250); };
      p.onclick = function () { if (hazir) navigator.share({ files: [hazir] }).then(function () { bitti("paylas"); }).catch(function () {}); };
    }
    sec("#k-yazilar", 0); resimSec(0);
  }

  function rozetler() {
    var v = oku("nisan") || {}, s = 0, t = new Intl.DateTimeFormat(G.dil, { day: "numeric", month: "long", year: "numeric" });
    document.querySelectorAll(".nisan").forEach(function (n) {
      var g = v[n.id.slice(2)]; if (!g) return; s++; n.classList.add("var"); n.querySelector("em").textContent = "✓ " + t.format(new Date(g));
    });
    $("r-sayi").textContent = s + " / " + document.querySelectorAll(".nisan").length; $("r-cubuk").style.width = s / document.querySelectorAll(".nisan").length * 100 + "%";
  }

  // Rozet işlevi site.js'te; iki betik de defer olduğundan sayfa hazır olunca başla.
  document.addEventListener("DOMContentLoaded", { yapboz: yapboz, hafiza: hafiza, kart: kart, rozet: rozetler }[G.tur]);
})();
