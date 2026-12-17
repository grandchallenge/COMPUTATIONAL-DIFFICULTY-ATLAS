# Atlas scholarly review 002

Internal editorial review against protected 665ffbcb662d80ba12fc34d63d10efac4f8dc356 for [controller 29](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS/issues/29). The hashes below identify the revised manuscripts. Compare them with the same paths at the baseline. This review covers the specified arguments and teaching examples. It gives no independent return, admission, certification or publication approval.

## Mathematical findings

| Chapter | Check and disposition |
|---|---|
| C07 | Use the Cook–Reckhow map onto TAUT. Its output is a formula. A verifier for a formula and proof returns a bit. Parsing covers invalid formulas. For bounded divisors, the smallest prime factor determines the first accepting threshold. |
| C08 | A feasible prefix has at least one feasible child. The first differing bit decides lexicographic order. Trying zero before one therefore minimizes, whereas WP38A maximizes. Neither construction supplies the hypothetical decision algorithm. |
| C10 | The recurrence answers a fixed pair query. Enumerating accepting endpoints completes the simulation without retaining all endpoints. Zero-length paths cover identical endpoints. |
| C15 | Separate pure states from arbitrary states and specify reversible classical gates. A nontrivial square root of unity splits 21. For an odd prime power the two factors of the difference of squares have gcd dividing two, so only one can carry the odd prime and must carry its entire power. Retrying coprime bases cannot fix that case. |
| C16 | Sequential evaluation alone omits the generation cost. Uniformity supplies the descriptions in polynomial time. Matrix squaring and midpoint recursion use the same existential choice with different storage costs. No strict separation follows. |
| C17 | The edge branches cover all feasible witnesses, including those choosing both endpoints. The CLIQUE translation sends fixed positive k to an unbounded budget m−k. Define large gates by fan-in so weft can be read off one finite circuit. |
| C18 | A returned cover of size four and the guarantee imply only 2 ≤ OPT ≤ 4. The separate cover of size two closes the interval on this path. State the encoding and city count for the metric argument. The nonmetric shortcut costs 18 against optimum 8. |
| C19 | Specify one order for each point mass. Two orders cost two and four cost four, giving mean 10/3 and mean ratio 5/3. The latter uses constant optimum two. Domination compares pushed mass with target mass, including zero target probabilities. |
| C21 | Separate program generation from execution. Make rejection loop in the recognizer-to-HALT construction. Complementing the oracle answer would require a total bit. A recognizer can remain silent. |
| C22 | The constant-input simulator reduces the complement of HALT to the complement of TOT, including invalid codes. This proves nonrecognizability where the quantifier pattern alone only gives membership. The jump and its complement supply witnesses on opposite sides of each level. |
| C23 | State the direction of the oracle reduction. Reconcile the two greedy SAT choices with the exact witnesses. In the parity construction each variable occurs twice and the root equation is the sole remaining consistency test. The support restriction is essential to the width claim. |

## Source checks and limits

- Compare [Krajíček, chapter 27](https://doi.org/10.1017/CBO9781139107211.029) for the proof-system definition, [Shor, section 5](https://arxiv.org/pdf/quant-ph/9508027v2) for the order reduction and odd prime powers, and [EPFL notes](https://www.epfl.ch/labs/disopt/wp-content/uploads/2021/03/notes05.pdf) for the weft convention and complete problems.
- Compare [Marks, section 16](https://math.berkeley.edu/~marks/notes/computability_notes_v1.pdf) for the jump and level correspondence. [Ji et al., version 4](https://arxiv.org/abs/2001.04383v4) concerns the interactive verifier. Retain the distinction from ordinary decision and from the restricted native promise.
- Compared the statements of WP37, WP38A and WP38B linked in C23 at MATHSOLVE revision 7e47aa5d3a1c8f40d66bc00b3262eda48012f4f5. This checks the reported scope. No Lean replay or unrestricted time lower bound is inferred.
- Run `python -m unittest discover -s tests -p test_atlas_completion.py` for finite examples. The truth-table test covers both preferences on all 255 nonempty model sets. The empty set stops at the initial decision. The graph test includes loops and isolated vertices. The prime-power test samples seven odd powers. These checks cannot prove general theorems.
- The print check measures the C23 Step text range at print width. Verify the exported PDF separately. Whole-book independent reading, final figure approval, accessible reading order and spoken math testing remain open.

## Revised chapter SHA-256

```
8cbe4bcd6b19dd222290b97fd7cd10523ddfb024558c10b516e683e66966574c  chapters/C07.md
7d4461b3eee317116c4a09ee6799b532b10301cf1d2ab36f47c4c35e2c08bcb6  chapters/C08.md
60ef35bd6a4afdd8cf8c10e3c2a0c63572ce33d05a1af9ead698ce7853410344  chapters/C10.md
40d9df19ad513e8625300a0e9097274c2fa16da9f4413f3ee2339b995e46eb6d  chapters/C15.md
59e791ffb9ed9835179897a4688a401769e3fcd5cc90dd4ef01d68b81f2e6238  chapters/C16.md
e0253b5879dbbab4902c81232e8f16c1752088a59acac0f8f29ad5023100c09e  chapters/C17.md
33190affd003926486437c0950bdbada183fc58328552b57330bee23f28602fe  chapters/C18.md
6006bb1c23e00d4e49928d789150210f66fcc411e75388d83bc890997008973d  chapters/C19.md
b68b5f43fc0555345bc0d3d010017d7f8df675989204d06a580b9f9c6986b18d  chapters/C21.md
939b5ff55ed34a6dc6c7d552a2b94a84d623f0373a732d2d19fc6be7e42df025  chapters/C22.md
744144de3435d76e73383692cf70575faf7943887d62473ce1e40bddaa0e99b7  chapters/C23.md
```
