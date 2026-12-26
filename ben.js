// "Benim sayfam": bu tarayıcıdaki kayıtlardan özet çıkarır (gunluk.js'in yazdığı gunluk-*, alistirma-*, haftalik* ve site.js'in nisan kaydı). Hiçbir şey gönderilmez.
(function () {
  "use strict";
  var G = window.BEN, m = G.m;
  function $(i) { return document.getElementById(i); }
  function el(t, c, y) { var x = document.createElement(t); if (c) x.className = c; if (y != null) x.textContent = y; return x; }
  function oku(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function sureYaz(s) { var h = Math.floor(s / 3600), d = Math.floor(s / 60) % 60, n = s % 60; return (h ? h + ":" + (d < 10 ? "0" : "") : "") + d + ":" + (n < 10 ? "0" : "") + n; }
  var d = new Date(), gun = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(2026, 11, 22)) / 864e5) + 1, hafta = Math.ceil((gun + 2) / 7);
  function tarih(n, h) { return new Date(2026, 11, h ? 13 + 7 * n : 21 + n, 12); }
  function kod(t) { return t.getFullYear() + "-" + ("0" + (t.getMonth() + 1)).slice(-2) + "-" + ("0" + t.getDate()).slice(-2); }
  function kisa(t) { return t.toLocaleDateString(G.dil, { day: "numeric", month: "short" }); }
  var anahtar = []; try { anahtar = Object.keys(localStorage); } catch (e) {}
  var eski = oku("gunluk-ozet") || {}, yarim = [], toplam = 0;

  function cip(url, simge, ad, k) {
    var a = el("a", "b-cip" + (k && k.bitti ? " bitti" : k && k.basladi ? " yarim" : "")); a.href = url;
    a.appendChild(el("i", null, simge)).setAttribute("aria-hidden", "true"); a.appendChild(el("strong", null, ad));
    a.appendChild(el("small", null, k && k.bitti ? "✓ " + sureYaz(k.sure) : k && k.basladi ? m.devam : m.oyna)); return a;
  }
  function olcu(dl, ad, v) { var x = el("div"); x.appendChild(el("dt", null, ad)); x.appendChild(el("dd", null, v)); dl.appendChild(x); }

  var tablo = $("b-toplam");
  G.turler.forEach(function (t) {
    var g = oku("gunluk-" + t.tur), e = eski[t.tur] || [0, 0], say = e[0], iyi = e[1], al = [0, 0, 0];
    $("b-bugun").appendChild(cip(t.url, t.simge, t.ad, g && g.no === gun ? g : oku("gunluk-" + t.tur + "-a" + gun)));
    anahtar.forEach(function (k) {
      var x = k.match(new RegExp("^gunluk-" + t.tur + "(-a-?\\d+)?$")), y = k.match(new RegExp("^alistirma-" + t.tur + "-([123])-(\\d+)$")), r;
      if (!x && !y || !(r = oku(k)) || typeof r !== "object") return;
      if (r.bitti) { if (y) al[y[1] - 1]++; else { say++; if (!r.ipucu && r.sure && (!iyi || r.sure < iyi)) iyi = r.sure; } }
      else if (r.basladi && y) yarim.push({ url: t.al + "?seviye=" + y[1] + "&no=" + y[2], simge: t.simge, ad: t.ad + " · " + m.seviye[y[1] - 1] + " #" + y[2], k: r });
      else if (r.basladi && r.no !== gun && r.no >= gun - 30) yarim.push({ url: t.url + "?tarih=" + kod(tarih(r.no)), simge: t.simge, ad: t.ad + " · " + kisa(tarih(r.no)), k: r });
    });
    var s = oku("gunluk-" + t.tur + "-seri"), a = al[0] + al[1] + al[2], dl, kart; toplam += say + a;
    if (!say && !a) return;
    kart = el("div", "b-kart"); kart.appendChild(el("h3", null, t.simge + " " + t.ad)); dl = el("dl");
    olcu(dl, m.gunluk, say); olcu(dl, m.alis, a + " / " + 3 * G.adet); if (s && s.seri && s.son >= gun - 1) olcu(dl, m.seri, "🔥 " + s.seri); if (iyi) olcu(dl, m.eniyi, sureYaz(iyi));
    kart.appendChild(dl); tablo.appendChild(kart);
  });

  var h = oku("haftalik"), hs = 0; if (!h || h.no !== hafta) h = oku("haftalik-a" + hafta);
  $("b-hafta").appendChild(cip(G.hafta.url, "📆", G.hafta.ad, h));
  anahtar.forEach(function (k) {
    var r = /^haftalik(-a-?\d+)?$/.test(k) && oku(k); if (!r) return;
    if (r.bitti) hs++; else if (r.basladi && r.no !== hafta && r.no >= hafta - 12) yarim.push({ url: G.hafta.url + "?tarih=" + kod(tarih(r.no, 1)), simge: "📆", ad: G.hafta.ad + " · " + kisa(tarih(r.no, 1)), k: r });
  });
  toplam += hs;
  yarim.slice(0, 24).forEach(function (x) { $("b-yarim").appendChild(cip(x.url, x.simge, x.ad, x.k)); });
  $("b-yarim-bolum").hidden = !yarim.length;
  $("b-sayi").textContent = toplam; $("b-bos").hidden = toplam > 0; $("b-toplam-bolum").hidden = !toplam;
  var n = Object.keys(oku("nisan") || {}).filter(function (x) { return G.nisan.indexOf(x) >= 0; }).length;
  $("b-nisan").textContent = n + " / " + G.nisan.length;
})();
