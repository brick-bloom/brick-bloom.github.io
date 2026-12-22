// Portal köprüsü (web-portal-yayinci ajanı). portal-config.js hangi portalda olduğumuzu söyler.
// Kural: SDK yüklenmezse (reklam engelleyici, internet yok) oyun yine açılır; reklam hazır değil sayılır
// ve oyundaki reklam arayüzü hiç görünmez. API adları her gönderimden önce portal belgeleriyle karşılaştırılır.
(function () {
  var C = window.WEBPORTAL || { name: "none", ids: {} };
  var unity = null, queue = [], busy = false;

  function send(method, value) {
    var v = String(value);
    if (unity) unity.SendMessage("WebPortalBridge", method, v);
    else queue.push([method, v]);
  }
  function pause(on) { send("OnPause", on ? 1 : 0); }
  function mute(on) { send("OnMute", on ? 1 : 0); }
  function load(src) {
    return new Promise(function (res, rej) {
      var s = document.createElement("script");
      s.src = src; s.async = true; s.onload = res; s.onerror = rej;
      document.head.appendChild(s);
    });
  }
  function noop() {}
  function safe(f) { try { f(); } catch (e) { console.warn("[portal]", e); } }

  var P = {
    ok: false, ready: false,
    init: function () { return Promise.resolve(); },
    loadingStart: noop, loadingFinished: noop, gameplayStart: noop, gameplayStop: noop,
    interstitial: function (done) { done(); },
    rewarded: function (done) { done(false); }
  };

  var adapters = {
    poki: {
      init: function () {
        return load("https://game-cdn.poki.com/scripts/v2/poki-sdk.js")
          .then(function () { return PokiSDK.init(); })
          .then(function () { P.ok = true; P.ready = true; })
          .catch(function (e) { console.warn("[portal] Poki SDK yok", e); });
      },
      loadingFinished: function () { if (P.ok) PokiSDK.gameLoadingFinished(); },
      gameplayStart: function () { if (P.ok) PokiSDK.gameplayStart(); },
      gameplayStop: function () { if (P.ok) PokiSDK.gameplayStop(); },
      interstitial: function (done) {
        if (!P.ok) return done();
        PokiSDK.commercialBreak(function () { pause(true); })
          .then(function () { done(); }, function () { done(); });
      },
      rewarded: function (done) {
        if (!P.ok) return done(false);
        PokiSDK.rewardedBreak(function () { pause(true); })
          .then(function (ok) { done(!!ok); }, function () { done(false); });
      }
    },

    crazygames: {
      // CrazyGames reklamları yalnız Full Launch'ta: portal-config.js içinde WEBPORTAL.ads === true olmalı.
      init: function () {
        return load("https://sdk.crazygames.com/crazygames-sdk-v3.js")
          .then(function () { return window.CrazyGames.SDK.init(); })
          .then(function () {
            P.ok = true;
            // CrazyGames şartı: oyun İngilizce açılır (oyuncu oyunun içinden dil değiştirebilir).
            P.lang = "en";
            // İlerleme Data Module'de (gönderimde "Yes, using the Data Module" seçilmeli; yoksa getItem hata atar
            // ve oyun yalnız tarayıcıya kaydeder). SDK.init kaydı önceden yükler, API eşzamanlı, sınır 1 MB.
            safe(function () {
              P.save = CrazyGames.SDK.data.getItem("webportal-save") || "";
              P.saveLoaded = true;
              P.limit = 1000000;
              P.put = function (json) { CrazyGames.SDK.data.setItem("webportal-save", json); };
            });
            // Basic Launch'ta reklam yasak ve servis edilmez: reklam açık sayılmaz, ödüllü reklam arayüzü hiç görünmez
            // (sahibin kuralı). Full Launch onayından sonra portal-config.js'e ads: true yazılınca açılır.
            if (!cgAds()) { P.ready = false; return; }
            return window.CrazyGames.SDK.ad.hasAdblock()
              .then(function (blocked) { P.ready = !blocked; }, function () { P.ready = true; });
          })
          .catch(function (e) { console.warn("[portal] CrazyGames SDK yok", e); });
      },
      loadingStart: function () { if (P.ok) CrazyGames.SDK.game.loadingStart(); },
      loadingFinished: function () { if (P.ok) CrazyGames.SDK.game.loadingStop(); },
      gameplayStart: function () { if (P.ok) CrazyGames.SDK.game.gameplayStart(); },
      gameplayStop: function () { if (P.ok) CrazyGames.SDK.game.gameplayStop(); },
      interstitial: function (done) { if (!cgAds()) { done(); return; } cgAd("midgame", function () { done(); }); },
      rewarded: function (done) { cgAd("rewarded", done); }
    },

    gamedistribution: {
      init: function () {
        var id = C.ids && C.ids.gamedistribution;
        if (!id) { console.warn("[portal] GameDistribution gameId yok (portal-ids.json)"); return Promise.resolve(); }
        return new Promise(function (res) {
          window.GD_OPTIONS = {
            gameId: id,
            onEvent: function (e) {
              switch (e.name) {
                case "SDK_READY": P.ok = true; gdPreload(); res(); break;
                case "SDK_GAME_PAUSE": pause(true); break;
                case "SDK_GAME_START": pause(false); break;
                case "SDK_REWARDED_WATCH_COMPLETE": P.granted = true; break;
              }
            }
          };
          load("https://html5.api.gamedistribution.com/main.min.js").catch(function () { res(); });
          setTimeout(res, 6000); // SDK hiç cevap vermezse oyun beklemesin
        });
      },
      interstitial: function (done) {
        if (!P.ok || !window.gdsdk) return done();
        gdsdk.showAd().then(function () { done(); }, function () { done(); });
      },
      rewarded: function (done) {
        if (!P.ok || !window.gdsdk) return done(false);
        P.granted = false; P.ready = false;
        gdsdk.showAd("rewarded").then(
          function () { done(!!P.granted); gdPreload(); },
          function () { done(false); gdPreload(); });
      }
    },

    youtube: {
      // YouTube Playables: reklam yok; ilk kare, oyun hazır, duraklat/sürdür ve ses açık/kapalı bildirimi zorunlu.
      init: function () {
        return load("https://www.youtube.com/game_api/v1")
          .then(function () {
            if (!window.ytgame) return;
            P.ok = true;
            safe(function () { ytgame.game.firstFrameReady(); });
            safe(function () { ytgame.system.onPause(function () { pause(true); }); });
            safe(function () { ytgame.system.onResume(function () { pause(false); }); });
            safe(function () {
              mute(!ytgame.system.isAudioEnabled());
              ytgame.system.onAudioEnabledChange(function (on) { mute(!on); });
            });
            // Playables: ilerleme yalnız ytgame bulut kaydında tutulur; saveData'dan önce loadData beklenir.
            // Dil navigator.language'dan değil getLanguage'dan alınır.
            return Promise.all([
              Promise.resolve(ytgame.game.loadData()).then(
                function (d) {
                  P.save = d || ""; P.saveLoaded = true; P.limit = 3 * 1024 * 1024;
                  P.put = function (json) { Promise.resolve(ytgame.game.saveData(json)).catch(function (e) { console.warn("[portal] saveData", e); }); };
                },
                function (e) { console.warn("[portal] loadData", e); }),
              Promise.resolve(ytgame.system.getLanguage()).then(
                function (l) { P.lang = l || ""; }, noop)
            ]);
          })
          .catch(function (e) { console.warn("[portal] YouTube SDK yok", e); });
      },
      loadingFinished: function () { if (P.ok) safe(function () { ytgame.game.gameReady(); }); }
    }
  };

  function cgAds() { return !!(window.WEBPORTAL && window.WEBPORTAL.ads === true); }
  function cgAd(type, done) {
    if (!P.ok) return done(false);
    window.CrazyGames.SDK.ad.requestAd(type, {
      adStarted: function () { pause(true); },
      adFinished: function () { done(true); },
      adError: function () { done(false); }
    });
  }
  function gdPreload() {
    if (!window.gdsdk || !gdsdk.preloadAd) { P.ready = true; return; }
    gdsdk.preloadAd("rewarded").then(function () { P.ready = true; }, function () { P.ready = false; });
  }

  var a = adapters[C.name];
  if (a) for (var k in a) P[k] = a[k];

  window.WebPortal = {
    name: a ? C.name : "none",
    start: function () { return P.init().catch(function () {}).then(function () { safe(P.loadingStart); }); },
    attach: function (instance) {
      unity = instance;
      for (var i = 0; i < queue.length; i++) unity.SendMessage("WebPortalBridge", queue[i][0], queue[i][1]);
      queue = [];
    },
    call: function (m) { if (typeof P[m] === "function" && m !== "interstitial" && m !== "rewarded") safe(P[m]); },
    language: function () { return P.lang || ""; },
    cloudSave: function () { return P.saveLoaded ? P.save : null; },
    // Portal bulut kaydı (YouTube saveData, CrazyGames Data Module).
    // 1 gönderildi, 0 değişiklik yok ya da bulut kaydı yok, -1 portal sınırını aşıyor.
    putCloudSave: function (json) {
      if (!P.saveLoaded || !P.put || json === P.save) return 0;
      if (json.length > P.limit) { console.warn("[portal] kayıt portal sınırını aşıyor"); return -1; }
      P.save = json;
      safe(function () { P.put(json); });
      return 1;
    },
    rewardedReady: function () { return !busy && P.ok && P.ready; },
    interstitial: function () {
      if (busy) return send("OnInterstitial", 1);
      busy = true;
      try { P.interstitial(function () { busy = false; send("OnInterstitial", 1); }); }
      catch (e) { busy = false; send("OnInterstitial", 1); }
    },
    rewarded: function () {
      if (busy) return send("OnRewarded", 0);
      busy = true;
      try { P.rewarded(function (ok) { busy = false; send("OnRewarded", ok ? 1 : 0); }); }
      catch (e) { busy = false; send("OnRewarded", 0); }
    }
  };
})();
