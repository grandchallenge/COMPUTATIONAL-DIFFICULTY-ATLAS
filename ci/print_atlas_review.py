"""Render a single tagged PDF, not a concatenation of tagged chapter PDFs.

Review-only. Tag structure is not a PDF/UA conformance or screen-reader test.
Run after persisted figure verification and strict integrated staging.
"""
from pathlib import Path
from functools import partial
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import html, json, re, subprocess
from collections import Counter
from pypdf.generic import IndirectObject
import markdown
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
from book_reading import BOOK, reading_chapter, part_for, WORKSHOP, SOLUTIONS, WORKSHOP_IDS, part_workshop_ids
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"build/atlas-site"
OUT=ROOT/"build/atlas-print-review"
OUT.mkdir(parents=True,exist_ok=True)
commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
def persisted(rel):
    path=ROOT/rel
    blob=subprocess.check_output(["git","show",f"HEAD:{rel}"],cwd=ROOT)
    if blob != path.read_bytes():
        raise RuntimeError(f"Uncommitted asset {rel}")
    return sha256(blob).hexdigest()
figures={p.relative_to(ROOT).as_posix():persisted(p.relative_to(ROOT).as_posix())
         for p in (ROOT/"figures/generated").glob("*.svg")}
assert len(figures)>=29
titles=[]
articles=[]
for n in range(1,24):
    id=f"C{n:02}"
    source=reading_chapter((ROOT/"chapters"/(id+".md")).read_text(),n)
    part=part_for(n)
    if n==part["start"]:
        previous = next((p for p in BOOK["parts"] if p["end"] == n-1), None)
        reflection = (f'<p class="reflection"><strong>Before moving on.</strong> {html.escape(previous["checkpoint"])}</p>'
                      if previous else "")
        if previous:
            pair=part_workshop_ids(previous["end"])
            reflection += '<p class="reflection">Transfer workshop: attempt ' + ' and '.join(f'<a href="#exercise-{i}">{i}</a>' for i in pair) + ' before reading the solutions.</p>'
        articles.append(f'<section class="part" id="part-{n}"><h2>{html.escape(part["title"])}</h2>{reflection}<p>{html.escape(part["intro"])}</p></section>')
    title=source.splitlines()[0].removeprefix("# ")
    titles.append((id,title))
    body=markdown.markdown("\n".join(source.splitlines()[1:]),extensions=["tables","fenced_code","pymdownx.arithmatex"],extension_configs={"pymdownx.arithmatex":{"generic":True}})
    body=re.sub(r"<(/?)h([2-5])>",lambda m:f"<{m[1]}h{int(m[2])+1}>",body)
    body=body.replace('src="../figures/','src="figures/')
    body=re.sub(r'href="\.\./figures/([^"]+)_CAPTION\.md"',r'href="#caption-\1"',body)
    # Keep each actual illustration and its short caption together; do not
    # wrap MathJax SVGs or the longer surrounding exposition.
    body=re.sub(r'(<p><img\b[^>]*></p>)\s*(<p>(?:<em>Figure|<a href="#caption-)[\s\S]*?</p>)',
                r'<div class="illustration">\1\2</div>',body)
    if n<23:
        body+=f'<p class="transition"><strong>Read onward.</strong> {html.escape(BOOK["bridges"][n-1])}</p>'
    else:
        body+='<h3>After the atlas</h3>'+markdown.markdown(BOOK["closing"])
    if n==23:
        body+=f'<p class="reflection"><strong>Part reflection.</strong> {html.escape(part["checkpoint"])}</p>'
    if n==23:
        body += '<p class="reflection">Transfer workshop: attempt <a href="#exercise-W09">W09</a> and <a href="#exercise-W10">W10</a>.</p>'
    articles.append(f'<article id="{id}"><h2>{html.escape(title)}</h2>{body}</article>')
