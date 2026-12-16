# CDA book qualification 001 — editorial and rendering evidence

Baseline: protected commit `41883c02667cb0d7f325889b926219535cee1f64`, exact tree `c7e1e70eda47cf4712d97e810f88157b458154ce`. The [139-page workshop edition](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/actions/runs/49678975594/artifacts/16944028526) and companion HTML archive were checksum-verified. [Machine-readable evidence](CDA_BOOK_QUALIFICATION_001.json) binds chapter hashes, historical merges, figure hashes and observed widths.

## Findings and correction

- All 139 baseline pages rendered and reviewed as layout contact sheets; all 32 exact-source figures individually rendered from the hosted HTML print surface at its intended 665 CSS-pixel content width. Observed widths span approximately 398–665 CSS pixels. Grayscale inspection found the diagrams readable at that scale; no separate print-device or low-vision qualification is inferred.
- All seventeen historically admitted or reviewed correction-successor files differ in whole-file bytes. Eight of twelve historical admissions match after heading and figure-note projection; C07, C08, C10, C15 have substantive successor text. Four of five correction successors match the same projection; C16 has substantive successor text. Six later chapters remain editorial candidates. The comparison is a continuity aid, not review acceptance.
- C15 distinguishes full factorization (function output) from the C07 bounded-divisor language; NP-completeness of the latter would imply NP = coNP. C23 is aligned. F23.2 alternative text names the many-one contract instead of applying it to oracle reductions. FP13 identifies its matrix as a bipartite adjacency (biadjacency) matrix. Other eighteen progressive SVGs regenerate identically after normalization of glyph-definition ordering; original bytes retained.
- The reading projection uses 21 exact source-line edits: sixteen pure production notes removed from the reading surface and five mixed paragraphs retain mathematical scope without workflow narration. Chapter sources retain original notes. Edition-level review warning and claim boundaries remain.
- The print stylesheet no longer prevents page breaks in every paragraph containing inline math images. Keep-together applies to actual figure images.

## Disposition

Editorial qualification candidate, not independent review return or publication decision. Source-lineage comparisons, targeted source checks, all-figure grayscale display inspection and full-page contact-sheet review do not constitute exhaustive mathematical proofreading or final production acceptance. Historical review provenance and reserved authority remain unchanged. HTML MathML and PDF TeX alternatives are not validated spoken mathematics or PDF/UA certification. Exact candidate replay and hosted print postflight required before integration.

After integration: targeted exact-successor mathematical review of four changed historical admissions, changed correction successor and six later candidates, alongside full-text reading and independent accessibility review. Use existing #29 controller; do not duplicate jobs or treat audit as final acceptance.
