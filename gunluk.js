// Günlük bulmacalar: Casebound vakası ("vaka") ve Bulmivo Taç ("tac"). Veri araclar/gunluk/ ile üretilir.
// Sayfa window.GUNLUK verir: {tur, dil, veri, paylas, m: metinler}. İlerleme yalnız bu tarayıcıda (localStorage) durur.
(function () {
  "use strict";
  var G = window.GUNLUK, kok = document.getElementById("bulmaca");
  if (!G || !kok) return;
  var ADET = 364, PARCA = 28, m = G.m;

  function gunNo() {
    var d = new Date();
    var no = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(2026, 11, 22)) / 864e5) + 1;
    var dene = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) && location.search.match(/[?&]gun=(\d+)/);
    return dene ? +dene[1] : Math.max(1, no);
  }
  // Arşiv: ?tarih=2026-12-20 son 30 günden birini açar. İlk günden (22 Aralık 2026) önceki tarihler listenin sonundaki bulmacaları gösterir.
  var ARSIV = 30, bugun = gunNo(), no = bugun, arsiv = false;
  function tarih(n) { return new Date(2026, 11, 21 + n, 12); }
  function tarihKodu(n) { var t = tarih(n); return t.getFullYear() + "-" + ("0" + (t.getMonth() + 1)).slice(-2) + "-" + ("0" + t.getDate()).slice(-2); }
  (function () {
    var q = location.search.match(/[?&]tarih=(\d{4}-\d\d-\d\d)/);
    for (var i = 1; q && i <= ARSIV; i++) if (tarihKodu(bugun - i) === q[1]) { no = bugun - i; arsiv = true; }
  })();
  var sira = ((no - 1) % ADET + ADET) % ADET;
  function tarihYaz(n) { return tarih(n).toLocaleDateString(G.dil, { day: "numeric", month: "short" }); }

  function el(ad, sinif, metin) { var x = document.createElement(ad); if (sinif) x.className = sinif; if (metin != null) x.textContent = metin; return x; }
  function dugme(sinif, metin, is) { var b = el("button", sinif, metin); b.type = "button"; if (is) b.onclick = is; return b; }
  function doldur(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function sureYaz(s) { var h = Math.floor(s / 3600), d = Math.floor(s / 60) % 60, n = s % 60; return (h ? h + ":" + (d < 10 ? "0" : "") : "") + d + ":" + (n < 10 ? "0" : "") + n; }
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function olay(ad) { if (window.gtag) gtag("event", ad, { oyun: G.oyun, bulmaca_no: no, arsiv: arsiv, sure: D.sure, ipucu: D.ipucu, transport_type: "beacon" }); }

  var TEMEL = "gunluk-" + G.tur, KAYIT = TEMEL + (arsiv ? "-a" + no : ""), D = oku(KAYIT);
  if (!arsiv && D && D.no !== no) yaz(TEMEL + "-a" + D.no, D); // dünden kalan bulmaca arşivde kaldığı yerden sürer
  try { Object.keys(localStorage).forEach(function (k) { var x = k.match(/^gunluk-(vaka|tac)-a(-?\d+)$/); if (x && +x[2] < bugun - ARSIV) localStorage.removeItem(k); }); } catch (e) {}
  if (!D || D.no !== no) D = { no: no, sure: 0, ipucu: 0, bitti: false, durum: null };
  function sakla() { yaz(KAYIT, D); }

  // Süre: ilk dokunuştan sonra ve sayfa görünürken işler.
  var isliyor = false, sureYeri = document.getElementById("b-sure");
  function basla() { if (!isliyor && !D.bitti) { isliyor = true; if (!D.basladi) { D.basladi = 1; olay("gunluk_basla"); } } }
  sureYeri.textContent = sureYaz(D.sure);
  setInterval(function () {
    if (!isliyor || D.bitti || document.hidden) return;
    D.sure++; sureYeri.textContent = sureYaz(D.sure); if (D.sure % 5 === 0) sakla();
  }, 1000);
  document.getElementById("b-no").textContent = arsiv ? tarihYaz(no) : "#" + no;

  var bildirim = document.getElementById("b-bildirim"), bz;
  function bildir(s) { bildirim.textContent = s; bildirim.classList.add("acik"); clearTimeout(bz); bz = setTimeout(function () { bildirim.classList.remove("acik"); }, 3200); }

  function seriGuncelle() {
    var k = TEMEL + "-seri", s = oku(k) || { son: 0, seri: 0 };
    if (s.son !== no) { s = { son: no, seri: s.son === no - 1 ? s.seri + 1 : 1 }; yaz(k, s); }
    return s.seri;
  }
  function seriGoster() {
    var s = oku(TEMEL + "-seri"), y = document.getElementById("b-seri"), var_ = s && s.seri && s.son >= bugun - 1;
    y.hidden = !var_; if (!var_) return;
    y.textContent = "🔥 " + s.seri; y.title = doldur(m.seri_gun, { n: s.seri }) + (s.son < bugun ? " · " + m.seri_bekliyor : ""); y.setAttribute("aria-label", y.title);
  }
  function arsivCiz() {
    var y = document.getElementById("b-arsiv"), liste = el("ul");
    for (var i = 1; i <= ARSIV; i++) {
      var n = bugun - i, k = oku(TEMEL + "-a" + n), bitmis = !!(k && k.bitti), li = el("li"), a = el("a", bitmis ? "cozuk" : k ? "yarim" : "", tarihYaz(n));
      if (n === bugun - 1 && !k) { var t = oku(TEMEL); if (t && t.no === n) a.className = t.bitti ? "cozuk" : "yarim"; }
      a.href = location.pathname + "?tarih=" + tarihKodu(n); a.rel = "nofollow";
      if (/cozuk/.test(a.className)) a.setAttribute("aria-label", tarihYaz(n) + ", " + m.cozuldu);
      if (n === no) a.setAttribute("aria-current", "page");
      li.appendChild(a); liste.appendChild(li);
    }
    y.textContent = ""; y.appendChild(liste);
  }

  function paylas() {
    var metin = G.ad + " · " + m.gunluk + " " + (arsiv ? tarihYaz(no) : "#" + no) + "\n⏱ " + sureYaz(D.sure) + " · " + m.ipucu_sayisi + ": " + D.ipucu + (arsiv ? "" : " · 🔥 " + D.seri) + "\n" + G.paylas + (arsiv ? "&tarih=" + tarihKodu(no) : "");
    olay("gunluk_paylas");
    if (navigator.share && matchMedia("(pointer:coarse)").matches) { navigator.share({ text: metin }).catch(function () {}); return; }
    if (navigator.clipboard) navigator.clipboard.writeText(metin).then(function () { bildir(m.kopya); }, function () { window.prompt("", metin); });
    else window.prompt("", metin);
  }

  function bitir(yeni, baslik, alt, resim) {
    if (yeni) { D.bitti = true; isliyor = false; if (!arsiv) D.seri = seriGuncelle(); sakla(); olay("gunluk_bitti"); seriGoster(); arsivCiz(); }
    var s = document.getElementById("b-sonuc"); s.textContent = "";
    if (resim) { var r = el("img", "s-resim"); r.src = resim; r.alt = ""; r.width = r.height = 72; s.appendChild(r); }
    s.appendChild(el("h2", null, baslik));
    if (alt) s.appendChild(el("p", "s-alt", alt));
    var ol = el("dl", "s-olcu");
    [[m.sure, sureYaz(D.sure)], [m.ipucu_sayisi, D.ipucu], [m.seri, D.seri]].slice(0, arsiv ? 2 : 3).forEach(function (x) { var k = el("div"); k.appendChild(el("dt", null, x[0])); k.appendChild(el("dd", null, x[1])); ol.appendChild(k); });
    s.appendChild(ol);
    s.appendChild(dugme("dugme", m.paylas, paylas));
    var geri = el("p", "s-geri"); s.appendChild(geri);
    if (arsiv) { var bg = el("a", null, m.bugune_don + " →"); bg.href = location.pathname; geri.appendChild(bg); }
    function say() {
      var d = new Date(), y = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1), k = Math.max(0, Math.floor((y - d) / 1000));
      geri.textContent = doldur(m.yeni, { t: [Math.floor(k / 3600), Math.floor(k / 60) % 60, k % 60].map(function (x) { return (x < 10 ? "0" : "") + x; }).join(":") });
      if (gunNo() !== no) location.reload();
    }
    if (!arsiv) { say(); setInterval(say, 1000); }
    s.hidden = false; kok.classList.add("bitti"); bildirim.classList.remove("acik");
    if (yeni) { s.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); s.focus({ preventScroll: true }); }
  }

  function getir(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function hata() { kok.textContent = ""; kok.appendChild(el("p", "b-hata", m.hata)); }

  // Ok tuşlarıyla karelerde gezinme
  function klavye(tahta, kareler, n) {
    tahta.addEventListener("keydown", function (e) {
      var i = kareler.indexOf(document.activeElement), r = Math.floor(i / n), c = i % n;
      if (i < 0) return;
      if (e.key === "ArrowUp" && r) i -= n; else if (e.key === "ArrowDown" && r < n - 1) i += n;
      else if (e.key === "ArrowLeft" && c) i--; else if (e.key === "ArrowRight" && c < n - 1) i++; else return;
      e.preventDefault(); kareler[i].focus();
    });
  }

  // ---------------------------------------------------------------- Casebound vakası
  function vaka(p, t) {
    var n = p.n, S = D.durum || { yer: p.kisi.map(function () { return -1; }), im: {} }, secili = -1, ele = false, ipucuKisi = -1;
    D.durum = S;
    var portre = function (k) { return "/casebound/medya/vaka/portre/" + p.kisi[k] + ".webp"; };
    var esyaAt = [], durulur = [], i;
    for (i = 0; i < n * n; i++) { esyaAt[i] = -1; durulur[i] = true; }
    p.esya.forEach(function (e, k) { for (var r = e[1]; r < e[1] + e[4]; r++) for (var c = e[2]; c < e[2] + e[3]; c++) { esyaAt[r * n + c] = k; durulur[r * n + c] = !!e[5]; } });

    document.getElementById("b-ad").textContent = t.ad;
    var sahne = el("div", "sahne"), tahta = el("div", "tahta v-tahta"), yan = el("div", "yan");
    tahta.style.setProperty("--n", n);
    var kareler = p.oda.map(function (o, k) {
      var r = Math.floor(k / n), c = k % n, b = dugme("kare", null, function () { dokun(k); });
      b.style.background = 'url("/casebound/medya/vaka/' + p.t + "/floor_" + p.odalar[o] + '.webp") center/cover, ' + p.renk[o];
      b.style.backgroundBlendMode = "multiply"; b.style.backgroundColor = p.renk[o];
      if (c < n - 1 && p.oda[k + 1] !== o) b.classList.add("d-sag"); if (r < n - 1 && p.oda[k + n] !== o) b.classList.add("d-alt");
      if (c && p.oda[k - 1] !== o) b.classList.add("d-sol"); if (r && p.oda[k - n] !== o) b.classList.add("d-ust");
      tahta.appendChild(b); return b;
    });
    p.esya.forEach(function (e) {
      var g = el("div", "esya" + (e[6] ? " donuk" : "")), im = el("img");
      g.style.cssText = "left:" + e[2] / n * 100 + "%;top:" + e[1] / n * 100 + "%;width:" + e[3] / n * 100 + "%;height:" + e[4] / n * 100 + "%;--w:" + e[3] + ";--h:" + e[4];
      im.src = "/casebound/medya/vaka/" + p.t + "/" + e[0] + ".webp"; im.alt = ""; g.appendChild(im); tahta.appendChild(g);
    });
    var ust = kareler.map(function (_, k) {
      var u = el("div", "ustluk"); u.style.cssText = "left:" + (k % n) / n * 100 + "%;top:" + Math.floor(k / n) / n * 100 + "%;width:" + 100 / n + "%;height:" + 100 / n + "%"; tahta.appendChild(u); return u;
    });
    t.oda.forEach(function (ad, o) {
      var k = p.oda.indexOf(o), gen = 1; while ((k + gen) % n && p.oda[k + gen] === o) gen++;
      var l = el("span", "oda-ad", ad); l.style.cssText = "left:" + (k % n) / n * 100 + "%;top:" + Math.floor(k / n) / n * 100 + "%;max-width:" + gen / n * 100 + "%"; tahta.appendChild(l);
    });
    klavye(tahta, kareler, n);

    var kisiler = el("div", "kisiler"), kd = p.kisi.map(function (_, k) {
      var b = dugme("kisi" + (k === p.kurban ? " kurban" : ""), null, function () { basla(); sec(secili === k ? -1 : k); });
      var im = el("img"); im.src = portre(k); im.alt = ""; im.width = im.height = 56; b.appendChild(im);
      b.appendChild(el("span", null, t.isim[k])); if (k === p.kurban) b.appendChild(el("small", null, m.kurban));
      kisiler.appendChild(b); return b;
    });
    var liste = el("ul", "ipuclari"), ld = p.ipucu.map(function (x, j) {
      var li = el("li"), b = dugme(null, null, function () { basla(); sec(x[0]); }), im = el("img"); im.src = portre(x[0]); im.alt = ""; im.width = im.height = 30;
      b.appendChild(im); b.appendChild(el("span", null, t.ipucu[j])); li.appendChild(b); liste.appendChild(li); return li;
    });
    var arac = el("div", "araclar"), eb = dugme("arac", null, function () { basla(); ele = !ele; ciz(); }), ib = dugme("arac altin", m.ipucu, ipucu);
    eb.innerHTML = '<span aria-hidden="true">×</span> '; eb.appendChild(document.createTextNode(m.ele));
    var sb = dugme("arac", m.bastan, function () { S.yer = S.yer.map(function () { return -1; }); S.im = {}; secili = ipucuKisi = -1; ele = false; sakla(); ciz(); });
    arac.appendChild(eb); arac.appendChild(sb); arac.appendChild(ib);
    yan.appendChild(kisiler); yan.appendChild(el("h2", "yan-bas", m.ipuclari)); yan.appendChild(liste);
    // Eşya adları: ipucundaki "koltuk" hangi çizim, dokunmatikte de belli olsun.
    var ad = el("ul", "esya-adlari"), gorulen = {};
    p.esya.forEach(function (e, k) {
      if (gorulen[e[0]]) return; gorulen[e[0]] = 1;
      var li = el("li"), im = el("img"); im.src = "/casebound/medya/vaka/" + p.t + "/" + e[0] + ".webp"; im.alt = ""; li.appendChild(im); li.appendChild(el("span", null, t.esya[k])); ad.appendChild(li);
    });
    sahne.appendChild(tahta); sahne.appendChild(yan); yan.appendChild(arac); yan.appendChild(ad); kok.textContent = ""; kok.appendChild(sahne);

    function sec(k) { secili = k; ciz(); }
    function dokun(k) {
      if (D.bitti) return; basla();
      var kim = S.yer.indexOf(k);
      if (ele) {
        if (!durulur[k] || kim >= 0) return;
        var a = (secili >= 0 ? secili : "h") + ":" + k; if (S.im[a]) delete S.im[a]; else S.im[a] = 1;
      } else if (kim >= 0) { if (secili === kim) S.yer[kim] = -1; else secili = kim; }
      else if (secili < 0) { kisiler.classList.remove("salla"); void kisiler.offsetWidth; kisiler.classList.add("salla"); return; }
      else if (durulur[k]) { S.yer[secili] = k; ciz(); return denetle(); }
      sakla(); ciz();
    }
    function denetle() {
      sakla(); if (S.yer.indexOf(-1) >= 0) return;
      var y = S.yer.filter(function (x, k) { return x !== p.cozum[k]; }).length;
      if (y) bildir(doldur(m.yanlis, { n: y })); else son(true);
    }
    function ipucu() {
      if (D.bitti) return; basla();
      var k = p.sira.filter(function (x) { return S.yer[x] !== p.cozum[x]; })[0];
      if (ipucuKisi !== k) { ipucuKisi = k; ele = false; sec(k); bildir(doldur(m.siradaki, { ad: t.isim[k] })); return; }
      var o = S.yer.indexOf(p.cozum[k]); if (o >= 0) S.yer[o] = -1;
      S.yer[k] = p.cozum[k]; D.ipucu++; ipucuKisi = -1; secili = k; ciz(); denetle();
    }
    function son(yeni) { secili = -1; ele = false; ciz(); bitir(yeni, m.cozuldu, t.son, portre(p.katil)); }
    function ciz() {
      var dolu = S.yer, cakisan = {};
      dolu.forEach(function (a, x) { dolu.forEach(function (b, y) { if (x < y && a >= 0 && b >= 0 && (a % n === b % n || Math.floor(a / n) === Math.floor(b / n))) cakisan[a] = cakisan[b] = 1; }); });
      kareler.forEach(function (b, k) {
        var kim = dolu.indexOf(k), u = ust[k], x = S.im["h:" + k] || (secili >= 0 && S.im[secili + ":" + k]);
        var kapali = dolu.some(function (a, j) { return a >= 0 && j !== secili && a !== k && (a % n === k % n || Math.floor(a / n) === Math.floor(k / n)); });
        u.className = "ustluk" + (secili >= 0 && kim < 0 && !durulur[k] ? " yasak" : "") + (kapali && kim < 0 && !D.bitti ? " kapali" : "") + (kim >= 0 && kim === secili ? " secili" : "") + (cakisan[k] ? " cakisan" : "") + (D.bitti && kim === p.katil ? " katil" : "");
        u.textContent = "";
        if (kim >= 0) { var im = el("img"); im.src = portre(kim); im.alt = ""; u.appendChild(im); } else if (x && durulur[k]) u.appendChild(el("i", null, "×"));
        b.setAttribute("aria-label", [Math.floor(k / n) + 1 + "-" + (k % n + 1), t.oda[p.oda[k]], esyaAt[k] >= 0 ? t.esya[esyaAt[k]] : "", kim >= 0 ? t.isim[kim] : x ? "×" : ""].filter(Boolean).join(", "));
        b.title = [t.oda[p.oda[k]], esyaAt[k] >= 0 ? t.esya[esyaAt[k]] : ""].filter(Boolean).join(" · ");
      });
      kd.forEach(function (b, k) { b.setAttribute("aria-pressed", k === secili); b.classList.toggle("yerlesti", dolu[k] >= 0); });
      ld.forEach(function (li, j) { var x = p.ipucu[j], ilgili = x[0] === secili || x[1] === secili; li.className = secili >= 0 ? (ilgili ? "ilgili" : "soluk-ip") : ""; });
      eb.setAttribute("aria-pressed", ele); tahta.classList.toggle("eleme", ele);
    }
    ciz(); if (D.bitti) son(false);
  }

  // ---------------------------------------------------------------- Bulmivo Taç
  function tac(p) {
    var n = p.n, S = D.durum || { k: Array(n * n).fill(0) }, k; D.durum = S;
    var sahne = el("div", "sahne tek"), tahta = el("div", "tahta t-tahta"); tahta.style.setProperty("--n", n);
    var TAC = '<svg viewBox="0 0 28 24" aria-hidden="true"><path d="M3 20h22l2-14-7 5-6-9-6 9-7-5z" fill="currentColor"/></svg>';
    var kareler = S.k.map(function (_, i) {
      var r = Math.floor(i / n), c = i % n, b = dugme("kare r" + p.b[i], null, function () { if (D.bitti) return; basla(); S.k[i] = (S.k[i] + 1) % 3; ciz(); denetle(); });
      if (c < n - 1 && p.b[i + 1] !== p.b[i]) b.classList.add("d-sag"); if (r < n - 1 && p.b[i + n] !== p.b[i]) b.classList.add("d-alt");
      if (c && p.b[i - 1] !== p.b[i]) b.classList.add("d-sol"); if (r && p.b[i - n] !== p.b[i]) b.classList.add("d-ust");
      tahta.appendChild(b); return b;
    });
    klavye(tahta, kareler, n);
    var arac = el("div", "araclar");
    arac.appendChild(dugme("arac", m.bastan, function () { if (D.bitti) return; S.k.fill(0); sakla(); ciz(); }));
    arac.appendChild(dugme("arac altin", m.ipucu, function () {
      if (D.bitti) return; basla();
      var hedef = p.c.filter(function (x) { return S.k[x] !== 2; })[0]; if (hedef == null) hedef = p.c[0];
      S.k.forEach(function (v, i) { if (v === 2 && p.c.indexOf(i) < 0 && carpisir(i, hedef)) S.k[i] = 0; });
      S.k[hedef] = 2; D.ipucu++; ciz(); kareler[hedef].classList.add("yeni"); denetle();
    }));
    sahne.appendChild(tahta); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne);
    function carpisir(a, b) {
      var ar = Math.floor(a / n), br = Math.floor(b / n), ac = a % n, bc = b % n;
      return ar === br || ac === bc || p.b[a] === p.b[b] || (Math.abs(ar - br) <= 1 && Math.abs(ac - bc) <= 1);
    }
    function hatalar() {
      var t = [], h = {}; S.k.forEach(function (v, i) { if (v === 2) t.push(i); });
      t.forEach(function (a, x) { t.forEach(function (b, y) { if (x < y && carpisir(a, b)) h[a] = h[b] = 1; }); }); return { t: t, h: h };
    }
    function denetle() { sakla(); var x = hatalar(); if (x.t.length === n && !Object.keys(x.h).length) { ciz(); bitir(true, m.cozuldu); } }
    function ciz() {
      var h = hatalar().h;
      kareler.forEach(function (b, i) {
        b.classList.remove("yeni"); b.classList.toggle("cakisan", !!h[i]); b.innerHTML = S.k[i] === 2 ? TAC : S.k[i] === 1 ? "<i>×</i>" : "";
        b.setAttribute("aria-label", (Math.floor(i / n) + 1) + "-" + (i % n + 1) + ", " + "ABCDEFGHI"[p.b[i]] + (S.k[i] === 2 ? ", " + G.tacAd : S.k[i] === 1 ? ", ×" : ""));
      });
    }
    ciz(); if (D.bitti) bitir(false, m.cozuldu);
  }

  seriGoster(); arsivCiz();
  if (arsiv) { var don = document.getElementById("b-don"); don.hidden = false; don.href = location.pathname; }
  if (G.tur === "vaka") {
    var parca = Math.floor(sira / PARCA);
    Promise.all([getir(G.veri + parca + ".json"), getir(G.veri + G.dil + "/" + parca + ".json")]).then(function (x) { vaka(x[0][sira % PARCA], x[1][sira % PARCA]); }).catch(hata);
  } else getir(G.veri + "tac.json").then(function (x) { tac(x[sira]); }).catch(hata);
})();