captions=[]
for p in sorted((ROOT/"figures").glob("*_CAPTION.md")):
    if p.stem=="F1_1_CAPTION":
        continue # exploratory raster not included in the manuscript
    raw=p.read_text()
    title=raw.splitlines()[0].removeprefix("# ")
    # Caption appendix carries full prose, not merely inaccessible vector glyphs.
    content=markdown.markdown("\n".join(raw.splitlines()[1:]),extensions=["tables","pymdownx.arithmatex"],extension_configs={"pymdownx.arithmatex":{"generic":True}})
    # Caption-relative local links become durable exact-commit repository links.
    content=re.sub(r'href="(?!https?://|#|mailto:)([^"]+)"',lambda m:'href="https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/blob/'+commit+'/figures/'+html.escape(m[1],quote=True)+'"',content)
    captions.append(f'<section id="caption-{p.stem.removesuffix("_CAPTION")}"><h3>{html.escape(title)}</h3>{content}</section>')
toc="".join(f'<li><strong><a href="#part-{part["start"]}">{html.escape(part["title"])}</a></strong><ul>'+ 
            "".join(f'<li><a href="#{id}">{html.escape(title)}</a></li>' for id,title in titles[part["start"]-1:part["end"]])+
            '</ul></li>' for part in BOOK["parts"])
preface=markdown.markdown(BOOK["preface"])
def workshop_section(source, section_id, item_prefix):
    title, content = source.split("\n",1)
    rendered=markdown.markdown(content,extensions=["tables","pymdownx.arithmatex"],extension_configs={"pymdownx.arithmatex":{"generic":True}})
    rendered=re.sub(r"<h2>(W[0-9]{2})</h2>",lambda m:f'<h3 id="{item_prefix}-{m[1]}">{m[1]}</h3>',rendered)
    if item_prefix=="exercise":
        rendered=re.sub(r'<h3 id="exercise-(W[0-9]{2})">(W[0-9]{2})</h3>',lambda m:m[0]+f'<p class="workshop-key"><a href="#solution-{m[1]}">Solution {m[1]}</a> (after attempting)</p>',rendered)
    else:
        rendered=re.sub(r'<h3 id="solution-(W[0-9]{2})">(W[0-9]{2})</h3>',lambda m:m[0]+f'<p class="workshop-key"><a href="#exercise-{m[1]}">Return to investigation {m[1]}</a></p>',rendered)
    rendered=rendered.replace("<h2>","<h3>").replace("</h2>","</h3>")
    return f'<section class="appendix workshop" id="{section_id}"><h2>{html.escape(title.removeprefix("# "))}</h2>{rendered}</section>'
workshop_html=workshop_section(WORKSHOP,"workshop","exercise")
solutions_html=workshop_section(SOLUTIONS,"solutions","solution")

