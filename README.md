# A Mathematical Atlas of Computational Difficulty

Grand Challenge Labs (GCL) pedagogical monograph. **12 of 23 chapters have explicit protected admission records; all 23 manuscripts are present in this integrated editorial candidate.** The complete book is not yet fully illustrated, certified for accessibility, or publicly released.

The governing priorities are mathematical correctness, pedagogical clarity and faithfully renderable mathematical notation. Exact Wolfram figure source and complete vector exports must be committed, validated and read back **before** display.

## Read the admitted chapters

The core sequence now runs without a missing introduction:

- [C01 — What is a computational problem?](chapters/C01.md)
- [C02 — Algorithms, cost models and asymptotics](chapters/C02.md)
- [C03 — Efficient computation and P](chapters/C03.md)
- [C04 — Verification and NP](chapters/C04.md)
- [C05 — Reductions and hardness](chapters/C05.md)
- [C06 — NP-completeness](chapters/C06.md)
- [C07 — coNP and complements](chapters/C07.md)
- [C08 — P versus NP](chapters/C08.md)
- [C09 — Quantifiers and the polynomial hierarchy](chapters/C09.md)
- [C10 — Memory and PSPACE](chapters/C10.md)

Additional admitted resource/decidability keystones:

- [C15 — Quantum computation](chapters/C15.md)
- [C20 — Decidability and the halting problem](chapters/C20.md)

**Read the current manuscript as an educational work in progress, not a certified final edition.** Mathematical theorem claims rely on their stated proofs and cited classical sources; finite CI examples and editorial approval are not formal machine-checkable proof certificates.

## Protected editorial evidence

- [Six-keystone admission C01/C04/C05/C10/C15/C20](reviews/KEYSTONE_SIX_PROTECTED_ADMISSION.md)
- [Introductory C02/C03 return reconciliation](reviews/CDA_INTRO_003_RETURN_RECONCILIATION.md)
- [CORE-004 C06–C09 correction ledger](reviews/CDA_CORE_004_RETURN_RECONCILIATION.md)
- [CORE-004 exact-head protected admission receipt](reviews/CDA_CORE_004_PROTECTED_ADMISSION_RECEIPT.md)
- [Atlas completion programme, issue #29](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/issues/29)

The six-keystone preview renderer uses strict MkDocs, MathJax, Chromium layout replay, and a review-only PDF. The correction programme additionally tests exact mathematical examples and markup in C02–C09. **CI success is not equivalent to final figure approval, accessibility tagging or public publication authorization.**

## Integrated editorial candidate

This candidate includes all 23 manuscripts. Twelve chapters have explicit admission records listed above. Five additional manuscripts (C11–C14, C16) were merged as reviewed correction successors in PRs #54–#57 and #61; their [exact-head correction evidence and current mathematical-text continuity are reconciled](reviews/CDA_FIVE_CORRECTION_SUCCESSORS_RECONCILIATION.md); final chapter admission remains pending. Six new chapters (C17–C19, C21–C23) are editorial candidates, not independently certified or approved for publication.

Build the complete review edition locally:

    python ci/stage_atlas_preview.py
    python -m mkdocs build --strict -f mkdocs-atlas-preview.yml

The repository-pinned MathJax assets support offline rendering. Browser replay is separate from the strict build; final figures, tagged PDF and release acceptance remain pending.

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
