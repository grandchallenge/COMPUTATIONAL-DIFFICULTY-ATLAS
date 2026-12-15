# FP10 — A midpoint proof for one reachable pair

**Status:** Unaccepted vector candidate; chapter-level review and final print/accessibility acceptance pending.

**Caption and text alternative.** On the directed graph a to b to c to d and a to e, the query R(a,d,2) with allowance four splits at c into R(a,c,1) and R(c,d,1) with allowance two. Split at b and d, giving four true base cases: arcs a to b, b to c, c to d and the zero-length path d to d. A depth-first evaluator keeps only the active recursive stack; this is one successful choice of midpoints, not the full search tree.

**Source:** figures/src/progressive/part*.json; export using \`python figures/src/progressive/generate.py\`. Exact mathematical tables/diagrams, not benchmark measurements. Misconceptions: M13,M19.
