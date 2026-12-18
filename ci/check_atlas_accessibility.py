"""Run pinned axe-core against the static reading edition, including captions."""
from hashlib import sha256
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
import sys

site = Path('build/atlas-site').resolve()
script = Path(sys.argv[1])
assert sha256(script.read_bytes()).hexdigest() == '880970c081707360e64f34cea25ff91892f5bc95675b0776925b9709dd8a68bb'
results = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for path in sorted(site.rglob('index.html')):
        page = browser.new_page()
        page.goto(path.as_uri())
        page.evaluate("MathJax.startup.promise")
        page.add_script_tag(path=str(script))
        report = page.evaluate("""async () => {
          const result = await axe.run(document, {
            runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}
          });
          return {
            passed:result.passes.length,
            incomplete:result.incomplete.map(r => r.id),
            violations:result.violations.map(r => [r.id,r.nodes.map(n=>n.target)]),
            math:document.querySelectorAll('mjx-container').length,
            semantic:document.querySelectorAll('mjx-assistive-mml > math:not(:empty)').length
          };
        }""")
        # Check the actual browser accessibility tree, including MathJax.
        session = page.context.new_cdp_session(page)
        tree = session.send("Accessibility.getFullAXTree")["nodes"]
        exposed = [node for node in tree if not node["ignored"]]
        report["math_roles"] = sum(n["role"]["value"] == "MathMLMath" for n in exposed)
        report["main_roles"] = sum(n["role"]["value"] == "main" for n in exposed)
        report["figure_order"] = [
            n.get("name", {}).get("value") for n in exposed if n["role"]["value"] == "image"
        ] == page.locator('img[src*="/figures/generated/"]').evaluate_all('(imgs)=>imgs.map(i=>i.alt)')
        page.keyboard.press("Tab")
        report["first_focus"] = page.evaluate("document.activeElement.tagName")
        page.set_viewport_size({"width": 320, "height": 720})
        report["overflow_px"] = page.evaluate("document.documentElement.scrollWidth - 320")
        results[str(path.relative_to(site))] = report
        page.close()
    browser.close()
Path("build/atlas-accessibility.json").write_text(json.dumps(results,indent=2)+"\n")
assert len(results)>=26 and 'index.html' in results
bad = {k:v for k,v in results.items() if v['violations'] or v['math']!=v['semantic'] or not v['passed']
       or v['math_roles'] != v['math'] or v['main_roles'] != 1 or not v['figure_order']
       or v['first_focus'] == 'BODY' or v['overflow_px'] > 0}
assert not bad, bad
print(len(results), "pages checked. Incomplete axe rules require manual review.")
