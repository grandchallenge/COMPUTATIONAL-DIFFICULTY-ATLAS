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
        results[str(path.relative_to(site))] = report
        page.close()
    browser.close()
Path("build/atlas-accessibility.json").write_text(json.dumps(results,indent=2)+"\n")
assert len(results)>=26 and 'index.html' in results
bad = {k:v for k,v in results.items() if v['violations'] or v['math']!=v['semantic'] or not v['passed']}
assert not bad, bad
print(len(results), "pages checked. Incomplete axe rules require manual review.")
