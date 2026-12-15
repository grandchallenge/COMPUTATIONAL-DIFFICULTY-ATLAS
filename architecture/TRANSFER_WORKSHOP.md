# The transfer workshop

Ten cumulative investigations, two for each part of the book. These are not a replacement for the chapter exercises. They test whether you can use the Atlas on new instances and claims.

For every investigation write six short, numbered answers: **1. Task; 2. Resource; 3. Mechanism; 4. Guarantee; 5. Obstruction; 6. Transfer.** Where a claim fails, say exactly which step fails and supply a counterexample or a missing hypothesis. State what would be sufficient to repair the claim, rather than simply saying it is false. Use the worked solutions only after attempting the problem.

Allow approximately 15–25 minutes per investigation, longer for W08 and W09. The suggested time is a planning aid, not a measured student outcome.

## W01

**Part I — A small table, a large number** (C01–C04)

SUBSET SUM receives a list of positive binary integers and a nonnegative binary target $T$, and asks whether a subset sums to exactly $T$. Repeated entries represent distinct selectable positions. Consider weights $(3,5,6)$ with targets 8 and 7.

A programmer says: “My Boolean table has only $(m+1)(T+1)$ entries, where $m$ is the number of weights. This is a polynomial-time algorithm for SUBSET SUM.”

Construct the table recurrence, compute both answers, account for its resources in the encoded input length, and determine precisely when its running time is polynomial. Explain how a decision answer could be turned into a subset witness using the table.

## W02

**Part I — Transporting a solver** (C01, C05)

PARTITION asks whether a list of positive binary integers can be divided into two groups of equal sum (empty groups are allowed). Given a SUBSET SUM instance with total weight $S$ and $0<T<S$, append two additional positions of weights $2S-T$ and $S+T$.

For weights $(3,5,6)$ and targets 8 and 7, compute the translated lists. Prove both implications of the proposed reduction, handle the remaining target cases, and account for output bit length.

A colleague claims that a polynomial-time SUBSET SUM solver follows if PARTITION has a polynomial-time solver, and that this same construction also shows the reverse implication. Which inference is justified by the stated construction?

## W03

**Part II — One bit is not a witness** (C04, C06, C08; previews C13)

Consider the formula

$$
F=(a\lor b)\land(\neg a\lor c)\land(\neg c\lor b).
$$

A black box decides SAT exactly. Use its answers to construct the lexicographically greatest satisfying assignment in order $(a,b,c)$ with $1>0$. Write the restricted queries and their outcomes. Enumerate the satisfying assignments of this tiny instance independently to check your answer.

Explain which complexity consequence would follow if the black box were polynomial-time, and why the construction does not supply an efficient general counting algorithm or prove that the black box exists.

## W04

**Part II — A graph that is not explicitly listed** (C02, C03, C10, C12)

A graph has the $k$-bit strings, with $k\ge1$, as vertices; each vertex $x$ has the single outgoing edge to $(x+1)\bmod 2^k$. The input supplies $k$ in unary and two $k$-bit strings. The rule is fixed, so the graph is not enumerated.

For $k=3$ and endpoints 0 and 7, calculate the shortest directed path length. Generalize to arbitrary endpoints. Compare (i) explicit graph generation and BFS, (ii) the direct walk and (iii) a symbolic algorithm for deciding reachability or computing the shortest length.

A claim says that the long walk proves an exponential lower bound for reachability in the encoded input length. Diagnose the error. Would outputting the entire path be a different contract?

## W05

**Part III — A randomized check with a precise error** (C14, C19)

Given two explicit $n$-bit strings $x,y$, choose a uniformly random $n$-bit string $r$. Accept equality if

$$
\bigoplus_{i=1}^n r_i x_i=\bigoplus_{i=1}^n r_i y_i.
$$

For $x=101$, $y=100$, enumerate the eight masks. Derive the error bound for all unequal inputs and for independent repetition with acceptance only when every trial accepts.

