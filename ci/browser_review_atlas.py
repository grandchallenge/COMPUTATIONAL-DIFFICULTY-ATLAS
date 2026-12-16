"""Integrated review-only browser acceptance; no publication or certification."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import json

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/"build/atlas-site"
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server = ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(SITE)))
Thread(target=server.serve_forever,daemon=True).start()
records=[]
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        targets=[(n,f"chapters/C{n:02}/") for n in range(1,24)] + [("workshop","workshop/"),("solutions","solutions/")]
        for n,path in targets:
            page=browser.new_page(viewport={"width":1240,"height":860})
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            resp=page.goto(f"http://127.0.0.1:{server.server_port}/{path}",wait_until="load",timeout=30000)
            page.wait_for_function("!!(window.MathJax && window.MathJax.startup && window.MathJax.startup.promise)",timeout=15000)
            page.evaluate("() => window.MathJax.startup.promise")
            info=page.evaluate("""() => ({
                math:document.querySelectorAll('mjx-container').length,
                mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node=merror]')].map(x=>x.textContent),
                brokenImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src),
                missingFigureAlt:[...document.images].filter(x=>x.src.includes('/figures/generated/')&&!x.alt.trim()).map(x=>x.src),
                assistive:document.querySelectorAll('mjx-assistive-mml').length,
                wide:document.body.scrollWidth>document.documentElement.clientWidth+24,
                numericIds:[...document.querySelectorAll('h2,h3')].filter(x=>/^[0-9]/.test(x.id)).map(x=>x.id)
            })""")
            if isinstance(n,str):
                info["workshopIds"]=page.evaluate("""() => [...document.querySelectorAll('h2[id^=w]')].map(e=>e.id).filter(id=>/^w[0-9]{2}$/.test(id))""")
                info["pairedLinks"]=page.evaluate("""() => [...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>/\/(workshop|solutions)\/#w[0-9]{2}$/.test(h))""")
                expected=[f"w{i:02}" for i in range(1,11)]
                assert info["workshopIds"]==expected,info
                assert sorted(h.split("#")[1] for h in info["pairedLinks"])==expected,info
                other="solutions" if n=="workshop" else "workshop"
                assert all(h.endswith(f"/{other}/#{h.split('#')[1]}") for h in info["pairedLinks"]),info
            elif n in (5,12,19,22,23):
                part_index=(5,12,19,22,23).index(n)
                links=page.evaluate("""() => [...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>h.includes('/workshop/#w'))""")
                assert sorted(h.split("#")[1] for h in links)==[f"w{2*part_index+i:02}" for i in (1,2)],(n,links)

            page.set_viewport_size({"width":430,"height":880})
            info["mobileWide"]=page.evaluate("document.body.scrollWidth>document.documentElement.clientWidth+24")
            info.update(chapter=n,status=resp.status,js=errors)
            records.append(info)
            page.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
out=ROOT/"build/atlas-browser-review.json"
out.write_text(json.dumps(records,indent=2)+"\n")
bad=[r for r in records if r["status"]!=200 or not r["math"] or r["mathErrors"] or r["brokenImages"] or r["missingFigureAlt"] or r["assistive"]!=r["math"] or r["wide"] or r["mobileWide"] or r["numericIds"] or r["js"]]
if len(records)!=25 or bad:
    raise SystemExit(f"Browser replay failed: {bad}")
print("PASS: 23 chapters and 2 workshop pages; desktop/mobile, MathJax, images, headings, paired links and JavaScript.")
