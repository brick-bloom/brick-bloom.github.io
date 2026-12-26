// Nonogram yapıcı ve çözücü. window.NONO = {tip: "yap" | "coz", m: metinler}. Çizim, fotoğraf ve sayılar tarayıcıda kalır.
(function () {
  "use strict";
  var N = window.NONO, m = N.m, kok = document.getElementById("nono"), durum = document.getElementById("c-durum");
  function el(t, c, y) { var x = document.createElement(t); if (c) x.className = c; if (y != null) x.textContent = y; return x; }
  function dugme(c, y, f) { var b = el("button", c, y); b.type = "button"; b.onclick = f; return b; }
  function doldur(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function olay(ad) { if (window.gtag) gtag("event", ad, { transport_type: "beacon" }); }
  function yazDurum(s, uyari) { durum.textContent = s; durum.classList.toggle("uyari", !!uyari); }
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function sakla(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  // ---------------------------------------------------------------- Motor. Kare: 0 bilinmiyor, 1 dolu, 2 boş
  function hatlar(w, h) { var l = [], r, c; for (r = 0; r < h; r++) { l[r] = []; for (c = 0; c < w; c++) l[r].push(r * w + c); } for (c = 0; c < w; c++) { l[h + c] = []; for (r = 0; r < h; r++) l[h + c].push(r * w + c); } return l; }
  function grup(v) { var g = [], u = 0; v.concat(0).forEach(function (x) { if (x === 1) u++; else if (u) { g.push(u); u = 0; } }); return g; }
  function sayilar(k, hat) { return hat.map(function (h) { return grup(h.map(function (x) { return k[x]; })); }); }

  // Bir satırın olası bütün dizilişlerinde aynı kalan kareler; hiç diziliş yoksa null
  function satirCoz(v, g) {
    var n = v.length, z = g.length, i, j, bos = [0], on = [], ar = [], dolu = Array(n + 1).fill(0), yeni = [];
    for (i = 0; i < n; i++) bos.push(bos[i] + (v[i] === 2 ? 1 : 0));
    function sigar(a, l) { return a >= 0 && a + l <= n && bos[a + l] === bos[a]; }
    function sol(a, j) { return a === 0 ? j === 0 : v[a - 1] !== 1 && on[a - 1][j]; }
    function sag(b, j) { return b === n ? j === z : v[b] !== 1 && ar[b + 1][j]; }
    for (i = 0; i <= n; i++) { on[i] = []; for (j = 0; j <= z; j++) on[i][j] = i === 0 ? j === 0 : v[i - 1] !== 1 && on[i - 1][j] || j > 0 && sigar(i - g[j - 1], g[j - 1]) && sol(i - g[j - 1], j - 1); }
    for (i = n; i >= 0; i--) { ar[i] = []; for (j = z; j >= 0; j--) ar[i][j] = i === n ? j === z : v[i] !== 1 && ar[i + 1][j] || j < z && sigar(i, g[j]) && sag(i + g[j], j + 1); }
    if (!on[n][z]) return null;
    for (j = 0; j < z; j++) for (i = 0; i + g[j] <= n; i++) if (sigar(i, g[j]) && sol(i, j) && sag(i + g[j], j + 1)) { dolu[i]++; dolu[i + g[j]]--; }
    for (i = 0, j = 0; i < n; i++) {
      j += dolu[i]; var b = false; if (v[i] !== 1) for (var q = 0; q <= z && !b; q++) b = on[i][q] && ar[i + 1][q];
      yeni.push(j > 0 ? b ? 0 : 1 : 2);
    }
    return yeni;
  }
  // Satır satır ilerletir; çelişki varsa false
  function yay(k, hat, sayi, bas) {
    var w = hat[hat.length - 1] ? hat[0].length : 0, h = hat.length - w, sira = bas || hat.map(function (_, i) { return i; }), var_ = {};
    sira.forEach(function (i) { var_[i] = 1; });
    while (sira.length) {
      var i = sira.shift(); var_[i] = 0;
      var y = satirCoz(hat[i].map(function (x) { return k[x]; }), sayi[i]); if (!y) return false;
      for (var j = 0; j < y.length; j++) if (y[j] && !k[hat[i][j]]) { k[hat[i][j]] = y[j]; var o = i < h ? h + j : j; if (!var_[o]) { var_[o] = 1; sira.push(o); } }
    }
    return true;
  }
  // En çok iki çözüm arar. Dönen: {l: çözümler, tahminsiz, sure: süre doldu}
  function coz(w, h, sayi, sinir) {
    var hat = hatlar(w, h), k = Array(w * h).fill(0), son = Date.now() + (sinir || 1500), c = { l: [], tahminsiz: false, sure: false };
    if (!yay(k, hat, sayi)) return c;
    c.kalan = k; if (k.indexOf(0) < 0) { c.l.push(k); c.tahminsiz = true; return c; }
    (function dal(k) {
      if (c.l.length > 1 || c.sure) return; if (Date.now() > son) { c.sure = true; return; }
      var en = 1e9, yer = -1; hat.forEach(function (x) { var b = x.filter(function (q) { return !k[q]; }); if (b.length && b.length < en) { en = b.length; yer = b[0]; } });
      if (yer < 0) { c.l.push(k); return; }
      [1, 2].forEach(function (v) { var y = k.slice(); y[yer] = v; if (yay(y, hat, sayi, [Math.floor(yer / w), h + yer % w])) dal(y); });
    })(k);
    return c;
  }

  // ---------------------------------------------------------------- Izgara: sayılar + kareler. bas(kare, ilkMi), birak()
  function Izgara(w, h, bas, birak) {
    var o = { w: w, h: h }, alan = el("div", "n-alan"), sut = el("div", "n-sut"), sat = el("div", "n-sat"), tahta = el("div", "tahta n-tahta"), son = -1, i, onceki = "";
    if (Math.max(w, h) > 10) alan.classList.add("n-buyuk"); if (Math.max(w, h) > 15) alan.classList.add("n-dev");
    sut.style.gridTemplateColumns = tahta.style.gridTemplateColumns = "repeat(" + w + ",1fr)"; sat.style.gridTemplateRows = tahta.style.gridTemplateRows = "repeat(" + h + ",1fr)"; tahta.style.setProperty("--n", w);
    o.sayiYeri = []; for (i = 0; i < w + h; i++) { o.sayiYeri.push(el("span")); (i < h ? sat : sut).appendChild(o.sayiYeri[i]); }
    o.kareler = []; for (i = 0; i < w * h; i++) {
      var b = el(bas ? "button" : "span", "kare"); if (bas) b.type = "button";
      if (w >= 10 && i % w < w - 1 && i % w % 5 === 4) b.classList.add("d-sag"); if (h >= 10 && i < w * (h - 1) && Math.floor(i / w) % 5 === 4) b.classList.add("d-alt");
      tahta.appendChild(b); o.kareler.push(b);
    }
    alan.appendChild(el("div")); alan.appendChild(sut); alan.appendChild(sat); alan.appendChild(tahta); o.alan = alan;
    o.sayi = function (l) { l.forEach(function (g, i) { var y = o.sayiYeri[i]; y.textContent = ""; (g.length ? g : [0]).forEach(function (x) { y.appendChild(el("b", null, x)); }); }); o.olc(); };
    o.ciz = function (k, ek) { o.kareler.forEach(function (b, i) { var v = k[i]; b.classList.toggle("dolu", v === 1); b.classList.toggle("carpi", v === 2); b.classList.toggle("yeni-kare", !!ek && ek.indexOf(i) >= 0); if (bas) b.setAttribute("aria-label", Math.floor(i / w) + 1 + "-" + (i % w + 1) + (v === 1 ? ", ■" : v === 2 ? ", ×" : "")); }); };
    o.olc = function () {
      if (!alan.isConnected) return; if (o.olcu()) if (o.olcu()) o.olcu(); // sayıların boyu kareye, kare de sayılara bağlı
    };
    o.olcu = function () {
      var d = window.devicePixelRatio || 1, en = Math.min(alan.clientWidth, 560) - sat.offsetWidth - 4, boy = Math.max(280, window.innerHeight - 150) - sut.offsetHeight - 4;
      var kare = Math.max(6, Math.floor(Math.min((en - 8) / w, (boy - 8) / h, 48) * d) / d), a = kare + "|" + alan.clientWidth; if (a === onceki) return false; onceki = a; alan.style.setProperty("--k", kare + "px");
      tahta.style.width = kare * w + 8 + "px"; tahta.style.height = kare * h + 8 + "px"; return true;
    };
    if (window.ResizeObserver) new ResizeObserver(o.olc).observe(alan); window.addEventListener("resize", o.olc);
    if (!bas) return o;
    function kare(e) { var r = tahta.getBoundingClientRect(), x = (e.clientX - r.left - tahta.clientLeft) / tahta.clientWidth * w, y = (e.clientY - r.top - tahta.clientTop) / tahta.clientHeight * h; x = Math.floor(x); y = Math.floor(y); return x < 0 || y < 0 || x >= w || y >= h ? -1 : y * w + x; }
    tahta.addEventListener("pointerdown", function (e) { var k = kare(e); if (k < 0 || son >= 0 || e.button === 1) return; try { tahta.setPointerCapture(e.pointerId); } catch (x) {} son = k; bas(k, true, e.button === 2); });
    tahta.addEventListener("pointermove", function (e) {
      if (son < 0) return; var k = kare(e); if (k < 0 || k === son) return;
      var r = Math.floor(son / w), c = son % w, dr = Math.floor(k / w) - r, dc = k % w - c, u = Math.max(Math.abs(dr), Math.abs(dc)); // hızlı sürüklemede aradaki kareler
      for (var i = 1; i <= u; i++) bas((r + Math.round(dr * i / u)) * w + c + Math.round(dc * i / u), false); son = k;
    });
    function bitti() { if (son >= 0) { son = -1; birak(); } }
    tahta.addEventListener("pointerup", bitti); tahta.addEventListener("pointercancel", bitti); tahta.addEventListener("contextmenu", function (e) { e.preventDefault(); });
    o.kareler.forEach(function (b, i) { b.addEventListener("click", function (e) { if (e.detail === 0) { bas(i, true); birak(); } }); }); // klavye
    tahta.addEventListener("keydown", function (e) {
      var i = o.kareler.indexOf(document.activeElement), r = Math.floor(i / w), c = i % w; if (i < 0) return;
      if (e.key === "ArrowUp" && r) i -= w; else if (e.key === "ArrowDown" && r < h - 1) i += w; else if (e.key === "ArrowLeft" && c) i--; else if (e.key === "ArrowRight" && c < w - 1) i++; else return;
      e.preventDefault(); o.kareler[i].focus();
    });
    return o;
  }

  // ---------------------------------------------------------------- Bağlantı: #<boy>-<onaltılık>. Resim adresin # sonrasında durur, sunucuya gitmez.
  var BOYLAR = [5, 8, 10, 12, 15], RESIM = ["10-409867f9fe5e9fe331feffefd", "10-0c0fc7fbffad4300c0340d01c", "10-0c0f96effeff3fe7ecf10c060", "10-24048243fcffffdff7ff7e3fe", "10-0d87e3f9feffd025996647bff"], resimNo = 0;
  function kodla(n, k) { var s = ""; for (var i = 0; i < n * n; i += 4) { var x = 0; for (var j = 0; j < 4; j++) x = x * 2 + (k[i + j] === 1 ? 1 : 0); s += x.toString(16); } return n + "-" + s; }
  function coz_(s) {
    var p = /^#?(\d+)-([0-9a-f]+)$/i.exec(s || ""), n = p && +p[1], k = [];
    if (!p || BOYLAR.indexOf(n) < 0 || p[2].length !== Math.ceil(n * n / 4)) return null;
    p[2].split("").forEach(function (h) { for (var j = 3; j >= 0; j--) k.push(parseInt(h, 16) >> j & 1); });
    k = k.slice(0, n * n); return k.indexOf(1) < 0 ? null : { n: n, k: k, kod: n + "-" + p[2].toLowerCase() };
  }
  function kopyala(b, metin) { function ok() { var y = b.textContent; b.textContent = "✓ " + m.kopya; b.disabled = true; setTimeout(function () { b.textContent = y; b.disabled = false; }, 1600); } if (navigator.clipboard) navigator.clipboard.writeText(metin).then(ok, function () { window.prompt("", metin); }); else window.prompt("", metin); }

  // ---------------------------------------------------------------- Yapıcı
  function yapici() {
    var t = oku("nono-cizim"), n = t && BOYLAR.indexOf(t.n) >= 0 && t.k && t.k.length === t.n * t.n ? t.n : 10, k = t && n === t.n && t.k ? t.k.map(function (x) { return x ? 1 : 0; }) : Array(n * n).fill(0), gecmis = [], deger = 1, z, iz = [];
    var ust = el("div", "araclar n-boy"), yer = el("div"), alt = el("div", "araclar"), gonder = el("div", "araclar");
    var boy = BOYLAR.map(function (b) { var d = dugme("arac mod", b + "×" + b, function () { if (b === n) return; animsa(); k = tasi(k, n, b); n = b; kur(); }); ust.appendChild(d); return d; });
    var geri = dugme("arac", m.y_geri, function () { var x = gecmis.pop(); if (!x) return; k = x.k; n = x.n; kur(); });
    var secici = el("input"); secici.type = "file"; secici.accept = "image/*"; secici.hidden = true; secici.onchange = function () { if (secici.files[0]) foto(secici.files[0]); secici.value = ""; };
    var duzelt = dugme("arac altin", m.y_duzelt, onar), paylas = dugme("arac altin", m.y_gonder, function () {
      var u = location.origin + location.pathname + "#" + kodla(n, k); olay("nono_yap_paylas");
      if (navigator.share && matchMedia("(pointer:coarse)").matches) navigator.share({ text: m.y_mesaj, url: u }).catch(function () {}); else kopyala(paylas, u);
    });
    alt.appendChild(dugme("arac", "📷 " + m.y_foto, function () { secici.click(); })); alt.appendChild(dugme("arac", "◐ " + m.y_ters, function () { animsa(); k = k.map(function (x) { return 1 - x; }); degisti(); }));
    alt.appendChild(geri); alt.appendChild(dugme("arac", m.temizle, function () { animsa(); k.fill(0); degisti(); })); alt.appendChild(dugme("arac", m.ornek, function () { var r = coz_(RESIM[resimNo++ % RESIM.length]); animsa(); n = r.n; k = r.k; kur(); })); alt.appendChild(secici);
    var dene = dugme("arac", m.y_dene, function () { location.hash = kodla(n, k); }), png = dugme("arac", m.y_png, indir);
    [duzelt, paylas, dene, png].forEach(function (x) { gonder.appendChild(x); });
    kok.insertBefore(ust, durum); kok.insertBefore(yer, durum); kok.insertBefore(alt, durum); kok.appendChild(gonder);

    function animsa() { gecmis.push({ n: n, k: k.slice() }); if (gecmis.length > 60) gecmis.shift(); }
    function tasi(a, e, y) { // boy değişince resim ortada kalır
      var b = Array(y * y).fill(0), f = Math.floor((y - e) / 2); for (var r = 0; r < e; r++) for (var c = 0; c < e; c++) { var r2 = r + f, c2 = c + f; if (r2 >= 0 && c2 >= 0 && r2 < y && c2 < y) b[r2 * y + c2] = a[r * e + c]; } return b;
    }
    function kur() {
      z = Izgara(n, n, function (i, ilk) { if (ilk) { animsa(); deger = k[i] ? 0 : 1; } if (k[i] !== deger) { k[i] = deger; iz = []; z.ciz(k); z.sayi(sayilar(k, hatlar(n, n))); } }, degisti);
      yer.textContent = ""; yer.appendChild(z.alan); boy.forEach(function (b, i) { b.setAttribute("aria-pressed", BOYLAR[i] === n); }); degisti();
    }
    function bak(a) { return coz(n, n, sayilar(a, hatlar(n, n)), 700); }
    function degisti(metin) {
      var bos = k.indexOf(1) < 0, c = bos ? null : bak(k); iz = [];
      if (!bos && !c.tahminsiz && c.l.length > 1) iz = c.l[0].map(function (x, i) { return x !== c.l[1][i] ? i : -1; }).filter(function (i) { return i >= 0; });
      z.sayi(sayilar(k, hatlar(n, n))); z.ciz(k, iz); sakla("nono-cizim", { n: n, k: k }); geri.disabled = !gecmis.length;
      duzelt.hidden = bos || c.tahminsiz; paylas.hidden = dene.hidden = png.hidden = bos;
      paylas.classList.toggle("altin", duzelt.hidden);
      if (typeof metin === "string") yazDurum(metin); else if (bos) yazDurum(m.y_bos); else if (c.tahminsiz) yazDurum("✓ " + m.y_iyi); else if (c.l.length === 1) yazDurum(m.y_zor); else yazDurum(m.y_cok, 1);
    }
    // Belirsiz karelerden, değişince en çok kareyi kesinleştireni çevirir; resmin en çok %15'i değişir
    function onar() {
      var a = k.slice(), gor = {}, adet = 0, sinir = Math.max(4, Math.round(n * n * .15)), hat = hatlar(n, n), son = Date.now() + 2500;
      function belirsiz(b) { var y = Array(n * n).fill(0); yay(y, hat, sayilar(b, hat)); return y.map(function (v, i) { return v ? -1 : i; }).filter(function (i) { return i >= 0; }); }
      var q = belirsiz(a); gor[a.join("")] = 1;
      while (q.length && adet < sinir && Date.now() < son) {
        var en = null, adim = Math.max(1, Math.ceil(q.length / 40));
        for (var i = 0; i < q.length; i += adim) { var b = a.slice(); b[q[i]] = 1 - b[q[i]]; if (gor[b.join("")] || b.indexOf(1) < 0) continue; var y = belirsiz(b); if (!en || y.length < en.q.length) en = { b: b, q: y }; if (!y.length) break; }
        if (!en) break; a = en.b; q = en.q; gor[a.join("")] = 1; adet++;
      }
      if (q.length) { yazDurum(m.y_olmadi, 1); return; }
      var fark = a.map(function (x, i) { return x !== k[i] ? i : -1; }).filter(function (i) { return i >= 0; });
      animsa(); k = a; degisti("✓ " + doldur(m.y_duzeldi, { n: fark.length })); z.ciz(k, fark);
    }
    // Fotoğraf: ortadan kare kesit, küçültme, eşikle siyah beyaz (Otsu)
    function foto(d) {
      var im = new Image(), u = URL.createObjectURL(d);
      im.onerror = function () { URL.revokeObjectURL(u); yazDurum(m.y_foto_yok, 1); };
      im.onload = function () {
        var B = 12, c = el("canvas"), x, g = [], i, j, kes = Math.min(im.naturalWidth, im.naturalHeight); c.width = c.height = n * B; x = c.getContext("2d", { willReadFrequently: true });
        x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.width); x.imageSmoothingQuality = "high"; x.drawImage(im, (im.naturalWidth - kes) / 2, (im.naturalHeight - kes) / 2, kes, kes, 0, 0, c.width, c.width); URL.revokeObjectURL(u);
        for (i = 0; i < n * n; i++) { var v = x.getImageData(i % n * B, Math.floor(i / n) * B, B, B).data, t = 0; for (j = 0; j < v.length; j += 4) t += .3 * v[j] + .59 * v[j + 1] + .11 * v[j + 2]; g.push(t / B / B); }
        var esik = 128, enIyi = -1; g.slice().sort(function (p, q) { return p - q; }).forEach(function (e) { var a = g.filter(function (p) { return p <= e; }), b = g.filter(function (p) { return p > e; }); if (!b.length) return; var ort = function (l) { return l.reduce(function (p, q) { return p + q; }, 0) / l.length; }, f = a.length * b.length * Math.pow(ort(a) - ort(b), 2); if (f > enIyi) { enIyi = f; esik = e; } });
        animsa(); k = g.map(function (p) { return p <= esik ? 1 : 0; }); if (k.indexOf(0) < 0) k.fill(0); olay("nono_yap_foto"); degisti();
      };
      im.src = u;
    }
    // Boş bulmaca: sayılar ve ızgara, yazdırılabilir PNG
    function indir() {
      var s = sayilar(k, hatlar(n, n)), B = 60, p = 26, sol = 0, ust_ = 0, c = el("canvas"), x = c.getContext("2d"), i;
      s.forEach(function (g, i) { if (i < n) sol = Math.max(sol, g.length); else ust_ = Math.max(ust_, g.length); }); sol = Math.max(sol, 1) * 34 + p + 8; ust_ = Math.max(ust_, 1) * 34 + p;
      c.width = sol + n * B + p; c.height = ust_ + n * B + 70; x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.fillStyle = "#111"; x.font = "700 27px system-ui,sans-serif"; x.textAlign = "center"; x.textBaseline = "middle";
      s.forEach(function (g, i) { g = g.length ? g : [0]; g.forEach(function (v, j) { if (i < n) x.fillText(v, sol - 28 - (g.length - 1 - j) * 34, ust_ + i * B + B / 2); else x.fillText(v, sol + (i - n) * B + B / 2, ust_ - 20 - (g.length - 1 - j) * 34); }); });
      x.strokeStyle = "#111"; for (i = 0; i <= n; i++) { x.lineWidth = i === 0 || i === n || n >= 10 && i % 5 === 0 ? 5 : 1.5; x.beginPath(); x.moveTo(sol + i * B, ust_); x.lineTo(sol + i * B, ust_ + n * B); x.moveTo(sol, ust_ + i * B); x.lineTo(sol + n * B, ust_ + i * B); x.stroke(); }
      x.textAlign = "right"; x.font = "600 22px system-ui,sans-serif"; x.fillStyle = "#666"; x.fillText("brick-bloom.github.io", c.width - p, c.height - 32); olay("nono_yap_png");
      c.toBlob(function (b) { var a = el("a"); a.href = URL.createObjectURL(b); a.download = "nonogram-" + n + "x" + n + ".png"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); });
    }
    kur();
  }

  // ---------------------------------------------------------------- Bağlantıyla gelen bulmacayı oynama
  function oyna(p) {
    var n = p.n, hat = hatlar(n, n), s = sayilar(p.k, hat), t = oku("nono-gelen"), k = t && t.kod === p.kod && t.k && t.k.length === n * n ? t.k : Array(n * n).fill(0), mod = 1, deger = 0, bitti = false, z;
    document.querySelector("h1").textContent = m.y_gelen; document.querySelector(".giris").textContent = m.y_gelen_alt; durum.hidden = true;
    z = Izgara(n, n, function (i, ilk, sag) { if (bitti) return; if (ilk) { var x = sag ? 2 : mod; deger = [k[i] === x ? 0 : x, x]; k[i] = deger[0]; } else if (k[i] === (deger[0] ? 0 : deger[1])) k[i] = deger[0]; ciz(); }, denetle);
    var arac = el("div", "araclar"), modlar = [[1, "■ ", m.boya], [2, "× ", m.bos]].map(function (x) { var b = dugme("arac mod", x[1] + x[2], function () { mod = x[0]; ciz(); }); arac.appendChild(b); return b; });
    arac.appendChild(dugme("arac", m.bastan, function () { k.fill(0); denetle(); })); arac.appendChild(dugme("arac altin", m.ipucu, ipucu));
    var son = el("div", "b-sonuc n-son"), yap = el("a", "dugme", m.y_sende + " →"); son.hidden = true; yap.href = location.pathname; son.appendChild(el("h2", null, m.cozuldu)); son.appendChild(yap); son.setAttribute("role", "status");
    kok.insertBefore(z.alan, durum); kok.appendChild(arac); kok.appendChild(son); z.sayi(s); olay("nono_yap_basla"); denetle();
    var don = el("a", "n-don", "← " + m.y_sende); don.href = location.pathname; kok.appendChild(don);
    function tamam(i) { return grup(hat[i].map(function (x) { return k[x]; })).join() === s[i].join(); }
    function ciz(ek) { z.ciz(k, ek); z.sayiYeri.forEach(function (y, i) { y.classList.toggle("tamam", tamam(i)); }); modlar.forEach(function (b, i) { b.setAttribute("aria-pressed", mod === i + 1); }); }
    function denetle(ek) {
      var o = bitti; bitti = hat.every(function (_, i) { return tamam(i); }); sakla("nono-gelen", { kod: p.kod, k: k }); ciz(ek);
      if (bitti && !o) olay("nono_yap_bitti"); arac.hidden = bitti; son.hidden = !bitti; if (don) don.hidden = bitti; if (bitti) k.forEach(function (v, i) { z.kareler[i].classList.remove("carpi"); });
    }
    // Önce yanlış kare, sonra en çok kareyi kesinleştiren satır, o da yoksa çözümden bir kare
    function ipucu() {
      var ek = [], tek = coz(n, n, s, 700).l, c = tek.length === 1 ? tek[0] : null, hedef = c || p.k.map(function (x) { return x ? 1 : 2; });
      var yanlis = k.findIndex(function (v, i) { return v && v !== hedef[i]; });
      if (yanlis >= 0) ek = [yanlis]; else { hat.forEach(function (h, i) { var y = satirCoz(h.map(function (x) { return k[x]; }), s[i]), l = y ? h.filter(function (x, j) { return y[j] && !k[x]; }) : []; if (l.length > ek.length) ek = l; }); if (!ek.length) ek = [k.indexOf(0)]; }
      ek.forEach(function (i) { k[i] = hedef[i]; }); denetle(ek);
    }
  }

  // ---------------------------------------------------------------- Çözücü
  function cozucu() {
    var w = 10, h = 10, girdi = [], k = null, c = null, z, yer = el("div"), boyut = el("div", "n-boyut"), kutular = el("div", "n-girdi"), arac = el("div", "araclar"), hat, sayi, zorunlu = {};
    var ORNEK = { w: 10, h: 10, s: "2,6,8,10,1.1.2.1.1,2,2,2.1,2.1,3|2,2,4,3,9,10,3.1,4.3,2,2" };
    var sec = [["s_satir", 0], ["s_sutun", 1]].map(function (x) {
      var l = el("label", null, m[x[0]] + " "), s = el("select"); for (var i = 5; i <= 25; i++) { var o = el("option", null, i); o.value = i; s.appendChild(o); }
      s.onchange = function () { var e = al(); if (x[1]) w = +s.value; else h = +s.value; kur(e); }; l.appendChild(s); boyut.appendChild(l); return s;
    });
    arac.appendChild(dugme("arac altin", m.ileri, ileri)); arac.appendChild(dugme("arac", m.hepsi, hepsi)); arac.appendChild(dugme("arac", m.basa, function () { sifirla(); yazDurum(m.s_hazir); }));
    arac.appendChild(dugme("arac", m.temizle, function () { kur([[], []]); })); arac.appendChild(dugme("arac", m.ornek, function () { yukle(ORNEK.w, ORNEK.h, ORNEK.s); }));
    kok.insertBefore(yer, durum); kok.appendChild(arac); kok.appendChild(boyut); kok.appendChild(el("p", "n-not", m.s_yaz)); kok.appendChild(kutular);
    function al() { return [girdi.slice(0, h).map(function (g) { return g.value; }), girdi.slice(h).map(function (g) { return g.value; })]; }
    function ayir(s) { return (s.match(/\d+/g) || []).map(Number).filter(Boolean); }
    function kur(e) {
      sec[0].value = h; sec[1].value = w; girdi = []; kutular.textContent = "";
      [[m.s_satir, h, 0], [m.s_sutun, w, 1]].forEach(function (x) {
        var d = el("fieldset"), i; d.appendChild(el("legend", null, x[0]));
        for (i = 0; i < x[1]; i++) (function (i) {
          var l = el("label"), g = el("input"); l.appendChild(el("span", null, i + 1)); g.inputMode = "decimal"; g.autocomplete = "off"; g.enterKeyHint = "next"; g.value = e && e[x[2]][i] || ""; g.setAttribute("aria-label", ad(x[2] ? h + i : i));
          g.oninput = function () { sifirla(); yazDurum(m.s_hazir); saklaGirdi(); };
          g.onkeydown = function (o) { if (o.key === "Enter" && girdi[girdi.indexOf(g) + 1]) { o.preventDefault(); girdi[girdi.indexOf(g) + 1].focus(); } };
          g.addEventListener("paste", function (o) { var s = (o.clipboardData.getData("text") || "").trim().split(/\r?\n/); if (s.length < 2) return; o.preventDefault(); var b = girdi.indexOf(g); s.forEach(function (y, j) { if (girdi[b + j]) girdi[b + j].value = y.trim(); }); sifirla(); saklaGirdi(); });
          l.appendChild(g); d.appendChild(l); girdi.push(g);
        })(i);
        kutular.appendChild(d);
      });
      hat = hatlar(w, h); z = Izgara(w, h); yer.textContent = ""; yer.appendChild(z.alan); sifirla(); yazDurum(m.s_hazir); saklaGirdi();
    }
    function saklaGirdi() { sakla("nono-cozucu", { w: w, h: h, s: al() }); }
    function ad(i) { return doldur(i < h ? m.s_st : m.s_sn, { n: i < h ? i + 1 : i - h + 1 }); }
    function sifirla() { k = c = null; zorunlu = {}; sayi = girdi.map(function (g) { return ayir(g.value); }); z.sayi(sayi); girdi.forEach(function (g, i) { z.sayiYeri[i].classList.toggle("bekliyor", !g.value.trim()); g.classList.remove("hatali"); }); z.ciz(Array(w * h).fill(0)); isaret(-1); }
    function isaret(x) { z.sayiYeri.forEach(function (y, i) { y.classList.toggle("bakilan", i === x); }); }
    function hazirla() {
      if (k) return true; var a = 0, b = 0, i;
      for (i = 0; i < girdi.length; i++) {
        var t = sayi[i].reduce(function (p, q) { return p + q; }, 0), eksik = !girdi[i].value.trim(), uzun = t + sayi[i].length - 1 > hat[i].length;
        if (eksik || uzun) { girdi[i].classList.add("hatali"); yazDurum(doldur(eksik ? m.s_eksik : m.s_uzun, { h: ad(i) }), 1); return false; } if (i < h) a += t; else b += t;
      }
      if (a !== b) { yazDurum(doldur(m.s_toplam, { a: a, b: b }), 1); return false; }
      c = coz(w, h, sayi, 3000); if (!c.l.length) { yazDurum(c.sure ? m.s_sure : m.s_yok, 1); return false; }
      k = Array(w * h).fill(0); return true;
    }
    function son(ek) { return k.indexOf(0) < 0 ? ek + " " + m.s_bitti : ek; }
    function ileri() {
      if (!hazirla()) return; if (k.indexOf(0) < 0) { yazDurum(m.s_bitti); return; }
      var en = [], yer_ = -1, i, j; hat.forEach(function (x, i) { var y = satirCoz(x.map(function (q) { return k[q]; }), sayi[i]), l = x.filter(function (q, j) { return y[j] && !k[q]; }); if (l.length > en.length) { en = l; yer_ = i; c.y = y; } });
      olay("nono_cozucu_adim");
      if (yer_ >= 0) {
        var d = 0; hat[yer_].forEach(function (q, j) { if (en.indexOf(q) >= 0) { k[q] = c.y[j]; if (c.y[j] === 1) d++; } });
        z.ciz(k, en); isaret(yer_); yazDurum(son(doldur(m.s_adim, { h: ad(yer_), s: sayi[yer_].join(" ") || 0, d: d, b: en.length - d }))); return;
      }
      isaret(-1);
      // Tek satırla ilerlenmiyor: bir kareyi dene, çelişki çıkarsa tersi kesindir
      for (i = 0; i < k.length; i++) if (!k[i]) for (j = 1; j < 3; j++) { var y2 = k.slice(); y2[i] = j; if (!yay(y2, hat, sayi, [Math.floor(i / w), h + i % w])) { k[i] = 3 - j; z.ciz(k, [i]); yazDurum(son(j === 2 ? m.s_dene_d : m.s_dene_b)); return; } }
      if (c.l.length > 1) { z.ciz(k); yazDurum(m.s_cok, 1); return; }
      i = k.indexOf(0); k[i] = c.l[0][i]; z.ciz(k, [i]); yazDurum(son(m.s_cozumden));
    }
    function hepsi() { if (!hazirla()) return; olay("nono_cozucu_hepsi"); isaret(-1); k = c.l[0].slice(); z.ciz(k); yazDurum(c.l.length > 1 ? m.s_cok : m.s_bitti, c.l.length > 1); }
    function yukle(w2, h2, s) { w = w2; h = h2; kur(s.split("|").map(function (x) { return x.split(","); })); }
    var t = oku("nono-cozucu"); if (t && t.w >= 5 && t.w <= 25 && t.h >= 5 && t.h <= 25 && t.s && t.s.length === 2) { w = t.w; h = t.h; kur(t.s); } else kur([[], []]);
    N.yukle = yukle;
  }

  N.motor = { coz: coz, sayilar: sayilar, hatlar: hatlar, satirCoz: satirCoz, kodla: kodla, kodAc: coz_ };
  if (N.tip === "coz") cozucu();
  else {
    var gelen = coz_(location.hash);
    if (gelen) oyna(gelen); else { yapici(); if (location.hash.length > 1) yazDurum(m.y_bozuk, 1); }
    window.addEventListener("hashchange", function () { location.reload(); });
  }
})();
