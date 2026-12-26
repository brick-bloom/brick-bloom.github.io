// Yazdırılabilir sayfaların PDF'leri (macOS'un WebKit motoruyla; vektör ve gerçek yazı).
// Önce sitenin yerel sunucusu açık olmalı:  python3 -m http.server 8765
// swiftc -O araclar/pdf_uret.swift -o /tmp/pdf_uret && /tmp/pdf_uret http://127.0.0.1:8765 pdf [dil ...]
import AppKit
import WebKit

let kok = CommandLine.arguments[1], cikti = CommandLine.arguments[2]
let diller = CommandLine.arguments.count > 3 ? Array(CommandLine.arguments[3...]) : ["tr", "en", "de", "fr", "es", "it", "pt", "ja", "ko", "zh", "ru", "pl", "nl", "id", "vi"]
let turler = ProcessInfo.processInfo.environment["TUR"]?.split(separator: ",").map(String.init) ?? ["murder-mystery", "crown", "nonogram", "sudoku", "binairo", "bridges", "classroom"] // TUR=sudoku,bridges yalnız onları üretir
let G: CGFloat = 794, Y: CGFloat = 1123 // A4, 96 dpi
// Kâğıt, A4 ve Letter'da kenardan kesilmesin diye içeriden boşluklu
let css = """
.yazdirma>*:not(main),.yazdirma main>*:not(.kagitlar){display:none!important}
html,body{background:#fff!important;margin:0;padding:0}.yazdirma main{padding:0!important;margin:0!important;max-width:none!important;width:\(Int(G))px}
.kagitlar{display:block!important}.kagit{width:\(Int(G))px!important;max-width:none!important;height:\(Int(Y))px!important;border:0!important;border-radius:0!important;box-shadow:none!important;padding:52px 50px!important;overflow:hidden}
"""

final class Uretici: NSObject, WKNavigationDelegate {
    let gorunum = WKWebView(frame: NSRect(x: 0, y: 0, width: G, height: Y))
    var devam: CheckedContinuation<Void, Never>?
    func webView(_ w: WKWebView, didFinish n: WKNavigation!) { devam?.resume(); devam = nil }

    @MainActor func uret(_ dil: String, _ tur: String, deneme: Int = 0) async throws {
        gorunum.navigationDelegate = self
        await withCheckedContinuation { d in
            devam = d
            gorunum.load(URLRequest(url: URL(string: "\(kok)/\(dil == "tr" ? "" : dil + "/")\(tur == "classroom" ? "teachers" : "print/" + tur)/")!, cachePolicy: .reloadIgnoringLocalCacheData))
        }
        let js = """
        const s=document.createElement('style');s.textContent=css;document.head.append(s);
        await document.fonts.ready;
        // Bütün görseller sayfaya gömülür; biri bile inmezse hata verir (eksik görselli PDF çıkmasın)
        const v={}, al=async(u,n=5)=>{try{const r=await fetch(u,{cache:'no-store'});if(!r.ok)throw 0;const b=await r.blob();return await new Promise((t,h)=>{const o=new FileReader();o.onload=()=>t(o.result);o.onerror=h;o.readAsDataURL(b)})}catch(e){if(!n)throw new Error('görsel yok '+u);await new Promise(r=>setTimeout(r,300));return al(u,n-1)}};
        for(const x of document.querySelectorAll('.kagit img,.kagit image')){const a=x.tagName==='IMG'?'src':'href',u=x.getAttribute(a);v[u]??=await al(u);x.loading='eager';x.setAttribute(a,v[u]);const i=new Image();i.src=v[u];await i.decode()}
        await new Promise(r=>setTimeout(r,250));
        return [...document.querySelectorAll('.kagit')].map(k=>[k.getBoundingClientRect().top+scrollY, k.scrollHeight-k.clientHeight]);
        """
        let kagit = try await gorunum.callAsyncJavaScript(js, arguments: ["css": css], contentWorld: .page) as! [[Double]]
        if let t = kagit.firstIndex(where: { $0[1] > 0 }) { // taşma ya da inmemiş stil dosyası
            if deneme < 3 { return try await uret(dil, tur, deneme: deneme + 1) }
            print("TAŞMA", dil, tur, "kâğıt", t + 1, kagit[t][1], "px"); exit(1)
        }
        let yol = URL(fileURLWithPath: "\(cikti)/\(tur)-\(dil).pdf")
        var kutu = CGRect(x: 0, y: 0, width: 595.28, height: 841.89)
        let baslik = gorunum.title ?? tur
        let c = CGContext(yol as CFURL, mediaBox: &kutu, [kCGPDFContextTitle: baslik, kCGPDFContextAuthor: "Brick Bloom"] as CFDictionary)!
        for i in kagit.indices { // her kâğıt tek başına gösterilip alınır
            _ = try await gorunum.callAsyncJavaScript("[...document.querySelectorAll('.kagit')].forEach((k,j)=>k.style.display=j===i?'flex':'none');scrollTo(0,0);await new Promise(r=>setTimeout(r,120))", arguments: ["i": i], contentWorld: .page)
            let a = WKPDFConfiguration(); a.rect = CGRect(x: 0, y: 0, width: G, height: Y)
            let veri = try await gorunum.pdf(configuration: a)
            let s = CGPDFDocument(CGDataProvider(data: veri as CFData)!)!.page(at: 1)!
            c.beginPDFPage(nil); c.scaleBy(x: kutu.width / G, y: kutu.height / Y); c.drawPDFPage(s); c.endPDFPage()
        }
        c.closePDF()
        print(dil, tur, kagit.count, "sayfa")
    }
}

let uygulama = NSApplication.shared
uygulama.setActivationPolicy(.prohibited)
try? FileManager.default.createDirectory(atPath: cikti, withIntermediateDirectories: true)
Task { @MainActor in
    let u = Uretici()
    for d in diller { for t in turler { do { try await u.uret(d, t) } catch { print("HATA", d, t, error); exit(1) } } }
    exit(0)
}
uygulama.run()