css=r"""
@page {size:A4; margin:18mm 17mm 18mm 17mm; @bottom-center {content:counter(page);font-size:9pt}}
html{font-family:'Atlas Serif',serif;font-size:11pt;color:#111;background:white}
body{margin:0;line-height:1.43;overflow-wrap:anywhere}
h1{font-size:28pt;line-height:1.14}
h2{font-size:22pt;line-height:1.2}
h3{font-size:15pt}h4{font-size:12pt}
.workshop-key{font-size:10pt;color:#465566;break-after:avoid;margin-top:-4pt}
h1,h2,h3,h4{break-after:avoid}
/* Flow chapters within each part, instead of forcing a nearly empty final
   page to be followed by a mandatory page break. Part openings retain a
   deliberate page boundary and a compact introduction. */
.part,.appendix{break-before:page}
.part{border-top:2pt solid #172c42;padding-top:14pt;margin-bottom:18pt;break-inside:avoid}
.part h2{color:#172c42;font-size:25pt;margin:0 0 10pt}
article{margin-top:24pt}
article>h2{border-top:0.65pt solid #aeb6bf;padding-top:12pt;margin-bottom:12pt;color:#172c42}
.illustration{break-inside:avoid;margin:10pt 0}
.illustration p{margin:4pt 0;font-size:10pt}
.transition,.reflection{border-left:2pt solid #aeb6bf;padding-left:9pt;margin:12pt 0;break-inside:avoid}
.reflection{background:#f2f4f5;padding:9pt}
.toc ul{margin:3pt 0 8pt;padding-left:18pt;list-style:none}
.toc li{margin:0 0 3pt}
.toc>ol{list-style:none;padding-left:0}
.preface{break-before:page;break-after:page}
.cover{padding-top:36mm}
.cover h1{font-size:32pt;max-width:90%;color:#172c42}
.cover .subtitle{font-size:14pt;color:#465566;line-height:1.4}

p,li{orphans:3;widows:3}
img{display:block;max-width:100%;max-height:130mm;width:auto;height:auto;margin:8pt auto}
/* Keep figures intact, but do not make every paragraph containing inline math indivisible. */
p:has(>img[src^="figures/"]){break-inside:avoid}
pre{white-space:pre-wrap;font-size:9pt;break-inside:avoid}
table{border-collapse:collapse;max-width:100%;font-size:10pt}
th,td{border-bottom:1px solid #aaa;padding:3pt 5pt;text-align:left}
#C23 th{overflow-wrap:normal}
tr{break-inside:avoid}thead{display:table-header-group}
mjx-container[display="true"]{break-inside:avoid;max-width:100%;overflow-wrap:normal}
a{color:#222;text-decoration:underline}
.cover{break-after:page}.toc{break-after:page}
"""
# Use only the checked-in faces for manuscript text, including page numbers.
from shutil import copytree
font_dir=ROOT/"vendor/print"
copytree(font_dir,SITE/"assets/print",dirs_exist_ok=True)
font_hashes={}
for face in ("Regular","Italic","Bold","BoldItalic"):
    name=f"LiberationSerif-{face}.ttf"
    font_hashes[name]=persisted("vendor/print/"+name)
    weight=700 if "Bold" in face else 400
    style="italic" if "Italic" in face else "normal"
    css+=f"""@font-face{{font-family:'Atlas Serif';font-weight:{weight};font-style:{style};
        src:url('assets/print/{name}') format('truetype')}}"""
# Pin the code face and the subset symbol absent from Liberation Serif.
for name, family, weight in [
    ("DejaVuSansMono.ttf", "Atlas Mono", 400),
    ("DejaVuSerif.ttf", "Atlas Symbols", 400),
    ("DejaVuSerif-Bold.ttf", "Atlas Symbols", 700),
]:
    font_hashes[name]=persisted("vendor/print/"+name)
    css+=f"""@font-face{{font-family:'{family}';font-weight:{weight};
        src:url('assets/print/{name}') format('truetype')}}"""
