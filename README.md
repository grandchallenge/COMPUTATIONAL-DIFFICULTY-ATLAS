# A Mathematical Atlas of Computational Difficulty

**Grand Challenge Labs · Review manuscript** · 23 chapters, 32 illustrations and 10 investigations with worked solutions.

How hard is it to find a route, check a proposed route, or count all the routes that meet a budget? The same map can give rise to three different computational problems. The Atlas follows questions like these from efficient algorithms to the limits of computability.

[Start at Chapter 1](chapters/C01.md) · [Compare the main results in Chapter 23](chapters/C23.md) · [Try the workshop](architecture/TRANSFER_WORKSHOP.md) · [Check your solutions](architecture/TRANSFER_SOLUTIONS.md)

## Contents

### I · The language of difficulty

- [01 · What Is a Computational Problem?](chapters/C01.md)
- [02 · Algorithms, Cost Models, and Asymptotics](chapters/C02.md)
- [03 · Efficient Computation and the Class P](chapters/C03.md)
- [04 · Verification, Certificates, and NP](chapters/C04.md)
- [05 · Reductions — Translating Problems, Transporting Difficulty](chapters/C05.md)

Can you distinguish the cost of a particular algorithm from a claim about every algorithm, and tell which direction a reduction transports a solver?

[Investigations 1 and 2](architecture/TRANSFER_WORKSHOP.md#w01) · [Worked solutions](architecture/TRANSFER_SOLUTIONS.md#w01)

### II · The architecture of complexity

- [06 · NP-Completeness — Finding the Hardest Verification Problems](chapters/C06.md)
- [07 · coNP — When a Counterexample Is Easy to Check](chapters/C07.md)
- [08 · P versus NP — The Boundary We Cannot Yet Draw](chapters/C08.md)
- [09 · Quantifiers, Alternation, and the Polynomial Hierarchy](chapters/C09.md)
- [10 · Space — How Much Must a Computation Remember?](chapters/C10.md)
- [11 · Quantified Boolean Games and PSPACE-Completeness](chapters/C11.md)
- [12 · Beyond Polynomial Time — Exponential Resources and Hierarchies](chapters/C12.md)

Can you explain why NP-completeness, the polynomial hierarchy, and PSPACE-completeness are three distinct claims, and why a strict endpoint need not identify a particular strict inclusion?

[Investigations 3 and 4](architecture/TRANSFER_WORKSHOP.md#w03) · [Worked solutions](architecture/TRANSFER_SOLUTIONS.md#w03)

### III · Changing the coordinates

- [13 · Counting Solutions — #P, the Permanent, and PP](chapters/C13.md)
- [14 · Randomness as a Computational Resource](chapters/C14.md)
- [15 · Quantum Computation — What Changes When the Machine Changes?](chapters/C15.md)
- [16 · Parallel Computation — Work, Depth, NC, and P-Completeness](chapters/C16.md)
- [17 · Parameterized Complexity — Which Part of the Input Is Difficult?](chapters/C17.md)
- [18 · Approximation — How Close Is Close Enough?](chapters/C18.md)
- [19 · Average-Case Complexity — Difficulty Under Which Distribution?](chapters/C19.md)

Can you compare two complexity claims without silently changing their output, model, resource, accuracy, parameter or distribution?

[Investigations 5 and 6](architecture/TRANSFER_WORKSHOP.md#w05) · [Worked solutions](architecture/TRANSFER_SOLUTIONS.md#w05)

### IV · The limits of computation

- [20 · Decidability — Where Computation Ends](chapters/C20.md)
- [21 · Reductions Beyond Decidability](chapters/C21.md)
- [22 · The Arithmetical Hierarchy — Layers of Unsolvability](chapters/C22.md)

Can you distinguish a difficult decidable language from a recognizable but undecidable one, and explain why a totality question has a different quantifier structure?

[Investigations 7 and 8](architecture/TRANSFER_WORKSHOP.md#w07) · [Worked solutions](architecture/TRANSFER_SOLUTIONS.md#w07)

### V · Reading the atlas

- [23 · The Atlas — A Multidimensional Map of Computational Difficulty](chapters/C23.md)

Given a new computational difficulty claim, can you specify the exact task, model, resource, quantifier and transfer theorem before drawing a conclusion?

[Investigations 9 and 10](architecture/TRANSFER_WORKSHOP.md#w09) · [Worked solutions](architecture/TRANSFER_SOLUTIONS.md#w09)

## Review status

The [whole-book review](reviews/CDA_PRODUCTION_REVIEW_003.md) checked selected claims in every chapter and all ten solutions. Two agent referees rechecked the corrections. All 32 illustrations were accepted for editorial use. The [production evidence](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/issues/29#issuecomment-7832665408) records the print and accessibility checks. Public release and external certification remain separate decisions.

The historical admission records below cover twelve earlier manuscripts. Five further chapters entered as [correction successors](reviews/CDA_FIVE_CORRECTION_SUCCESSORS_RECONCILIATION.md). These records do not confer admission on revised text.

- [Earlier text comparisons](reviews/CDA_BOOK_QUALIFICATION_001.md)
- [Mathematical review of eleven revised chapters](reviews/CDA_SCHOLARLY_REVIEW_002.md)
- [Six-keystone admission C01/C04/C05/C10/C15/C20](reviews/KEYSTONE_SIX_PROTECTED_ADMISSION.md)
- [Introductory C02/C03 return reconciliation](reviews/CDA_INTRO_003_RETURN_RECONCILIATION.md)
- [CORE-004 C06–C09 correction ledger](reviews/CDA_CORE_004_RETURN_RECONCILIATION.md)
- [CORE-004 exact-head protected admission receipt](reviews/CDA_CORE_004_PROTECTED_ADMISSION_RECEIPT.md)
- [Atlas completion programme, issue #29](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/issues/29)

## Build the review edition

The [integrated workflow](.github/workflows/cda-integrated-print-review.yml) specifies dependencies, verifies the saved Wolfram exports before display and produces the tagged review PDF. With those dependencies installed, build the HTML edition from the repository root.

```sh
python ci/verify_persisted_wolfram_assets.py --figures F15_1 F2_1 F3_1 F3_2 F4_3 F6_2
python ci/stage_atlas_preview.py
python -m mkdocs build --strict -f mkdocs-atlas-preview.yml
```

- [All 23 chapters and prerequisite structure](architecture/CHAPTER_DEPENDENCY_GRAPH.md)
- [Five recurring pedagogical anchor problems](architecture/ANCHOR_PROBLEM_TRAJECTORIES.md)
- [Transfer workshop: ten cumulative investigations](architecture/TRANSFER_WORKSHOP.md)
- [Worked solutions and six-step self-assessment](architecture/TRANSFER_SOLUTIONS.md)
- [Full figure programme](architecture/FIGURE_PROGRAMME.md)
- [Misconception ledger](architecture/MISCONCEPTION_LEDGER.md)
- [Pedagogical charter](governance/PEDAGOGICAL_CHARTER.md)
- [Mathematical typography and figure production](governance/VISUAL_PRODUCTION_SPEC.md)
- [Wolfram save-before-display policy](governance/WOLFRAM_SAVE_BEFORE_DISPLAY.md)

The keystone Wolfram figures and 19 progressive LaTeX/dvisvgm vector candidates (FP02, FP03, FP06–FP11, FP12–FP19, FP18T, FP21–FP22), plus seven F23 map candidates, are source-persisted. They are not final accepted illustrations. FP11–FP14 and FP16 have passed bounded finite-example and vector XML checks; final-width visual inspection, reproducible export and accessibility review remain open. Preserve the generator-specific source provenance and save-before-display discipline.
