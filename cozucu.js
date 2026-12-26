// Sudoku çözücü: sıradaki adımı nedeniyle gösterir. window.COZUCU = {m: metinler}. Hiçbir şey sunucuya gitmez.
(function () {
  "use strict";
  var m = window.COZUCU.m, kok = document.getElementById("cozucu"), durum = document.getElementById("c-durum");
  function el(t, c, y) { var x = document.createElement(t); if (c) x.className = c; if (y != null) x.textContent = y; return x; }
  function dugme(c, y, f) { var b = el("button", c, y); b.type = "button"; b.onclick = f; return b; }
  function doldur(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function olay(ad) { if (window.gtag) gtag("event", ad, { transport_type: "beacon" }); }
  var ORNEK = "000704005020010070000080002090006250600070008053200010400090000030060090200407000";
  var sat = [], sut = [], blok = [], birim = [], es = [], i, j;
  for (i = 0; i < 9; i++) { sat[i] = []; sut[i] = []; blok[i] = []; for (j = 0; j < 9; j++) { sat[i].push(i * 9 + j); sut[i].push(j * 9 + i); blok[i].push((Math.floor(i / 3) * 3 + Math.floor(j / 3)) * 9 + i % 3 * 3 + j % 3); } }
  birim = sat.concat(sut, blok);
  for (i = 0; i < 81; i++) { es[i] = {}; birim.forEach(function (b) { if (b.indexOf(i) >= 0) b.forEach(function (x) { if (x !== i) es[i][x] = 1; }); }); es[i] = Object.keys(es[i]).map(Number); }
  function hucre(k) { return "ABCDEFGHI"[k % 9] + (Math.floor(k / 9) + 1); }
  function bit(v) { return 1 << v; }
  function say(x) { var n = 0; while (x) { x &= x - 1; n++; } return n; }
  function rakamlar(x) { return [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(function (v) { return x & bit(v); }); }
  function blokNo(k) { return Math.floor(k / 27) * 3 + Math.floor(k % 9 / 3); }

  // k: rakamlar, y: kullanıcının yazdıkları (kalanını çözücü yazdı), a: adaylar (yalnız çözüm başlayınca), cozum: tek çözüm
  var k = Array(81).fill(0), y = Array(81).fill(false), a = null, cozum = null, secili = -1, vurgu = {}, adayGor = false;

  function cakisan() { return k.map(function (v, i) { return !!v && es[i].some(function (x) { return k[x] === v; }); }); }
  // En çok iki çözüm arar; en az adaylı kareden dallanır. Dönen: çözüm listesi
  function coz(t) {
    var s = [], g = t.slice();
    (function dal() {
      var en = 10, yer = -1, ad = 0, i, v;
      for (i = 0; i < 81; i++) if (!g[i]) { var x = 0; for (v = 0; v < 20; v++) x |= bit(g[es[i][v]]); x = ~x & 1022; var n = say(x); if (n < en) { en = n; yer = i; ad = x; if (n < 2) break; } }
      if (yer < 0) { s.push(g.slice()); return; }
      for (v = 1; v < 10 && s.length < 2; v++) if (ad & bit(v)) { g[yer] = v; dal(); g[yer] = 0; }
    })();
    return s;
  }
  function koy(i, v) { k[i] = v; a[i] = 0; es[i].forEach(function (x) { a[x] &= ~bit(v); }); }

  // Bir adım bulur: {metin, kareler, sil: [[kare, bitler]], koy: [kare, rakam]}. Kolaydan zora denenir.
  function adim() {
    var i, v, u, s;
    for (i = 0; i < 81; i++) if (!k[i] && say(a[i]) === 1) { v = rakamlar(a[i])[0]; return { metin: doldur(m.tek_aday, { h: hucre(i), v: v }), kareler: es[i].filter(function (x) { return k[x]; }), koy: [i, v] }; }
    var sira = blok.concat(sat, sut);
    for (u = 0; u < 27; u++) for (v = 1; v < 10; v++) { s = sira[u].filter(function (x) { return a[x] & bit(v); }); if (s.length === 1) return { metin: doldur(u < 9 ? m.tek_blok : u < 18 ? m.tek_satir : m.tek_sutun, { h: hucre(s[0]), v: v, n: u < 18 ? u % 9 + 1 : "ABCDEFGHI"[u % 9] }), kareler: sira[u], koy: [s[0], v] }; }
    // Blokta tek çizgide kalan rakam ya da çizgide tek blokta kalan rakam
    for (u = 0; u < 27; u++) for (v = 1; v < 10; v++) {
      s = sira[u].filter(function (x) { return a[x] & bit(v); }); if (s.length < 2 || s.length > 3) continue;
      var hedefler = u < 9 ? [sat[Math.floor(s[0] / 9)], sut[s[0] % 9]] : [blok[blokNo(s[0])]];
      for (var h = 0; h < hedefler.length; h++) {
        if (!s.every(function (x) { return hedefler[h].indexOf(x) >= 0; })) continue;
        var sil = hedefler[h].filter(function (x) { return s.indexOf(x) < 0 && a[x] & bit(v); });
        if (sil.length) return { metin: doldur(u < 9 ? m.kilit_blok : m.kilit_cizgi, { v: v, k: s.map(hucre).join(", "), s: sil.map(hucre).join(", ") }), kareler: s, sil: sil.map(function (x) { return [x, bit(v)]; }) };
      }
    }
    // Açık ikili / üçlü, sonra gizli ikili
    for (var n = 2; n < 4; n++) for (u = 0; u < 27; u++) {
      var bos = sira[u].filter(function (x) { return a[x] && say(a[x]) <= n; }), bul = kume(bos, n, function (l) { return say(l.reduce(function (t, x) { return t | a[x]; }, 0)) === n; }, function (l) {
        var b = l.reduce(function (t, x) { return t | a[x]; }, 0); return sira[u].filter(function (x) { return l.indexOf(x) < 0 && a[x] & b; }).map(function (x) { return [x, a[x] & b]; });
      });
      if (bul) return { metin: doldur(m.acik_kume, { k: bul.l.map(hucre).join(", "), r: rakamlar(bul.l.reduce(function (t, x) { return t | a[x]; }, 0)).join(", "), s: bul.sil.map(function (x) { return hucre(x[0]); }).join(", ") }), kareler: bul.l, sil: bul.sil };
    }
    for (u = 0; u < 27; u++) for (v = 1; v < 9; v++) for (var w = v + 1; w < 10; w++) {
      var cift = bit(v) | bit(w), s1 = sira[u].filter(function (x) { return a[x] & bit(v); }), s2 = sira[u].filter(function (x) { return a[x] & bit(w); });
      if (s1.length !== 2 || s2.length !== 2 || s1[0] !== s2[0] || s1[1] !== s2[1]) continue;
      var f = s1.filter(function (x) { return a[x] & ~cift; }).map(function (x) { return [x, a[x] & ~cift]; });
      if (f.length) return { metin: doldur(m.gizli_ikili, { r: v + ", " + w, k: s1.map(hucre).join(", ") }), kareler: s1, sil: f };
    }
    // X-Wing: rakam iki satırda (ya da sütunda) aynı iki yerde
    for (var yon = 0; yon < 2; yon++) for (v = 1; v < 10; v++) for (u = 0; u < 8; u++) for (w = u + 1; w < 9; w++) {
      var c1 = yon ? sut : sat, c2 = yon ? sat : sut, p = function (q) { return c1[q].map(function (x, z) { return a[x] & bit(v) ? z : -1; }).filter(function (z) { return z >= 0; }); }, p1 = p(u), p2 = p(w);
      if (p1.length !== 2 || p2.length !== 2 || p1[0] !== p2[0] || p1[1] !== p2[1]) continue;
      var d4 = [c1[u][p1[0]], c1[u][p1[1]], c1[w][p1[0]], c1[w][p1[1]]], sl = c2[p1[0]].concat(c2[p1[1]]).filter(function (x) { return d4.indexOf(x) < 0 && a[x] & bit(v); });
      if (sl.length) return { metin: doldur(m.xwing, { v: v, k: d4.map(hucre).join(", "), s: sl.map(hucre).join(", ") }), kareler: d4, sil: sl.map(function (x) { return [x, bit(v)]; }) };
    }
    // Buradan sonrası daha ileri teknik ister: en az adaylı kareyi çözümden aç
    var en = 10, yer = -1; for (i = 0; i < 81; i++) if (!k[i] && say(a[i]) < en) { en = say(a[i]); yer = i; }
    return { metin: doldur(m.cozumden, { h: hucre(yer), v: cozum[yer] }), kareler: [], koy: [yer, cozum[yer]] };
  }
  function kume(l, n, uygun, sil) {
    var cikan = null;
    (function sec(b, t) { if (cikan) return; if (t.length === n) { if (uygun(t)) { var s = sil(t); if (s.length) cikan = { l: t, sil: s }; } return; } for (var i = b; i < l.length; i++) sec(i + 1, t.concat(l[i])); })(0, []);
    return cikan;
  }

  // Yazılan rakamları denetler; hazırsa adayları kurar
  function hazirla() {
    if (cozum) return true;
    var n = k.filter(Boolean).length, s;
    if (cakisan().some(Boolean)) return yazDurum(m.cakisma, 1);
    if (n < 17) return yazDurum(doldur(m.az, { n: n }), 1);
    s = coz(k);
    if (!s.length) return yazDurum(m.yok, 1);
    if (s.length > 1) return yazDurum(m.cok, 1);
    cozum = s[0]; a = k.map(function (v, i) { return v ? 0 : 1022 & ~es[i].reduce(function (t, x) { return t | bit(k[x]); }, 0); }); return true;
  }
  function yazDurum(s, uyari) { durum.textContent = s; durum.classList.toggle("uyari", !!uyari); return false; }
  function degisti() { a = cozum = null; vurgu = {}; adayGor = false; }

  function ileri() {
    if (!hazirla()) return ciz();
    if (k.indexOf(0) < 0) { yazDurum(m.bitti); return; }
    var s = adim(); vurgu = {}; s.kareler.forEach(function (x) { vurgu[x] = "neden"; });
    if (s.sil) { adayGor = true; s.sil.forEach(function (x) { a[x[0]] &= ~x[1]; vurgu[x[0]] = "silinen"; }); }
    if (s.koy) { koy(s.koy[0], s.koy[1]); vurgu[s.koy[0]] = "konan"; }
    secili = -1; yazDurum(s.metin + (k.indexOf(0) < 0 ? " " + m.bitti : "")); olay("cozucu_adim"); ciz();
  }
  function hepsi() { if (!hazirla()) return ciz(); k = cozum.slice(); a = k.map(function () { return 0; }); vurgu = {}; secili = -1; adayGor = false; yazDurum(m.bitti); olay("cozucu_hepsi"); ciz(); }
  function yazSayi(v) {
    if (secili < 0) return yazDurum(m.kare_sec, 1);
    if (cozum) k = k.map(function (x, i) { return y[i] ? x : 0; }); // çözüm sürerken değişiklik: yalnız kendi rakamların kalır
    k[secili] = v; y[secili] = !!v; degisti(); yazDurum(m.hazir);
    if (v && secili < 80) { secili++; kareler[secili].focus({ preventScroll: true }); }
    ciz();
  }
  function yukle(s) { k = s.split("").map(function (x) { return +x || 0; }); y = k.map(Boolean); degisti(); secili = -1; yazDurum(m.hazir); ciz(); }

  var tahta = el("div", "tahta n-tahta s-tahta c-tahta"), kenar = el("div", "c-alan"), ust = el("div", "c-ust"), sol = el("div", "c-sol");
  tahta.style.setProperty("--n", 9);
  for (i = 0; i < 9; i++) { ust.appendChild(el("span", null, "ABCDEFGHI"[i])); sol.appendChild(el("span", null, i + 1)); }
  var kareler = k.map(function (_, i) {
    var b = dugme("kare", null, function () { secili = i; ciz(); });
    if (i % 9 % 3 === 2 && i % 9 < 8) b.classList.add("d-sag"); if (i % 27 >= 18 && i < 72) b.classList.add("d-alt");
    b.addEventListener("focus", function () { if (secili !== i) { secili = i; ciz(); } }); tahta.appendChild(b); return b;
  });
  tahta.addEventListener("keydown", function (e) {
    var i = kareler.indexOf(document.activeElement), g = { ArrowUp: -9, ArrowDown: 9, ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (g && i >= 0) { e.preventDefault(); if (i + g >= 0 && i + g < 81) kareler[i + g].focus(); }
    else if (/^[1-9]$/.test(e.key)) yazSayi(+e.key);
    else if (e.key === "0" || e.key === " " || e.key === ".") { e.preventDefault(); yazSayi(0); if (secili >= 0 && secili < 80) kareler[secili + 1].focus(); }
    else if (e.key === "Backspace" || e.key === "Delete") { e.preventDefault(); if (e.key === "Backspace" && secili > 0 && !k[secili]) { secili--; kareler[secili].focus(); } yazSayi(0); }
  });
  document.addEventListener("paste", function (e) { var s = (e.clipboardData.getData("text") || "").replace(/[.*_-]/g, "0").replace(/\D/g, ""); if (s.length === 81) { e.preventDefault(); yukle(s); } });
  var tus = el("div", "tuslar c-tuslar"); [1, 2, 3, 4, 5, 6, 7, 8, 9, 0].forEach(function (v) { var b = dugme("tus", v || "⌫", function () { yazSayi(v); }); if (!v) b.setAttribute("aria-label", m.sil); tus.appendChild(b); });
  var arac = el("div", "araclar");
  arac.appendChild(dugme("arac altin", m.ileri, ileri)); arac.appendChild(dugme("arac", m.hepsi, hepsi));
  arac.appendChild(dugme("arac", m.basa, function () { k = k.map(function (x, i) { return y[i] ? x : 0; }); degisti(); yazDurum(m.hazir); ciz(); }));
  arac.appendChild(dugme("arac", m.temizle, function () { yukle("0".repeat(81)); }));
  arac.appendChild(dugme("arac", m.ornek, function () { yukle(ORNEK); }));
  kenar.appendChild(el("span")); kenar.appendChild(ust); kenar.appendChild(sol); kenar.appendChild(tahta);
  kok.appendChild(kenar); kok.appendChild(durum); kok.appendChild(tus); kok.appendChild(arac);

  function ciz() {
    var c = cakisan();
    kareler.forEach(function (b, i) {
      b.className = b.className.replace(/ (sabit|secili|cakisan|neden|silinen|konan)\b/g, "") + (y[i] ? " sabit" : "") + (i === secili ? " secili" : "") + (c[i] ? " cakisan" : "") + (vurgu[i] ? " " + vurgu[i] : "");
      b.textContent = k[i] || "";
      if (!k[i] && a && adayGor) { var s = el("span", "aday"); for (var v = 1; v < 10; v++) s.appendChild(el("i", null, a[i] & bit(v) ? v : "")); b.appendChild(s); }
      b.setAttribute("aria-label", hucre(i) + (k[i] ? ", " + k[i] : ""));
    });
  }
  yazDurum(m.hazir); ciz();
  window.COZUCU.yukle = yukle;
})();
