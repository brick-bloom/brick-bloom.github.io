// Günlük bulmacalar: Casebound vakası ("vaka"), Bulmivo Taç ("tac"), Nonogram ("nono"), Sudoku ("sudoku"), Binairo ("ikili") ve Köprüler ("kopru"). Veri araclar/gunluk/ ile üretilir.
// Sayfa window.GUNLUK verir: {tur, dil, veri, paylas, m: metinler}. İlerleme yalnız bu tarayıcıda (localStorage) durur.
(function () {
  "use strict";
  var G = window.GUNLUK, kok = document.getElementById("bulmaca");
  if (!G || !kok) return;
  // Haftanın büyük bulmacası: G.haftalik = {sira: [tür, ...], turler: {tür: ayar}}. Hafta pazar başlar; 54 hafta, türler sırayla.
  var HAFTA = G.haftalik, ADET = HAFTA ? 54 : 364, PARCA = 28, m = G.m;

  function gunNo() {
    var d = new Date();
    var no = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(2026, 11, HAFTA ? 20 : 22)) / 864e5) + 1;
    if (HAFTA) no = Math.ceil(no / 7);
    var dene = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) && location.search.match(/[?&]gun=(\d+)/);
    return dene ? +dene[1] : Math.max(1, no);
  }
  // Arşiv: ?tarih=2026-12-20 son 30 günden birini açar. İlk günden (22 Aralık 2026) önceki tarihler listenin sonundaki bulmacaları gösterir.
  var ARSIV = HAFTA ? 12 : 30, bugun = gunNo(), no = bugun, arsiv = false, bulundu = false;
  function tarih(n) { return new Date(2026, 11, HAFTA ? 13 + 7 * n : 21 + n, 12); }
  function tarihKodu(n) { var t = tarih(n); return t.getFullYear() + "-" + ("0" + (t.getMonth() + 1)).slice(-2) + "-" + ("0" + t.getDate()).slice(-2); }
  (function () {
    var q = !G.gomulu && location.search.match(/[?&]tarih=(\d{4}-\d\d-\d\d)/);
    // i = -1: saat dilimi ileride olan arkadaşın gönderdiği yarının bulmacası
    for (var i = -1; q && i <= ARSIV; i++) if (tarihKodu(bugun - i) === q[1]) { no = bugun - i; arsiv = i !== 0; bulundu = true; }
  })();
  // Alıştırma: G.alistirma = {adet, adlar: [kolay, orta, zor]}. ?seviye=1-3&no=1-60; numara yoksa o seviyenin çözülmemiş ilk bulmacası. Seri ve meydan okuma yoktur.
  var AL = G.alistirma, sev = 1;
  function alKayit(n) { return "alistirma-" + G.tur + "-" + sev + "-" + n; }
  function alAdres(s, n) { return location.pathname + "?seviye=" + s + (n ? "&no=" + n : ""); }
  function alSiradaki(n) { for (var i = 0; i < AL.adet; i++) { var x = (n - 1 + i) % AL.adet + 1, k = oku(alKayit(x)); if (!k || !k.bitti) return x; } return (n - 1) % AL.adet + 1; }
  if (AL) {
    var qs = location.search.match(/[?&]seviye=([1-3])(?:&|$)/), qn = location.search.match(/[?&]no=(\d{1,3})(?:&|$)/);
    sev = qs ? +qs[1] : oku("alistirma-" + G.tur) || 1; yaz("alistirma-" + G.tur, sev);
    no = qn && +qn[1] >= 1 && +qn[1] <= AL.adet ? +qn[1] : alSiradaki(1); bugun = no; arsiv = true;
  }
  function siraNo(n) { return ((n - 1) % ADET + ADET) % ADET; }
  function haftaTuru(n) { return HAFTA.sira[siraNo(n) % HAFTA.sira.length]; }
  var sira = siraNo(no);
  if (HAFTA) {
    G.tur = haftaTuru(no); var ek = HAFTA.turler[G.tur]; G.oyun = ek.oyun; G.ad = ek.ad; G.turAd = ek.turAd; m = Object.assign({}, m, ek.m);
    document.querySelectorAll("[data-tur]").forEach(function (x) { x.hidden = x.getAttribute("data-tur") !== G.tur; });
    document.getElementById("b-ad").textContent = G.turAd;
  }
  function tarihYaz(n) { return tarih(n).toLocaleDateString(G.dil, { day: "numeric", month: "short" }); }

  function el(ad, sinif, metin) { var x = document.createElement(ad); if (sinif) x.className = sinif; if (metin != null) x.textContent = metin; return x; }
  function dugme(sinif, metin, is) { var b = el("button", sinif, metin); b.type = "button"; if (is) b.onclick = is; return b; }
  function doldur(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function sureYaz(s) { var h = Math.floor(s / 3600), d = Math.floor(s / 60) % 60, n = s % 60; return (h ? h + ":" + (d < 10 ? "0" : "") : "") + d + ":" + (n < 10 ? "0" : "") + n; }
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function olay(ad) { if (window.gtag) gtag("event", AL ? ad.replace("gunluk", "alistirma") : HAFTA ? ad.replace("gunluk", "haftalik") : ad, { oyun: G.oyun, bulmaca_no: no, arsiv: arsiv, seviye: AL ? sev : 0, sure: D.sure, ipucu: D.ipucu, transport_type: "beacon" }); }

  var TEMEL = AL ? "alistirma-" + G.tur + "-" + sev : HAFTA ? "haftalik" : "gunluk-" + G.tur, KAYIT = AL ? alKayit(no) : TEMEL + (arsiv ? "-a" + no : ""), D = oku(TEMEL);
  if (D && D.no !== bugun) { yaz(TEMEL + "-a" + D.no, D); try { localStorage.removeItem(TEMEL); } catch (e) {} } // dünden kalan bulmaca arşivde kaldığı yerden sürer
  D = oku(KAYIT) || (arsiv ? null : oku(TEMEL + "-a" + no));
  // Arşivden düşen günlük kayıtlar silinir; sayısı ve en iyi süresi "Benim sayfam" için gunluk-ozet'te kalır: {tür: [çözülen, ipucusuz en iyi süre]}
  if (!AL && !HAFTA) try {
    Object.keys(localStorage).forEach(function (k) {
      var x = k.match(/^gunluk-(vaka|tac|nono|sudoku|ikili|kopru)-a(-?\d+)$/), r, o, t; if (!x || +x[2] >= bugun - ARSIV) return;
      if ((r = oku(k)) && r.bitti) { o = oku("gunluk-ozet") || {}; t = o[x[1]] || [0, 0]; t[0]++; if (!r.ipucu && r.sure && (!t[1] || r.sure < t[1])) t[1] = r.sure; o[x[1]] = t; yaz("gunluk-ozet", o); }
      localStorage.removeItem(k);
    });
  } catch (e) {}
  if (!D || D.no !== no) D = { no: no, sure: 0, ipucu: 0, bitti: false, durum: null };
  function sakla() { yaz(KAYIT, D); }

  // Meydan okuma: ?tarih=…&rakip=<saniye>-<ipucu>. Yalnız sayı taşır; sonuç gönderenin kendi beyanıdır.
  var rakip = (function () {
    var q = bulundu && location.search.match(/[?&]rakip=(\d{1,5})-(\d{1,2})(?:&|$)/);
    return q && !(D.bitti && D.sure === +q[1] && D.ipucu === +q[2]) ? { sure: +q[1], ipucu: +q[2] } : null; // kendi bağlantısını açan görmez
  })();

  // Süre: ilk dokunuştan sonra ve sayfa görünürken işler.
  var isliyor = false, sureYeri = document.getElementById("b-sure");
  function basla() { if (!isliyor && !D.bitti) { isliyor = true; if (!D.basladi) { D.basladi = 1; olay("gunluk_basla"); } } }
  sureYeri.textContent = sureYaz(D.sure);
  setInterval(function () {
    if (!isliyor || D.bitti || document.hidden) return;
    D.sure++; sureYeri.textContent = sureYaz(D.sure); if (D.sure % 5 === 0) sakla();
  }, 1000);
  document.getElementById("b-no").textContent = AL ? AL.adlar[sev - 1] + " #" + no : arsiv || HAFTA ? tarihYaz(no) : "#" + no;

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
    var y = document.getElementById("b-arsiv"); if (!y) return;
    var liste = el("ul");
    for (var a1 = 1; AL && a1 <= AL.adet; a1++) {
      var ka = oku(alKayit(a1)), la = el("li"), aa = el("a", ka && ka.bitti ? "cozuk" : ka ? "yarim" : "", a1); aa.href = alAdres(sev, a1); aa.rel = "nofollow";
      if (ka && ka.bitti) aa.setAttribute("aria-label", a1 + ", " + m.cozuldu); if (a1 === no) aa.setAttribute("aria-current", "page");
      la.appendChild(aa); liste.appendChild(la);
    }
    if (AL) { y.textContent = ""; y.appendChild(liste); return; }
    for (var i = 1; i <= ARSIV; i++) {
      var n = bugun - i, k = oku(TEMEL + "-a" + n), bitmis = !!(k && k.bitti), li = el("li"), a = el("a", bitmis ? "cozuk" : k ? "yarim" : "", tarihYaz(n));
      if (n === bugun - 1 && !k) { var t = oku(TEMEL); if (t && t.no === n) a.className = t.bitti ? "cozuk" : "yarim"; }
      if (HAFTA) a.appendChild(el("small", null, HAFTA.turler[haftaTuru(n)].turAd));
      a.href = location.pathname + "?tarih=" + tarihKodu(n); a.rel = "nofollow";
      if (/cozuk/.test(a.className)) a.setAttribute("aria-label", tarihYaz(n) + ", " + m.cozuldu);
      if (n === no) a.setAttribute("aria-current", "page");
      li.appendChild(a); liste.appendChild(li);
    }
    y.textContent = ""; y.appendChild(liste);
  }

  function gonder(metin) {
    if (navigator.share && matchMedia("(pointer:coarse)").matches) { navigator.share({ text: metin }).catch(function () {}); return; }
    if (navigator.clipboard) navigator.clipboard.writeText(metin).then(function () { bildir(m.kopya); }, function () { window.prompt("", metin); });
    else window.prompt("", metin);
  }
  function meydanOku() {
    olay("meydan_gonder");
    gonder(G.ad + " · " + m.gunluk + "\n" + doldur(m.meydan_metin, { sure: sureYaz(D.sure), ipucu: D.ipucu }) + "\n" + G.sayfa + "?tarih=" + tarihKodu(no) + "&rakip=" + D.sure + "-" + D.ipucu + "&utm_source=paylas&utm_medium=meydan");
  }
  function paylas() {
    if (AL) { olay("gunluk_paylas"); gonder(G.ad + " · " + m.gunluk + " · " + AL.adlar[sev - 1] + " #" + no + "\n⏱ " + sureYaz(D.sure) + " · " + m.ipucu_sayisi + ": " + D.ipucu + "\n" + G.paylas + "&seviye=" + sev + "&no=" + no); return; }
    var metin = G.ad + " · " + m.gunluk + " " + (arsiv || HAFTA ? tarihYaz(no) + (HAFTA ? " · " + G.turAd : "") : "#" + no) + "\n⏱ " + sureYaz(D.sure) + " · " + m.ipucu_sayisi + ": " + D.ipucu + (arsiv || HAFTA ? "" : " · 🔥 " + D.seri) + "\n" + G.paylas + (arsiv || HAFTA ? "&tarih=" + tarihKodu(no) : "");
    olay("gunluk_paylas"); gonder(metin);
  }

  // Haftalık sonuç kartı: 1080×1080 resim. Önceden çizilir; iPhone paylaşım penceresini yalnız dokunuş anında açıyor.
  function kartDugmesi(yer) {
    var c = el("canvas"), x = c.getContext("2d"), im = new Image(), dosya = null, b;
    c.width = c.height = 1080; if (!x || !c.toBlob) return;
    b = dugme("dugme ikinci", m.kart, function () {
      if (!dosya) return; olay("gunluk_kart");
      if (navigator.canShare && navigator.canShare({ files: [dosya] }) && matchMedia("(pointer:coarse)").matches) { navigator.share({ files: [dosya] }).catch(function () {}); return; }
      var a = el("a"); a.href = URL.createObjectURL(dosya); a.download = dosya.name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    });
    function yazi(s, y, boy, renk, kalin) { do { x.font = (kalin || 700) + " " + boy + "px system-ui, -apple-system, sans-serif"; boy -= 2; } while (boy > 20 && x.measureText(s).width > 900); x.fillStyle = renk; x.fillText(s, 540, y); }
    im.onload = function () {
      x.fillStyle = "#10141f"; x.fillRect(0, 0, 1080, 1080); x.textAlign = "center";
      ["#d2a689", "#e2d878", "#cfd9bf", "#c4f3e5", "#accdcd", "#b1abed", "#cba5d4", "#f3c4f3", "#e892ab"].forEach(function (r, i) { x.fillStyle = r; x.fillRect(i * 120, 0, 120, 28); x.fillRect((8 - i) * 120, 1052, 120, 28); });
      x.save(); x.beginPath(); if (x.roundRect) x.roundRect(450, 110, 180, 180, 40); else x.rect(450, 110, 180, 180); x.clip(); x.drawImage(im, 450, 110, 180, 180); x.restore();
      yazi(m.gunluk, 380, 58, "#f1ebdd", 800); yazi(G.turAd + " · " + tarih(no).toLocaleDateString(G.dil, { day: "numeric", month: "long", year: "numeric" }), 446, 38, "#a9afbf", 600);
      yazi(m.cozuldu, 570, 60, "#f0a83c", 800); yazi(sureYaz(D.sure), 760, 190, "#f1ebdd", 800); yazi(m.ipucu_sayisi + ": " + D.ipucu, 850, 48, "#f1ebdd", 700);
      yazi("brick-bloom.github.io", 975, 40, "#a9afbf", 600);
      c.toBlob(function (r) { if (r) { dosya = new File([r], "brick-bloom-" + tarihKodu(no) + ".png", { type: "image/png" }); yer.appendChild(b); } }, "image/png");
    };
    im.src = "/" + G.oyun + "/medya/ikon.png";
  }

  function bitir(yeni, baslik, alt, resim) {
    if (yeni) { D.bitti = true; isliyor = false; if (!arsiv && !HAFTA) D.seri = seriGuncelle(); sakla(); olay("gunluk_bitti"); if (window.nisanVer) window.nisanVer(G.tur); seriGoster(); arsivCiz(); }
    var s = document.getElementById("b-sonuc"); s.textContent = "";
    if (resim) { var r = el("img", "s-resim"); r.src = resim; r.alt = ""; r.width = r.height = 72; s.appendChild(r); }
    s.appendChild(el("h2", null, baslik));
    if (alt) s.appendChild(el("p", "s-alt", alt));
    var ol = el("dl", "s-olcu");
    [[m.sure, sureYaz(D.sure)], [m.ipucu_sayisi, D.ipucu], [m.seri, D.seri]].slice(0, arsiv || HAFTA ? 2 : 3).forEach(function (x) { var k = el("div"); k.appendChild(el("dt", null, x[0])); k.appendChild(el("dd", null, x[1])); ol.appendChild(k); });
    s.appendChild(ol);
    if (rakip) {
      var fark = D.ipucu - rakip.ipucu || D.sure - rakip.sure, r2 = el("div", "s-rakip"), cift = el("p", "s-cift");
      r2.appendChild(el("strong", null, fark < 0 ? m.meydan_kazandin : fark > 0 ? m.meydan_kaybettin : m.meydan_berabere));
      [[m.sen, D, fark <= 0], [m.arkadas, rakip, fark >= 0]].forEach(function (x) { cift.appendChild(el("span", x[2] ? "onde" : "", x[0] + ": " + sureYaz(x[1].sure) + " · " + m.ipucu + ": " + x[1].ipucu)); });
      r2.appendChild(cift); r2.appendChild(el("small", null, m.meydan_kural)); s.appendChild(r2);
      if (yeni) olay(fark < 0 ? "meydan_kazandi" : "meydan_bitti");
    }
    var dg = el("div", "s-dugmeler"); if (AL) { var sn = el("a", "dugme", m.al_sonraki + " →"); sn.href = alAdres(sev, alSiradaki(no % AL.adet + 1)); sn.rel = "nofollow"; dg.appendChild(sn); } else dg.appendChild(dugme("dugme", m.meydan, meydanOku)); dg.appendChild(dugme("dugme ikinci", m.paylas, paylas)); s.appendChild(dg);
    if (HAFTA) kartDugmesi(dg);
    var geri = el("p", "s-geri"); s.appendChild(geri);
    if (G.alistir) { var ag = el("a", null, m.al_daha + " →"); ag.href = G.alistir; var ap = el("p", "s-geri"); ap.appendChild(ag); s.appendChild(ap); }
    if (arsiv && !AL) { var bg = el("a", null, m.bugune_don + " →"); bg.href = location.pathname; geri.appendChild(bg); }
    function say() {
      var d = new Date(), y = HAFTA ? tarih(no + 1) : new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1); y.setHours(0, 0, 0, 0);
      var k = Math.max(0, Math.floor((y - d) / 1000)), gun = Math.floor(k / 86400), on = gun ? new Intl.NumberFormat(G.dil, { style: "unit", unit: "day", unitDisplay: "long" }).format(gun) + " " : ""; k -= gun * 86400;
      geri.textContent = doldur(m.yeni, { t: on + [Math.floor(k / 3600), Math.floor(k / 60) % 60, k % 60].map(function (x) { return (x < 10 ? "0" : "") + x; }).join(":") });
      if (gunNo() !== no) location.reload();
    }
    if (!arsiv) { say(); setInterval(say, 1000); }
    s.hidden = false; kok.classList.add("bitti"); bildirim.classList.remove("acik");
    if (yeni && !G.gomulu) { s.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); s.focus({ preventScroll: true }); }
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
    var yer = el("div", "t-yer"); yer.appendChild(tahta); sahne.appendChild(yer); sahne.appendChild(yan); yan.appendChild(arac); yan.appendChild(ad); kok.textContent = ""; kok.appendChild(sahne); oturt(yer, tahta, n);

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
    var yer = el("div", "t-yer"); yer.appendChild(tahta); sahne.appendChild(yer); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne); oturt(yer, tahta, n);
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

  // Tahtayı ekrana sığdırır ve kareleri tam ekran pikseline oturtur: küsuratlı karede çizgiler düzensiz ve bulanık çıkıyor.
  function oturt(yer, tahta, n, pay) {
    var onceki = "";
    function olc() {
      var o = window.devicePixelRatio || 1, p = pay ? pay() : { en: 0, boy: 0 }, en = Math.min(yer.clientWidth, 560) - p.en, boy = Math.max(300, window.innerHeight - 130) - p.boy;
      var kare = Math.max(16, Math.floor((Math.min(en, boy) - 8) * o / n) / o), w = kare * n + 8, anahtar = [w, yer.clientWidth, o].join();
      if (anahtar === onceki) return; onceki = anahtar;
      tahta.style.width = tahta.style.height = w + "px"; yer.style.padding = "0";
      var r = tahta.getBoundingClientRect(), kay = function (x) { return (Math.ceil(x * o - .01) - x * o) / o; };
      yer.style.paddingLeft = 2 * kay(r.left) + "px"; yer.style.paddingTop = kay(r.top + window.scrollY) + "px"; // ortalı olduğu için sol pay iki kat
    }
    olc(); if (window.ResizeObserver) new ResizeObserver(olc).observe(yer); window.addEventListener("resize", olc);
    if (document.fonts) document.fonts.ready.then(function () { onceki = ""; olc(); });
  }

  // ---------------------------------------------------------------- Bulmivo Nonogram
  function nono(p) {
    var n = p.n, S = D.durum || { k: Array(n * n).fill(0) }, mod = 1, son = -1, deger = 0; D.durum = S; // 0 boş, 1 dolu, 2 ×
    var hat = []; // önce satırlar, sonra sütunlar: kare numaraları
    for (var i = 0; i < 2 * n; i++) { hat[i] = []; for (var j = 0; j < n; j++) hat[i].push(i < n ? i * n + j : j * n + i - n); }
    function grup(v) { var g = [], u = 0; v.concat(0).forEach(function (x) { if (x) u++; else if (u) { g.push(u); u = 0; } }); return g; }
    var sayi = hat.map(function (h) { return grup(h.map(function (k) { return +p.s[k]; })); });
    var sahne = el("div", "sahne tek"), alan = el("div", "n-alan"), sut = el("div", "n-sut"), sat = el("div", "n-sat"), tahta = el("div", "tahta n-tahta"); if (n > 10) alan.classList.add("n-buyuk");
    alan.style.setProperty("--n", n);
    var sayiYeri = sayi.map(function (g, i) { var y = el("span"); g.forEach(function (x) { y.appendChild(el("b", null, x)); }); (i < n ? sat : sut).appendChild(y); return y; });
    var kareler = S.k.map(function (_, k) {
      var b = dugme("kare", null, function (e) { if (e.detail === 0) { vur(k); birak(); } }); // yalnız klavye; dokunuş ve fare aşağıda
      if (n >= 10 && k % n < n - 1 && k % n % 5 === 4) b.classList.add("d-sag"); if (n >= 10 && k < n * (n - 1) && Math.floor(k / n) % 5 === 4) b.classList.add("d-alt");
      tahta.appendChild(b); return b;
    });
    klavye(tahta, kareler, n);
    alan.appendChild(el("div")); alan.appendChild(sut); alan.appendChild(sat); alan.appendChild(tahta);
    var arac = el("div", "araclar"), modlar = [[1, "■ ", m.boya], [2, "× ", m.bos]].map(function (x) { var b = dugme("arac mod", x[1] + x[2], function () { mod = x[0]; ciz(); }); arac.appendChild(b); return b; });
    arac.appendChild(dugme("arac", m.bastan, function () { if (D.bitti) return; S.k.fill(0); sakla(); ciz(); }));
    arac.appendChild(dugme("arac altin", m.ipucu, ipucu));
    sahne.appendChild(alan); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne);
    oturt(alan, tahta, n, function () { return { en: sat.offsetWidth + 4, boy: sut.offsetHeight + 4 }; });

    // Sürükleyerek boyama: ilk kare boyamayı ya da silmeyi belirler, sonrakiler başka işareti ezmez.
    function vur(k, m2) { if (D.bitti) return; basla(); var x = m2 || mod; deger = S.k[k] === x ? 0 : x; tur = x; S.k[k] = deger; son = k; ciz(); }
    var tur = 1;
    function surdur(k) { if (k !== son && S.k[k] === (deger ? 0 : tur)) S.k[k] = deger; son = k; }
    function birak() { if (son < 0) return; son = -1; denetle(); }
    function kare(e) { var r = tahta.getBoundingClientRect(), ic = tahta.clientLeft, b = tahta.clientWidth / n, c = Math.floor((e.clientX - r.left - ic) / b), t = Math.floor((e.clientY - r.top - ic) / b); return c < 0 || t < 0 || c >= n || t >= n ? -1 : t * n + c; }
    tahta.addEventListener("pointerdown", function (e) { var k = kare(e); if (k < 0 || son >= 0 || e.button === 1) return; try { tahta.setPointerCapture(e.pointerId); } catch (x) {} vur(k, e.button === 2 ? 2 : 0); });
    tahta.addEventListener("pointermove", function (e) {
      if (son < 0) return; var k = kare(e); if (k < 0 || k === son) return;
      var a = son, dr = Math.floor(k / n) - Math.floor(a / n), dc = k % n - a % n, u = Math.max(Math.abs(dr), Math.abs(dc)); // hızlı sürüklemede aradaki kareler
      for (var i = 1; i <= u; i++) surdur((Math.floor(a / n) + Math.round(dr * i / u)) * n + a % n + Math.round(dc * i / u));
      ciz();
    });
    tahta.addEventListener("pointerup", birak); tahta.addEventListener("pointercancel", birak);
    tahta.addEventListener("contextmenu", function (e) { e.preventDefault(); });

    // Bir satırda, bilinen karelere uyan bütün dizilişlerde aynı kalan kareler
    function kesin(v, g) {
      var dolu = Array(n).fill(0), adet = 0;
      (function yer(bas, j, d) {
        if (j === g.length) { for (var t = bas; t < n; t++) if (v[t] === 1) return; adet++; d.forEach(function (x) { dolu[x]++; }); return; }
        for (var a = bas; a + g[j] <= n; a++) {
          var uyar = v[a + g[j]] !== 1, ek = []; for (var t2 = a; t2 < a + g[j]; t2++) { if (v[t2] === 2) uyar = false; ek.push(t2); }
          if (uyar) yer(a + g[j] + 1, j + 1, d.concat(ek));
          if (v[a] === 1) return;
        }
      })(0, 0, []);
      return dolu.map(function (x) { return x === adet ? 1 : x ? 0 : 2; });
    }
    function ipucu() {
      if (D.bitti) return; basla();
      var yeni = S.k.map(function (_, k) { return k; }).filter(function (k) { return S.k[k] && (S.k[k] === 1) !== (p.s[k] === "1"); }).slice(0, 1), en = 0;
      if (!yeni.length) hat.forEach(function (h, i) {
        var v = h.map(function (k) { return S.k[k]; }), z = kesin(v, sayi[i]), y = h.filter(function (k, j) { return z[j] && !v[j]; }), puan = y.filter(function (k) { return p.s[k] === "1"; }).length * 10 + y.length;
        if (puan > en) { en = puan; yeni = y; }
      });
      yeni.forEach(function (k) { S.k[k] = p.s[k] === "1" ? 1 : 2; }); D.ipucu++; ciz();
      yeni.forEach(function (k) { kareler[k].classList.add("yeni"); }); denetle();
    }
    function tamam(i) { return grup(hat[i].map(function (k) { return S.k[k] === 1 ? 1 : 0; })).join() === sayi[i].join(); }
    function denetle() { sakla(); if (hat.every(function (_, i) { return tamam(i); })) { ciz(); bitir(true, m.cozuldu); } }
    function ciz() {
      kareler.forEach(function (b, k) {
        var v = S.k[k]; b.classList.remove("yeni"); b.classList.toggle("dolu", v === 1); b.classList.toggle("carpi", v === 2);
        b.setAttribute("aria-label", Math.floor(k / n) + 1 + "-" + (k % n + 1) + (v === 1 ? ", ■" : v === 2 ? ", ×" : ""));
      });
      sayiYeri.forEach(function (y, i) { y.classList.toggle("tamam", tamam(i)); });
      modlar.forEach(function (b, i) { b.setAttribute("aria-pressed", mod === i + 1); });
    }
    ciz(); if (D.bitti) bitir(false, m.cozuldu);
  }

  // ---------------------------------------------------------------- Bulmivo Sudoku
  function sudoku(p) {
    var S = D.durum || { k: p.g.split("").map(Number), a: Array(81).fill(0) }, secili = -1, not = false; D.durum = S; // a: aday notları (bit)
    var sabit = p.g.split("").map(function (x) { return x !== "0"; }), birim = [], es = [];
    for (var i = 0; i < 9; i++) { var s1 = [], s2 = [], s3 = []; for (var j = 0; j < 9; j++) { s1.push(i * 9 + j); s2.push(j * 9 + i); s3.push((Math.floor(i / 3) * 3 + Math.floor(j / 3)) * 9 + i % 3 * 3 + j % 3); } birim.push(s1, s2, s3); }
    for (i = 0; i < 81; i++) { es[i] = {}; birim.forEach(function (b) { if (b.indexOf(i) >= 0) b.forEach(function (x) { if (x !== i) es[i][x] = 1; }); }); es[i] = Object.keys(es[i]).map(Number); }
    var sahne = el("div", "sahne tek"), tahta = el("div", "tahta n-tahta s-tahta"); tahta.style.setProperty("--n", 9);
    var kareler = S.k.map(function (_, k) {
      var b = dugme("kare" + (sabit[k] ? " sabit" : ""), null, function () { basla(); secili = k; ciz(); });
      if (k % 9 % 3 === 2 && k % 9 < 8) b.classList.add("d-sag"); if (k % 27 >= 18 && k < 72) b.classList.add("d-alt");
      b.addEventListener("focus", function () { if (secili !== k) { secili = k; ciz(); } }); tahta.appendChild(b); return b;
    });
    klavye(tahta, kareler, 9);
    tahta.addEventListener("keydown", function (e) { if (/^[1-9]$/.test(e.key)) yazSayi(+e.key); else if (e.key === "Backspace" || e.key === "Delete" || e.key === "0") yazSayi(0); });
    var tus = el("div", "tuslar"), td = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(function (v) { var b = dugme("tus", v, function () { yazSayi(v); }); b.appendChild(el("small")); tus.appendChild(b); return b; });
    var arac = el("div", "araclar"), nb = dugme("arac mod", "✎ " + m.not, function () { not = !not; ciz(); });
    arac.appendChild(nb); arac.appendChild(dugme("arac", "⌫ " + m.sil, function () { yazSayi(0); }));
    arac.appendChild(dugme("arac", m.bastan, function () { if (D.bitti) return; S.k = p.g.split("").map(Number); S.a.fill(0); sakla(); ciz(); }));
    arac.appendChild(dugme("arac altin", m.ipucu, ipucu));
    var yer = el("div", "t-yer"); yer.appendChild(tahta); sahne.appendChild(yer); sahne.appendChild(tus); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne); oturt(yer, tahta, 9);
    function koy(k, v) { S.k[k] = v; S.a[k] = 0; if (v) es[k].forEach(function (x) { S.a[x] &= ~(1 << v); }); }
    function yazSayi(v) {
      if (D.bitti) return; basla();
      if (secili < 0) return bildir(m.kare_sec);
      if (sabit[secili]) return;
      if (not && v) { if (!S.k[secili]) S.a[secili] ^= 1 << v; } else koy(secili, S.k[secili] === v ? 0 : v);
      ciz(); denetle();
    }
    function adaylar(k) { var x = 0; es[k].forEach(function (y) { x |= 1 << S.k[y]; }); return [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(function (v) { return !(x >> v & 1); }); }
    // Önce yanlış kareyi düzeltir; yoksa o an mantıkla bulunabilen bir kareyi açar.
    function ipucu() {
      if (D.bitti) return; basla();
      var bos = [], h = -1; S.k.forEach(function (v, k) { if (v && v !== +p.s[k] && h < 0) h = k; if (!v) bos.push(k); });
      if (h < 0) bos.some(function (k) { return adaylar(k).length === 1 && ((h = k), true); });
      if (h < 0) bos.some(function (k) { return birim.some(function (b) { return b.indexOf(k) >= 0 && b.every(function (x) { return x === k || S.k[x] || adaylar(x).indexOf(+p.s[k]) < 0; }); }) && ((h = k), true); });
      if (h < 0) h = bos[0];
      koy(h, +p.s[h]); secili = h; D.ipucu++; ciz(); kareler[h].classList.add("yeni"); denetle();
    }
    function denetle() {
      sakla(); if (S.k.indexOf(0) >= 0) return;
      var y = S.k.filter(function (v, k) { return v !== +p.s[k]; }).length;
      if (y) bildir(doldur(m.yanlis, { n: y })); else { secili = -1; ciz(); bitir(true, m.cozuldu); }
    }
    function ciz() {
      var v0 = secili >= 0 ? S.k[secili] : 0;
      kareler.forEach(function (b, k) {
        var v = S.k[k], c = b.classList; c.remove("yeni");
        c.toggle("secili", k === secili); c.toggle("es", secili >= 0 && es[secili].indexOf(k) >= 0); c.toggle("ayni", !!v0 && v === v0 && k !== secili);
        c.toggle("cakisan", !!v && es[k].some(function (x) { return S.k[x] === v; }));
        b.textContent = v || ""; if (!v && S.a[k]) { var a = el("span", "aday"); for (var x = 1; x < 10; x++) a.appendChild(el("i", null, S.a[k] >> x & 1 ? x : "")); b.appendChild(a); }
        b.setAttribute("aria-label", Math.floor(k / 9) + 1 + "-" + (k % 9 + 1) + (v ? ", " + v : ""));
      });
      td.forEach(function (b, i) { var kalan = 9 - S.k.filter(function (v) { return v === i + 1; }).length; b.lastChild.textContent = kalan > 0 ? kalan : ""; b.classList.toggle("bitik", kalan <= 0); });
      nb.setAttribute("aria-pressed", not);
    }
    ciz(); if (D.bitti) bitir(false, m.cozuldu);
  }

  // ---------------------------------------------------------------- Bulmivo Binairo (0 ve 1). Kayıtta 1 = "0", 2 = "1".
  function ikili(p) {
    var n = p.n, S = D.durum || { k: p.g.split("").map(Number) }; D.durum = S;
    var sabit = p.g.split("").map(function (x) { return x !== "0"; }), hat = [];
    for (var i = 0; i < 2 * n; i++) { hat[i] = []; for (var j = 0; j < n; j++) hat[i].push(i < n ? i * n + j : j * n + i - n); }
    var sahne = el("div", "sahne tek"), tahta = el("div", "tahta n-tahta i-tahta"); tahta.style.setProperty("--n", n);
    var kareler = S.k.map(function (_, k) {
      var b = dugme("kare" + (sabit[k] ? " sabit" : ""), null, function () { if (D.bitti || sabit[k]) return; basla(); S.k[k] = (S.k[k] + 1) % 3; ciz(); denetle(); }); tahta.appendChild(b); return b;
    });
    klavye(tahta, kareler, n);
    var arac = el("div", "araclar");
    arac.appendChild(dugme("arac", m.bastan, function () { if (D.bitti) return; S.k = p.g.split("").map(Number); sakla(); ciz(); }));
    arac.appendChild(dugme("arac altin", m.ipucu, ipucu));
    var yer = el("div", "t-yer"); yer.appendChild(tahta); sahne.appendChild(yer); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne); oturt(yer, tahta, n);
    function hatalar() {
      var h = {}; hat.forEach(function (l) {
        [1, 2].forEach(function (v) { var x = l.filter(function (k) { return S.k[k] === v; }); if (x.length > n / 2) x.forEach(function (k) { h[k] = 1; }); });
        for (var i = 0; i + 2 < n; i++) if (S.k[l[i]] && S.k[l[i]] === S.k[l[i + 1]] && S.k[l[i]] === S.k[l[i + 2]]) h[l[i]] = h[l[i + 1]] = h[l[i + 2]] = 1;
      });
      [0, n].forEach(function (b) { for (var x = b; x < b + n; x++) for (var y = x + 1; y < b + n; y++) if (hat[x].every(function (k, i) { return S.k[k] && S.k[k] === S.k[hat[y][i]]; })) hat[x].concat(hat[y]).forEach(function (k) { h[k] = 1; }); });
      return h;
    }
    function kesin(k) { // üçlü kuralından ya da dolan yarıdan bulunur mu
      var ters = 3 - p.s[k];
      return hat.some(function (l) {
        var i = l.indexOf(k); if (i < 0) return false; var v = function (d) { return S.k[l[i + d]]; };
        return (v(-1) === ters && v(-2) === ters) || (v(1) === ters && v(2) === ters) || (v(-1) === ters && v(1) === ters) || l.filter(function (x) { return S.k[x] === ters; }).length === n / 2;
      });
    }
    function ipucu() {
      if (D.bitti) return; basla();
      var h = -1, bos = []; S.k.forEach(function (v, k) { if (v && v !== +p.s[k] && h < 0) h = k; if (!v) bos.push(k); });
      if (h < 0) bos.some(function (k) { return kesin(k) && ((h = k), true); }); if (h < 0) h = bos[0];
      S.k[h] = +p.s[h]; D.ipucu++; ciz(); kareler[h].classList.add("yeni"); denetle();
    }
    function denetle() {
      sakla(); if (S.k.indexOf(0) >= 0) return;
      var y = S.k.filter(function (v, k) { return v !== +p.s[k]; }).length;
      if (y) bildir(doldur(m.yanlis, { n: y })); else { ciz(); bitir(true, m.cozuldu); }
    }
    function ciz() {
      var h = hatalar();
      kareler.forEach(function (b, k) {
        var v = S.k[k]; b.classList.remove("yeni"); b.classList.toggle("bir", v === 2); b.classList.toggle("sifir", v === 1); b.classList.toggle("cakisan", !!h[k]);
        b.textContent = v ? v - 1 : ""; b.setAttribute("aria-label", Math.floor(k / n) + 1 + "-" + (k % n + 1) + (v ? ", " + (v - 1) : ""));
      });
    }
    ciz(); if (D.bitti) bitir(false, m.cozuldu);
  }

  // ---------------------------------------------------------------- Bulmivo Köprüler (Hashi). k: [ada, ada, köprü sayısı]
  function kopru(p) {
    var n = p.n, S = D.durum || { k: p.k.map(function () { return 0; }) }, secili = -1, NS = "http://www.w3.org/2000/svg"; D.durum = S;
    function x(a) { return a % n * 100 + 50; } function y(a) { return Math.floor(a / n) * 100 + 50; }
    function yatay(e) { return y(e[0]) === y(e[1]); }
    function sv(ad, o, ust) { var e = document.createElementNS(NS, ad); Object.keys(o).forEach(function (k) { e.setAttribute(k, o[k]); }); if (ust) ust.appendChild(e); return e; }
    var kesen = p.k.map(function (a, i) { return p.k.map(function (_, j) { return j; }).filter(function (j) { var b = p.k[j]; if (yatay(a) === yatay(b)) return false; var h = yatay(a) ? a : b, d = yatay(a) ? b : a; return x(d[0]) > x(h[0]) && x(d[0]) < x(h[1]) && y(h[0]) > y(d[0]) && y(h[0]) < y(d[1]); }); });
    var sahne = el("div", "sahne tek"), tahta = el("div", "tahta n-tahta k-tahta"), svg = sv("svg", { viewBox: "0 0 " + n * 100 + " " + n * 100 }); tahta.style.setProperty("--n", n); tahta.appendChild(svg);
    var yollar = p.k.map(function (e, i) {
      var g = sv("g", { "class": "yol" }, svg), l = { x1: x(e[0]), y1: y(e[0]), x2: x(e[1]), y2: y(e[1]) };
      sv("line", Object.assign({ "class": "iz-cizgi" }, l), g); var c = sv("g", {}, g); sv("line", Object.assign({ "class": "alan" }, l), g).addEventListener("click", function () { if (!surukledi) kur(i); }); return c;
    });
    var adalar = {}; p.a.split("").forEach(function (v, a) {
      if (v === "0") return; var g = sv("g", { "class": "ada", tabindex: 0, role: "button" }, svg);
      sv("circle", { cx: x(a), cy: y(a), r: 37 }, g); sv("text", { x: x(a), y: y(a) + 16 }, g).textContent = v; adalar[a] = g;
      g.addEventListener("keydown", function (e) { var yon = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1] }[e.key]; if (yon) { e.preventDefault(); var i = yondeki(a, yon[0], yon[1]); if (i >= 0) kur(i); } });
    });
    function yondeki(a, dx, dy) { for (var i = 0; i < p.k.length; i++) { var e = p.k[i], b = e[0] === a ? e[1] : e[1] === a ? e[0] : -1; if (b >= 0 && Math.sign(x(b) - x(a)) === dx && Math.sign(y(b) - y(a)) === dy) return i; } return -1; }
    var arac = el("div", "araclar");
    arac.appendChild(dugme("arac", m.bastan, function () { if (D.bitti) return; S.k.fill(0); secili = -1; sakla(); ciz(); }));
    arac.appendChild(dugme("arac altin", m.ipucu, function () {
      if (D.bitti) return; basla(); var i = S.k.findIndex(function (v, j) { return v > p.k[j][2]; }); if (i < 0) i = S.k.findIndex(function (v, j) { return v !== p.k[j][2]; }); if (i < 0) return;
      S.k[i] = p.k[i][2]; D.ipucu++; secili = -1; ciz(); yollar[i].classList.add("yeni"); denetle();
    }));
    var yer = el("div", "t-yer"); yer.appendChild(tahta); sahne.appendChild(yer); sahne.appendChild(arac); kok.textContent = ""; kok.appendChild(sahne); oturt(yer, tahta, n);
    function kur(i) {
      if (D.bitti) return; basla(); secili = -1;
      if (!S.k[i] && kesen[i].some(function (j) { return S.k[j]; })) { ciz(); return bildir(m.kesisir); }
      S.k[i] = (S.k[i] + 1) % 3; ciz(); denetle();
    }
    // Adadan sürükleme ya da iki adaya sırayla dokunma
    var bas = null, surukledi = false;
    svg.addEventListener("pointerdown", function (e) { surukledi = false; var g = e.target.closest(".ada"); if (!g || D.bitti) return; for (var a in adalar) if (adalar[a] === g) bas = { a: +a, x: e.clientX, y: e.clientY }; try { svg.setPointerCapture(e.pointerId); } catch (h) {} });
    svg.addEventListener("pointerup", function (e) {
      if (!bas) return; var b = bas, dx = e.clientX - b.x, dy = e.clientY - b.y, kare = svg.clientWidth / n; bas = null;
      if (Math.max(Math.abs(dx), Math.abs(dy)) > kare * .45) { surukledi = true; var i = Math.abs(dx) > Math.abs(dy) ? yondeki(b.a, Math.sign(dx), 0) : yondeki(b.a, 0, Math.sign(dy)); if (i >= 0) kur(i); return; }
      surukledi = true; basla();
      if (secili < 0) secili = b.a; else if (secili === b.a) secili = -1; else { var s = secili, j = p.k.findIndex(function (q) { return (q[0] === s && q[1] === b.a) || (q[1] === s && q[0] === b.a); }); if (j >= 0) return kur(j); secili = b.a; }
      ciz();
    });
    svg.addEventListener("pointercancel", function () { bas = null; });
    function denetle() { sakla(); if (S.k.every(function (v, i) { return v === p.k[i][2]; })) { ciz(); bitir(true, m.cozuldu); } else if (Object.keys(adalar).every(function (a) { return toplam(+a) === +p.a[a]; })) bildir(m.tek_ag); }
    function toplam(a) { return S.k.reduce(function (t, v, i) { return t + (p.k[i][0] === a || p.k[i][1] === a ? v : 0); }, 0); }
    function ciz() {
      yollar.forEach(function (g, i) {
        g.textContent = ""; g.classList.remove("yeni"); var e = p.k[i], h = yatay(e);
        (S.k[i] === 2 ? [-9, 9] : S.k[i] ? [0] : []).forEach(function (o) { sv("line", { "class": "kopru", x1: x(e[0]) + (h ? 0 : o), y1: y(e[0]) + (h ? o : 0), x2: x(e[1]) + (h ? 0 : o), y2: y(e[1]) + (h ? o : 0) }, g); });
      });
      Object.keys(adalar).forEach(function (a) {
        var t = toplam(+a), v = +p.a[a]; adalar[a].setAttribute("class", "ada" + (t === v ? " tam" : t > v ? " fazla" : "") + (+a === secili ? " secili" : ""));
        adalar[a].setAttribute("aria-label", Math.floor(a / n) + 1 + "-" + (a % n + 1) + ", " + t + " / " + v);
      });
    }
    ciz(); if (D.bitti) bitir(false, m.cozuldu);
  }

  if (rakip) {
    var rk = el("p", "b-rakip", "🏁 " + doldur(m.meydan_geldi, { sure: sureYaz(rakip.sure), ipucu: rakip.ipucu })), kutu = document.querySelector(".g-kutu");
    kutu.parentNode.insertBefore(rk, kutu); olay("meydan_geldi");
  }
  seriGoster(); arsivCiz();
  if (AL) document.querySelectorAll("#b-seviye a").forEach(function (a, i) { if (i === sev - 1) a.setAttribute("aria-current", "page"); });
  if (arsiv && !AL) { var don = document.getElementById("b-don"); don.hidden = false; don.href = location.pathname; }
  if (G.tur === "vaka") {
    var parca = AL ? sev : HAFTA ? sira : Math.floor(sira / PARCA), al = function (x) { return AL ? x[no - 1] : HAFTA ? x : x[sira % PARCA]; };
    Promise.all([getir(G.veri + parca + ".json"), getir(G.veri + G.dil + "/" + parca + ".json")]).then(function (x) { vaka(al(x[0]), al(x[1])); }).catch(hata);
  } else getir(G.veri + (HAFTA ? sira : G.tur) + ".json").then(function (x) { ({ tac: tac, nono: nono, sudoku: sudoku, ikili: ikili, kopru: kopru })[G.tur](AL ? x[sev - 1][no - 1] : HAFTA ? x : x[sira]); }).catch(hata);
})();
