// Açılan sayfaları saklar; internet yoksa saklanan gösterilir. İnternet varken her zaman yenisi gelir.
var AD = "bb-1", SINIR = 220;
// Büyük dosyalar saklanmaz: tarayıcı denemeleri, videolar, PDF'ler, duvar kâğıtları; mağaza yönlendirmeleri de.
var DISI = /\/demo\/oyun\/|\/i\/[^/]+\/|\.(mp4|pdf|zip|xml)$|^\/sw\.js$|\/medya\/duvar\/.*\.jpg$/;
function uygun(u) { return u.origin === location.origin && !DISI.test(u.pathname); }
function anahtar(u) { return u.origin + u.pathname + (/\.(js|css)$/.test(u.pathname) ? u.search : ""); }

self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (l) { return Promise.all(l.map(function (a) { return a.indexOf("bb-") === 0 && a !== AD ? caches.delete(a) : 0; })); }).then(function () { return self.clients.claim(); }));
});
function sakla(k, r) {
  if (r.status !== 200 || r.type !== "basic" || r.redirected) return Promise.resolve();
  return caches.open(AD).then(function (c) {
    return c.delete(k).then(function () { return c.put(k, r); }).then(function () { return c.keys(); })
      .then(function (l) { return Promise.all(l.slice(0, Math.max(0, l.length - SINIR)).map(function (x) { return c.delete(x); })); });
  }).catch(function () {});
}
self.addEventListener("message", function (e) {
  var l = (e.data && e.data.sakla) || [];
  e.waitUntil(Promise.all(l.slice(0, 120).map(function (a) {
    var u; try { u = new URL(a); } catch (h) { return 0; }
    return uygun(u) ? fetch(a).then(function (r) { return sakla(anahtar(u), r); }).catch(function () {}) : 0;
  })));
});
self.addEventListener("fetch", function (e) {
  var i = e.request, u = new URL(i.url);
  if (i.method !== "GET" || i.headers.has("range") || !uygun(u)) return;
  var k = anahtar(u);
  e.respondWith(fetch(i).then(function (r) { e.waitUntil(sakla(k, r.clone())); return r; }, function (h) {
    return caches.open(AD).then(function (c) {
      return c.match(k).then(function (r) {
        if (r || i.mode !== "navigate") return r || Promise.reject(h);
        // Bu sayfa saklı değilse: aynı dilde Oyna ya da ana sayfa, o da yoksa saklı herhangi bir Oyna sayfası.
        var d = u.pathname.match(/^\/(en|de|fr|es|it|pt|ja|ko|zh|ru|pl|nl|id|vi)\//), kok = u.origin + (d ? "/" + d[1] + "/" : "/");
        return c.keys().then(function (l) {
          var a = l.map(function (x) { return x.url; });
          var y = [kok + "play/", kok].concat(a.filter(function (x) { return /\/play\/$/.test(x); })).filter(function (x) { return a.indexOf(x) >= 0; })[0];
          return y ? Response.redirect(y, 302) : Promise.reject(h);
        });
      });
    });
  }));
});