A speaker calls this an exponentially faster algorithm for equality because the error decreases exponentially. Distinguish error, time, random bits and input reading. Does the guarantee rely on a distribution over input pairs?


## W06

**Part III — Work versus quality on two processors** (C16, C18)

A list of positive integer job durations must be assigned to two identical machines. Jobs are indivisible, all are available initially, and the objective is to minimize the largest total duration assigned to either machine (the makespan). A greedy algorithm takes jobs in input order, assigning each to the currently less-loaded machine; ties go to machine 1.

Run it on $(1,1,2)$, find the optimum independently, and prove for all inputs that the greedy makespan is at most $3/2$ times optimum. Hint: consider the last job assigned to a machine attaining the final makespan.

Why is this a quality guarantee rather than a parallel execution-time theorem about the greedy algorithm? Explain why the same proof does not establish the bound on machines with different speeds or on jobs with precedence constraints.

## W07

**Part IV — Silence is not a negative answer** (C20, C21)

A program simulates a supplied machine on its input for a fixed number $B$ of steps, answers YES if it halts, and answers NO otherwise. Treat the simulation as an effective step-by-step procedure in the fixed encoded machine model.

Give a correct decision contract for this procedure. Construct a halting program that it misclassifies if the desired task is HALT. Then suppose there is a total computable function $b(M,x)$ that bounds the halting time of every pair that eventually halts. Show what algorithm this would give for HALT and why such a function cannot exist.

Explain why a finite timeout can nevertheless be a useful engineering control. Specify what it establishes and what it does not.

## W08

**Part IV — Turning a quantifier into a program** (C21, C22)

Let $R(e,x,y)$ be a fixed decidable predicate on natural numbers. For each encoded parameter $e$, construct a program $P_e$ that, on input $x$, searches $y=0,1,2,\ldots$ and halts at the first $y$ for which $R(e,x,y)$ holds.

Prove the exact equivalence

$$
P_e\text{ is total}\quad\Longleftrightarrow\quad
\forall x\,\exists y\,R(e,x,y).
$$

For a concrete pair of cases, use $R(0,x,y)\iff y\ge x$ and $R(1,x,y)\iff x\ne 3\land y\ge x$. Determine the first witness when one exists. Construct the reduction at the level of code, without deciding the quantified statement during translation.

Why does successful testing on finitely many inputs not prove totality? Relate the universal and existential obligations to C22.

## W09

**Part V — An obstruction depends on the proof model** (C16, C23)

A simple cycle of length $m\ge3$ has a Boolean variable $z_i$ on the edge from vertex $i$ to vertex $i+1$ (indices modulo $m$). The equation at vertex $i$ is

$$
z_{i-1}\oplus z_i=c_i,
$$

where each charge $c_i$ is a supplied bit. Decide whether all equations can hold simultaneously, and construct a satisfying assignment whenever possible.

Work the two four-vertex charge vectors $(1,0,1,0)$ and $(1,0,0,0)$. Prove that on an inconsistent charge vector every proper subset of vertex equations is satisfiable.

An analyst observes that every proper subsystem is consistent and concludes that deciding consistency requires exponential time. Identify the missing transfer theorem. Do not assume any particular proof system or claim a lower bound for one that has not been specified.

## W10

**Part V — When a solver's promise matters** (C01, C05, C08, C23)

A proposed oracle for UNIQUE-SAT answers YES on formulas with exactly one satisfying assignment and NO on unsatisfiable formulas. It has no required behavior on formulas with two or more satisfying assignments. The oracle takes polynomial time on all inputs satisfying its promise.

A researcher proposes solving unrestricted SAT by sending the input formula unchanged to this oracle. Test the proposal on $x\lor y$ and on $x\land\neg x$. Is the identity map a promise-preserving reduction?

Explain what an alternative polynomial-time translator would have to establish in order to make a single oracle query solve unrestricted SAT. Distinguish a conditional theorem about such a translator from a construction or proof that one exists. If a solver supplied a witness instead of a bit, would efficient verification alone repair the missing completeness guarantee?
