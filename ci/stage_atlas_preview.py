"""Build the integrated review edition; never deploy."""
from pathlib import Path
from shutil import copyfile, rmtree
from hashlib import sha256
from book_reading import BOOK, reading_chapter, part_for, WORKSHOP, SOLUTIONS, part_workshop_ids
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"/"atlas-docs"
if OUT.exists():
    rmtree(OUT)
for d in ("chapters","figures/generated","assets"):
    (OUT/d).mkdir(parents=True,exist_ok=True)
vendor=ROOT/"vendor/mathjax/tex-mml-svg.js"
assert sha256(vendor.read_bytes()).hexdigest()=="1f17a7ed95ff4a4b27d16bf0fb5f80b915686ee8673e82983a2876ecf8cb9fae"
copyfile(vendor,OUT/"assets/mathjax-3.2.2-tex-mml-svg.js")
copyfile(ROOT/"ci/assets/keystone-review.css",OUT/"assets/keystone-review.css")
index=["# A Mathematical Atlas of Computational Difficulty","","**Integrated review candidate. Not approved for publication.**","","## How to read this book","",BOOK["preface"],"","## Contents",""]
for n in range(1,24):
    name=f"C{n:02}.md"
    source=ROOT/"chapters"/name
    title=source.read_text().splitlines()[0].removeprefix("# ")
    part=part_for(n)
    if n==part["start"]:
        index.extend(["",f'### {part["title"]}',"",part["intro"],""])
    index.append(f"- [{title}](chapters/{name})")
    chapter=reading_chapter(source.read_text(),n)
    if n < 23:
        chapter += f'\n\n## Read onward\n\n{BOOK["bridges"][n-1]}\n\n[Continue to Chapter {n+1}](C{n+1:02}.md)\n'
    else:
        chapter += "\n\n## After the atlas\n\n"+BOOK["closing"]+"\n"
    if n==part["end"]:
        chapter += "\n\n**Part reflection.** "+part["checkpoint"]+"\n"
        pair=part_workshop_ids(n)
        chapter += "\n**Transfer workshop.** Attempt " + " and ".join(f"[{i}](../workshop.md#{i.lower()})" for i in pair) + " before reading the worked solutions.\n"

    (OUT/"chapters"/name).write_text(chapter)
for source in (ROOT/"figures/generated").iterdir():
    if source.is_file():
        copyfile(source,OUT/"figures/generated"/source.name)
for source in (ROOT/"figures").glob("*_CAPTION.md"):
    copyfile(source,OUT/"figures"/source.name)
def keyed_links(source, target, label):
    for i in range(1,11):
        key=f"W{i:02}"
        marker=f"## {key}\n"
        assert source.count(marker)==1
        source=source.replace(marker,marker+f"\n[{label} {key}]({target}#{key.lower()})\n")
    return source
(OUT/"workshop.md").write_text(keyed_links(WORKSHOP,"solutions.md","Solution after attempting"))
(OUT/"solutions.md").write_text(keyed_links(SOLUTIONS,"workshop.md","Return to investigation"))
index.extend(["","## Cumulative practice","","- [The transfer workshop: ten investigations](workshop.md)","- [Worked solutions and self-assessment](solutions.md)"])
(OUT/"index.md").write_text("\n".join(index)+"\n")
print("Staged 23 chapters for review only.")