css+="html{font-family:'Atlas Serif','Atlas Symbols',serif} pre,code{font-family:'Atlas Mono',monospace}"
css+="@page{@bottom-center{font-family:'Atlas Serif'}}"
doc=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>A Mathematical Atlas of Computational Difficulty — Review edition</title><style>{css}</style><script>window.MathJax={{options:{{enableAssistiveMml:true}}}};</script><script defer src="assets/mathjax-3.2.2-tex-mml-svg.js"></script></head><body><main><section class="cover"><h1>A Mathematical Atlas of Computational Difficulty</h1><p class="subtitle">Tasks, resources, reductions and the limits of computation</p><p>Grand Challenge Labs</p><p><strong>Editorial review candidate — not approved for publication.</strong></p><p>Source revision: {commit}</p></section><section class="preface"><h2>How to read this book</h2>{preface}</section><nav class="toc" aria-label="Table of contents"><h2>Contents</h2><ol>{toc}<li><a href="#workshop">The transfer workshop</a></li><li><a href="#solutions">Worked solutions and self-assessment</a></li><li><a href="#captions">Figure descriptions and provenance</a></li></ol></nav>{''.join(articles)}{workshop_html}{solutions_html}<section class="appendix" id="captions"><h2>Figure descriptions and provenance</h2>{''.join(captions)}</section></main></body></html>"""
(SITE/"print-review.html").write_text(doc)
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(SITE)))
Thread(target=server.serve_forever,daemon=True).start()
pdf=OUT/"CDA_atlas_REVIEW_ONLY.pdf"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":665,"height":1123})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        response=page.goto(f"http://127.0.0.1:{server.server_port}/print-review.html",wait_until="load",timeout=90000)
        assert response.status==200
        page.wait_for_function("!!(window.MathJax && window.MathJax.startup && window.MathJax.startup.promise)",timeout=90000)
        page.evaluate("() => window.MathJax.startup.promise")
        page.emulate_media(media="print")
        loaded=page.evaluate("""async () => {
          const faces = [...document.fonts].filter(f => f.family.includes('Atlas '));
          await Promise.all(faces.map(f => f.load()));
          await document.fonts.ready;
          return faces.filter(f => f.status === 'loaded').length;
        }""")
        assert loaded == len(font_hashes), loaded
        evidence=page.evaluate("""() => ({
          articles:document.querySelectorAll('article').length,
          workshopInvestigations:document.querySelectorAll('#workshop h3[id^=exercise-]').length,
          workshopSolutions:document.querySelectorAll('#solutions h3[id^=solution-]').length,
          math:document.querySelectorAll('mjx-container').length,
          assistive:document.querySelectorAll('mjx-assistive-mml').length,
          mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node=merror]').length,
          images:document.images.length,
          badImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth||!i.alt.trim()).map(i=>i.src),
          badLinks:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
          lang:document.documentElement.lang,
          overflow:document.body.scrollWidth>document.documentElement.clientWidth+24
        })""")
        assert evidence["workshopInvestigations"]==evidence["workshopSolutions"]==len(WORKSHOP_IDS)
        assert evidence["articles"]==23 and evidence["math"]>1000 and evidence["assistive"]==evidence["math"] and evidence["images"]>=29,evidence
        assert not (evidence["mathErrors"] or evidence["badImages"] or evidence["badLinks"] or errors),evidence
        # Preserve browser MathML in the HTML artifact. Chromium PDF does not
        # export MathML as Formula tags; for print only, mark each rendered
        # expression as an image with the exact source TeX as a text fallback.
        tagged_math=page.evaluate("""() => {
          let count=0;
          for(const item of MathJax.startup.document.math) {
            const el=item.typesetRoot;
            if(!el || !item.math) continue;
            const wrapper=el.parentElement;
            if(!wrapper || !wrapper.classList.contains('arithmatex')) continue;
            const svg=el.querySelector('svg');
            if(!svg) continue;
            const rect=svg.getBoundingClientRect();
            const align=svg.style.verticalAlign;
            const clone=svg.cloneNode(true);
            clone.removeAttribute('aria-hidden');
            clone.setAttribute('xmlns','http://www.w3.org/2000/svg');
            clone.setAttribute('width',String(rect.width));
            clone.setAttribute('height',String(rect.height));
            clone.style.verticalAlign='';
            const img=new Image();
            img.alt='Mathematical expression (TeX): '+item.math;
            img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(clone));
            img.style.cssText='display:inline-block;margin:0;max-width:100%;height:auto;width:'+rect.width+'px;vertical-align:'+align;
            el.replaceWith(img);
            count++;
          }
          return count;
        }""")
        assert tagged_math==evidence["math"],(tagged_math,evidence["math"])
        evidence["print_math_text_alternatives"]=tagged_math
        page.evaluate("() => Promise.all([...document.images].map(i=>i.decode()))")
        assert page.evaluate("() => [...document.images].every(i=>i.complete && i.naturalWidth>0 && i.alt.trim())")
        assert not evidence["overflow"],evidence
        # Use text ranges because adjacent columns can stretch a header cell.
        evidence["stepHeaderLines"]=page.evaluate("""() => {
          const headers = [...document.querySelectorAll('#C23 th')]
            .filter(th => th.textContent.trim() === 'Step');
          return headers.map(th => {
            const range = document.createRange();
            range.selectNodeContents(th);
            return range.getClientRects().length;
          });
        }""")
        assert evidence["stepHeaderLines"] == [1], evidence
        evidence["print_font_sha256"]=font_hashes
        evidence["browser_version"]=browser.version
        expected_alt=page.evaluate("""() => [...document.querySelectorAll('article img, .workshop img')]
           .filter(i => i.src.includes('/figures/generated/')).map(i => i.alt)""")
        page.pdf(path=pdf,prefer_css_page_size=True,print_background=True,tagged=True,outline=True)
        browser.close()
finally:
    server.shutdown()
    server.server_close()
reader=PdfReader(pdf)
root=reader.trailer["/Root"]
marked=bool(root.get("/MarkInfo",{}).get("/Marked",False))
tagged="/StructTreeRoot" in root
def flatten(items):
    for item in items:
        if isinstance(item,list):
            yield from flatten(item)
        else:
            yield str(getattr(item,"title",""))
bookmarks=list(flatten(reader.outline))
chapter_bookmarks=[id for id,title in titles if any(t.startswith(id+" ") for t in bookmarks)]
workshop_bookmarks=sum(bookmarks.count(key) for key in WORKSHOP_IDS)
assert workshop_bookmarks==2*len(WORKSHOP_IDS),(workshop_bookmarks,bookmarks)

actual_alt=[]
roles=Counter()
alt=Counter()
seen=set()
def visit(x):
    if isinstance(x,IndirectObject):
        key=(x.idnum,x.generation)
        if key in seen:
            return
        seen.add(key)
        x=x.get_object()
    if isinstance(x,list):
        for y in x:
            visit(y)
    elif isinstance(x,dict):
        role=str(x.get("/S",""))
        if role:
            roles[role]+=1
            if "/Alt" in x:
                description=str(x["/Alt"])
                if not description.startswith("Mathematical expression (TeX): "):
                    actual_alt.append(description)
                alt["math" if description.startswith("Mathematical expression (TeX): ") else "other"]+=1
        if "/K" in x:
            visit(x["/K"])
visit(root["/StructTreeRoot"])
assert actual_alt == expected_alt and len(actual_alt)==32, (actual_alt,expected_alt)
assert roles["/H1"]==1 and roles["/TH"]>0 and roles["/TD"]>0,roles
evidence["illustrations_in_source_order"]=True
assert marked and tagged and len(chapter_bookmarks)==23 and len(reader.pages)>23
assert alt["math"]==evidence["math"] and alt["other"]==evidence["images"],(alt,evidence)
assert str(root.get("/Lang",""))=="en"
evidence.update(source_commit=commit,pages=len(reader.pages),tagged=tagged,marked=marked,
    outline_entries=len(bookmarks),chapter_bookmarks=len(chapter_bookmarks),workshop_bookmarks=workshop_bookmarks,
    pdf_lang=str(root.get("/Lang","")),pdf_structure_roles=dict(roles),
    pdf_math_tex_alt=alt["math"],pdf_illustration_alt=alt["other"],
    pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),pdf_bytes=pdf.stat().st_size,
    figure_sha256=figures,publication_authorized=False,pdf_ua_certified=False,
    math_accessibility_boundary="Exact TeX alternatives on PDF Figure tags, not semantic Formula tags or a validated spoken-math experience; HTML retains assistive MathML.")
(OUT/"PRINT_REVIEW.json").write_text(json.dumps(evidence,indent=2)+"\n")
print(json.dumps({k:v for k,v in evidence.items() if k!="figure_sha256"},indent=2))
