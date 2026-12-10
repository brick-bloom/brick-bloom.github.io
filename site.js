// Tarayıcı dili sayfa dilinden farklıysa ve o dilde sayfa varsa küçük bir öneri gösterir. Otomatik yönlendirme yapmaz.
(function () {
  var o = window.DIL_ONERI || {}, kutu = document.getElementById("dil-oneri");
  if (!kutu) return;
  try { if (localStorage.getItem("dil-oneri-kapali")) return; } catch (e) {}
  var sayfa = document.documentElement.lang;
  var tercih = (navigator.languages || [navigator.language || ""]).map(function (l) { return l.slice(0, 2).toLowerCase(); });
  for (var i = 0; i < tercih.length; i++) {
    if (tercih[i] === sayfa) return;
    var h = o[tercih[i]];
    if (h) {
      var a = document.createElement("a"); a.href = h.url + location.hash; a.textContent = h.metin + " →"; a.lang = tercih[i];
      var x = document.createElement("button"); x.type = "button"; x.textContent = "×"; x.setAttribute("aria-label", "Close");
      x.onclick = function () { kutu.hidden = true; try { localStorage.setItem("dil-oneri-kapali", "1"); } catch (e) {} };
      kutu.appendChild(a); kutu.appendChild(x); kutu.hidden = false; return;
    }
  }
})();
