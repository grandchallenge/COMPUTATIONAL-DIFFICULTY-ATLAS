# Worked solutions to the transfer workshop

Attempt the investigations before reading these solutions. Each uses the same six questions, not because every problem requires the same technique, but because the questions expose what must be justified.

**Self-assessment.** Score each of the six answers from 0 to 2: 0 = missing or mathematically incorrect; 1 = identifies the relevant distinction but omits a needed argument or hypothesis; 2 = correct and justified, with the appropriate scope. This gives 12 points per investigation, 24 per part, and 120 in total. A missing hypothesis that invalidates a transfer or guarantee earns zero for that step even if the numerical example is correct. Rework such a step before moving on. An alternative correct proof earns the same credit. These scores guide study; they are not a validated assessment of learning or a pass/fail certification.

## W01

**A small table, a large number**

**1. Task.** Decide exact subset sum, allowing each position at most once. A witness is a set of selected indices; it is a different output from a bit. Invalid encodings can be rejected.

**2. Resource.** Count Boolean table operations, memory cells and, ultimately, time in the bit length $L$ of the explicit list and target. The number $T$ may be exponential in $L$, since its own representation has only $O(\log(T+1)+1)$ bits.

**3. Mechanism.** Let $D(i,t)$ mean that a subset of the first $i$ positions sums to $t$, for $0\le t\le T$. Initialize $D(0,0)=1$ and $D(0,t)=0$ for $t>0$. With weight $w_i$, use

$$
D(i,t)=D(i-1,t)\lor\bigl(t\ge w_i\land D(i-1,t-w_i)\bigr),
$$

where the second term is false when $t<w_i$. The alternatives exclude or include position $i$; each uses only the preceding row. For target 8 the reachable totals by row are

| Weights processed | Reachable totals at most 8 |
|---|---|
| None | 0 |
| 3 | 0, 3 |
| 3, 5 | 0, 3, 5, 8 |
| 3, 5, 6 | 0, 3, 5, 6, 8 |

For target 7 restrict these rows to totals at most 7; positivity ensures larger totals cannot later decrease.

**4. Guarantee.** By induction on $i$, the recurrence represents exactly the feasible totals. Hence 8 is YES and 7 is NO. There are $(m+1)(T+1)$ entries; each takes constant Boolean operations in the indexed-table model, plus index and arithmetic overhead in a bit model. Two rows use $O(T+1)$ Boolean cells; the full table uses $O((m+1)(T+1))$. Both bounds are polynomial in the numerical target and list length.

**5. Obstruction.** This is a pseudo-polynomial algorithm. For example, weights $(2^k,2^k+1)$ and target $T=2^k$ have input length $O(k)$ but the stated table has exponentially many columns. The full-table implementation is polynomial when $T$ is polynomially bounded in input length, as with a unary target; that condition is not automatic for binary inputs. This observation is not a lower bound on all subset-sum algorithms.

**6. Transfer.** On a YES instance, begin at $(m,T)$. If the preceding row contains $t$, omit the current position; otherwise include it and subtract its weight. The recurrence guarantees the selected predecessor is true. The process reaches $(0,0)$, so the selected positions sum to $T$. In the example it omits 6 and includes 5 and 3. Retaining the full table enables witness reconstruction within the same pseudo-polynomial resource bound; retaining only the final bit does not provide the reconstruction history.

## W02

**Transporting a solver**

**1. Task.** Both languages are exact decision problems on explicit lists of positive binary integers. The reduction must preserve YES and NO, including the encoding convention.

**2. Resource.** Construct the new weights using addition and subtraction of integers of at most $O(L)$ bits, where $L$ is the original encoding length. Their binary lengths are at most a constant plus the bit length of $S$; computing $S$ is polynomial in $L$. Only two positions are added.

**3. Mechanism.** The new total is $S+(2S-T)+(S+T)=4S$, so each partition side must weigh $2S$. Each new weight exceeds $S$ and their sum is $3S>2S$. They must therefore be placed on different sides. The side containing $2S-T$ needs original positions of sum exactly $T$.

For $S=14$, the target 8 produces $(3,5,6,20,22)$; target 7 produces $(3,5,6,21,21)$.

**4. Guarantee.** If the source has a subset of sum $T$, put it with $2S-T$ and the complement with $S+T$. Both sides weigh $2S$. Conversely, a valid partition places the two new positions on opposite sides, so the first side yields the required source subset. In the YES example the groups can be $(3,5,20)$ and $(6,22)$, both 28. The target 7 example is NO because W01 showed no subset of sum 7. For $T=0$ or $T=S$, output a fixed YES instance $(1,1)$; for $T>S$ or malformed input output a fixed NO instance $(1)$. This includes the empty list with target zero.

**5. Obstruction.** The proof has a direction. The construction produces a PARTITION input from a SUBSET SUM input, not a SUBSET SUM input from an arbitrary PARTITION input. A valid reduction may also expand input length while remaining polynomial; it does not establish preservation of a particular parameter or distribution.

**6. Transfer.** Composing the translator with a polynomial PARTITION decider gives a polynomial SUBSET SUM decider. The reverse implication does hold by a different, simple reduction: for a valid PARTITION instance compute its total $S$, reject odd totals, and otherwise ask SUBSET SUM with target $S/2$; map malformed instances and odd totals to fixed NO instances. That is a separate proof, not a consequence of reversing the first arrow.

## W03

**One bit is not a witness**

**1. Task.** Find the greatest satisfying assignment in a fixed variable order, or report unsatisfiability. This is a designated search/function output, not a decision bit.

**2. Resource.** Count exact SAT oracle queries, their construction costs and lengths. The polynomial-time conclusion is conditional on a polynomial implementation of the oracle.

**3. Mechanism.** Query $F$ first; it is satisfiable. Maintain the invariant that the current restricted formula is satisfiable. At each variable try its positive literal; keep it if the oracle says YES, otherwise keep the negative literal. For this formula the successive trial queries are $F\land a$, $F\land a\land b$, and $F\land a\land b\land c$. All return YES.

**4. Guarantee.** For any satisfiable formula, at least one extension at the next variable is satisfiable; choosing the positive branch whenever possible gives the greatest prefix and hence the greatest complete witness. Here $b=0$ forces $a=1$ and $c=1$, contradicting the last clause. With $b=1$, $a=0$ permits either $c$, while $a=1$ forces $c=1$. The full witness set is $\{010,011,111\}$; the greatest is 111. For $n$ variables the construction uses at most $n+1$ queries, all with polynomial-length encodings.

**5. Obstruction.** Existence of a feasible prefix does not reveal how many assignments extend it. The prefix algorithm examines one branch per variable; it supplies no efficient general counting procedure. Nor does its finite trace on three variables implement a SAT oracle for arbitrary formulas.

**6. Transfer.** An exact polynomial-time SAT decider would give polynomial-time canonical witness construction, and by the completeness theorem in C06 would imply $P=NP$. This is an implication with an unproved antecedent. It does not prove $P=NP$ or any general collapse for counting classes.

## W04

**A graph that is not explicitly listed**

**1. Task.** The input is a compact rule for one cycle, fixed by the problem definition, plus two vertices. Decide reachability, return the minimum number of steps in binary, or output the whole path: these are three distinct tasks. Reject invalid strings.

**2. Resource.** The encoded input length is $\Theta(k)$, but the explicit graph contains $2^k$ vertices and $2^k$ arcs. Expansion itself takes exponential time and space for an explicitly stored graph.

**3. Mechanism.** The effect of $t$ steps is addition of $t$ modulo $2^k$. Therefore the shortest length from $s$ to $v$ is the unique residue

$$
d=(v-s)\bmod 2^k,\qquad 0\le d<2^k.
$$

For 0 to 7 with $k=3$, this is 7: the path is 0, 1, 2, 3, 4, 5, 6, 7.

**4. Guarantee.** The symbolic formula is correct because reaching $v$ requires precisely that congruence; all nonnegative solutions differ by multiples of $2^k$, so the least is the stated residue. Every valid pair is reachable, including equal endpoints by a zero-length path. Binary subtraction modulo $2^k$ can be performed in time polynomial in $k$; reachability itself is immediate after validation. An explicit BFS is also correct, but generating the adjacency lists already emits exponentially many vertex and edge records; the BFS core scans at most that many. A direct walk needs only a current vertex and a step counter, or $O(k)$ work bits, even when its step count is exponential.

**5. Obstruction.** A direct walk to the target can take $2^k-1$ transitions. That describes a particular mechanism, not the cost of every algorithm returning a bit or a binary distance. If the requested output lists every vertex on the shortest path, the 0-to-all-ones instance really does require exponentially many output symbols under that representation. That output-length lower bound belongs to the explicit-path task.

**6. Transfer.** The polynomial bound in C03 was for explicit input length. To transport it to a succinct input via expansion would require a polynomial-size, polynomial-time expansion or another reduction preserving the relevant resource. This expansion is exponential. A different structural argument works here because the rule is modular addition; it is not a general algorithm for arbitrary succinct graphs.

## W05

**A randomized check with a precise error**

**1. Task.** Decide equality of two explicitly supplied equal-length bit strings, with a specified bounded error. Invalid encodings are rejected before random testing.

**2. Resource.** In an elementary bit-operation model a trial reads the two strings and the $n$ random bits and uses $O(n)$ operations. With $q$ independent trials, a direct implementation uses $O(qn)$ operations and $qn$ independent random bits.

**3. Mechanism.** Write $d=x\oplus y$. Acceptance is equivalent to $\bigoplus_i r_i d_i=0$. For equal strings $d=0$, so every mask accepts. For unequal strings choose an index $j$ with $d_j=1$. Pair each mask with the mask obtained by flipping bit $j$. Exactly one of each pair accepts.

For 101 versus 100, $d=001$. Accept masks 000, 010, 100 and 110; reject 001, 011, 101 and 111.

**4. Guarantee.** For every fixed unequal input the false-acceptance probability is $1/2$. Under independent uniform masks, accepting only if all $q$ trials accept reduces it to $2^{-q}$. Equal inputs remain accepted with probability one. For error at most $\varepsilon$ with $0<\varepsilon<1$, take $q=\lceil\log_2(1/\varepsilon)\rceil$.

**5. Obstruction.** Exponential decay of an error probability is not exponential improvement in running time. For explicitly available strings, deterministic equality takes $O(n)$ bit comparisons and makes no errors. The randomized algorithm is not a faster general equality algorithm in this model.

**6. Transfer.** The probability bound holds for every fixed input pair, with probability taken over the independent random masks. It therefore holds after averaging over any input-pair distribution independent of the masks. A different communication model, in which distant parties hold the strings, would require a new accounting of shared randomness and communication. Reusing one mask $q$ times would not give the independent-repetition error bound.

## W06

**Work versus quality on two processors**

**1. Task.** Produce an assignment of every job to one of two identical machines, with makespan measured against the optimal assignment. All jobs are available initially; there are no precedence constraints or machine-dependent processing times.

**2. Resource.** The greedy construction uses one comparison and one load update per job, with polynomial bit cost. The approximation ratio measures schedule quality, not the time spent computing the assignment.

**3. Mechanism.** On $(1,1,2)$ the loads evolve from $(0,0)$ to $(1,0)$, then $(1,1)$, then $(3,1)$. Greedy makespan is 3. Assign the two unit jobs to one machine and the length-two job to the other: makespan 2. The total duration is 4, so no schedule can have makespan below 2.

**4. Guarantee.** Let $W$ be total duration and $p$ the duration of the last job assigned to a machine attaining the greedy makespan $C$. Immediately before that assignment its load was the smaller of the two loads (possibly equal). The sum of the two loads at that instant was at most $W-p$, so its load was at most $(W-p)/2$. Since it receives no more jobs,

$$
C\le (W-p)/2+p=W/2+p/2.
$$

Every feasible schedule has makespan at least $W/2$ and at least $p$, because jobs are indivisible. Consequently $C\le 3\mathrm{OPT}/2$. The example attains equality. An empty job list has both makespans zero and satisfies the inequality directly.

**5. Obstruction.** This proves a quality bound for an assignment construction under the stated scheduling model, not a claim about the computational depth of the greedy procedure or an exact optimality result. If processing times depend on machine speed, the load comparison and sum bound no longer have the same meaning. Precedence constraints may force idle time or prohibit a proposed schedule.

**6. Transfer.** The proof transports the two lower bounds on the unknown optimum into a bound on the greedy output. To transfer it to a different scheduling model one would need new bounds and a construction that is feasible there. For example, the corresponding load argument extends to $h$ identical machines as $C\le W/h+(1-1/h)p\le(2-1/h)\mathrm{OPT}$, with $h$ a positive number of machines. This is a new explicit calculation, not a machine-speed guarantee.

## W07

**Silence is not a negative answer**

**1. Task.** Decide the bounded-halting language: does the encoded machine halt on the encoded input within $B$ steps? Fix a step-count convention and reject malformed inputs. This differs from HALT, which has no time cutoff.

**2. Resource.** A finite simulation is computable. Its time depends on $B$ and simulation overhead; a binary encoding of $B$ does not imply polynomial running time in its bit length.

**3. Mechanism.** Perform at most $B$ transitions and check for a halting state, including the initial configuration. A machine that makes $B+1$ dummy transitions before halting is a valid YES instance of HALT but a NO instance of bounded halting at $B$.

**4. Guarantee.** The bounded procedure returns exactly whether halting occurs by the specified bound. If it returns NO, the only conclusion is that no halting state was reached during that interval. The machine may halt later.

**5. Obstruction.** Suppose a total computable $b(M,x)$ bounded the halting time of every eventually halting valid pair. Compute that value and run the bounded simulation. It accepts every halting pair and rejects every nonhalting pair, contradicting HALT's undecidability in C20. Hence no such uniform computable bound exists. This does not forbid finite upper bounds for particular programs with separate termination proofs.

**6. Transfer.** A timeout yields a sound negative HALT answer only when a separately proved bound for the relevant instance or restricted family applies. An engineering policy may stop a process when its resource budget is exhausted and report TIMEOUT; that is a legitimate third operational outcome. It cannot be relabelled as mathematical nontermination.

## W08

**Turning a quantifier into a program**

**1. Task.** Transform a natural-number parameter $e$ into code for a program that halts on every natural-number input exactly when the quantified predicate is true. Use a fixed natural-number encoding; if a general string-input totality convention is used, define the program to halt on malformed natural-number strings.

**2. Resource.** The translator is required to be total computable, not polynomial-time in this exercise. Running the translated program may be unbounded. The translation only writes a fixed search loop with the parameter $e$ embedded.

**3. Mechanism.** On input $x$, enumerate natural numbers $y$ in increasing order; run the given decider for $R(e,x,y)$ on each one. Halt when it returns true. Since each predicate evaluation terminates, any finite witnessing $y$ is eventually reached. If there is no witness, the loop never halts.

**4. Guarantee.** If $\forall x\,\exists y\,R(e,x,y)$, the preceding mechanism halts for each input. Conversely, if the program is total, on each input it halts at some witness $y$, proving the quantified condition. For $e=0$, the first witness is $y=x$ for every $x$. For $e=1$, the same first witness exists except at $x=3$, where no witness exists and the program loops forever. Thus $P_0$ is total and $P_1$ is not.

**5. Obstruction.** Finite successful tests establish only finitely many existential witnesses. For any finite tested set, a program that halts everywhere except one untested input passes those tests but is not total. Nor does a run that has not yet halted establish that no witness exists.

**6. Transfer.** The equivalence gives a computable many-one reduction from the encoded parameter language defined by the displayed universal-existential predicate to TOT. It works because code generation preserves both truth and falsity without solving the quantified condition. This is the constructive mechanism of the totality classification in C22. It does not place TOT in a resource-bounded decision class or prove that finite testing suffices.

## W09

**An obstruction depends on the proof model**

**1. Task.** Decide simultaneous satisfiability of the explicitly supplied cycle equations and, on YES instances, construct edge values. Use indices $0,\ldots,m-1$.

**2. Resource.** Count Boolean operations and output bits in the explicit charge-vector length $m$. A proof-width measure, if one is introduced, is a different resource and must specify what a proof line and inference are.

**3. Mechanism.** XOR all equations. Every edge variable occurs twice, so the left side is zero. A necessary condition is $\bigoplus_i c_i=0$. For sufficiency set $z_{m-1}=0$ and propagate $z_i=z_{i-1}\oplus c_i$ for $i=0,\ldots,m-2$. The last equation holds exactly when total charge is zero.

**4. Guarantee.** For $(1,0,1,0)$ the propagation yields $(1,1,0,0)$, satisfying every equation. For $(1,0,0,0)$ the total charge is odd, so no assignment exists. In general the decision criterion takes linear Boolean work and a satisfying assignment can be constructed with linear work and $m$ output bits. If a proper subset of equations is given, select a missing vertex $j$. Assign an arbitrary value to its outgoing edge $z_j$, then propagate around the cycle through vertices $j+1,\ldots,j-1$ modulo $m$. This satisfies every equation except possibly the omitted one. In particular it satisfies the specified proper subset, irrespective of the total charge.

**5. Obstruction.** Minimal inconsistency under deletion is a statement about which equations must be imposed together. It does not imply that detecting inconsistency requires enumeration of assignments or subsets. The global XOR criterion is an explicit counterexample to the exponential-time claim for this family.

**6. Transfer.** A lower bound for a specified restricted proof system could become a lower bound on a larger computational model only through a theorem connecting every admissible algorithm in that model to proofs in the system, with controlled resource overhead. No proof system or such theorem is supplied. The exercise illustrates the same logical boundary as the case study in C23, without asserting its separate width theorem for cycles.

## W10

**When a solver's promise matters**

**1. Task.** Unrestricted SAT requires a correct answer on every valid formula. The promised oracle has YES inputs with exactly one witness and NO inputs with zero witnesses; formulas with multiple witnesses lie outside its promise.

**2. Resource.** A polynomial-time translator and one polynomial-time oracle call would give polynomial decision time only if the translated input satisfies the promise and its length is polynomially bounded.

**3. Mechanism.** The formula $x\lor y$ has witnesses 01, 10 and 11. It is a SAT YES instance but falls outside the oracle's promise. The formula $x\land\neg x$ has no witnesses and belongs to the promised NO set.

**4. Guarantee.** The identity map is not a promise-preserving reduction. A correct translator $f$ would have to produce exactly one satisfying assignment when its source formula is satisfiable, and no satisfying assignments when the source is unsatisfiable. It would also need total polynomial computation on the adopted encoding, including mapping malformed source strings to a fixed promised NO instance.

**5. Obstruction.** Nothing constrains an oracle's answer or running time outside its promise. Efficiently checking a supplied witness can establish that a reported YES is sound, but it cannot ensure the solver actually returns a witness on every satisfiable unrestricted input. An absent or invalid witness does not prove unsatisfiability.

**6. Transfer.** If such a translator and the specified oracle both existed, their composition would decide SAT in polynomial time. The antecedent supplies the promise-preserving obligation; no construction of it follows from the identity map or the efficient witness verifier. This conditional transfer is not a proof of $P=NP$.

## What to revisit

If your weakest steps are Task or Resource, revisit Part I before studying another class map. If Mechanism or Guarantee is weak, reconstruct the proofs in Parts II and III without looking at the solutions. For Obstruction or Transfer, revisit Parts IV and V and write the exact missing hypothesis in each failed inference.

For a final independent check, take a computational claim not covered in the workshop. Write the same six answers, identify one mathematical result that is actually established, and give one additional result that would be needed to justify a stronger claim. The aim is a reusable method of investigation, not memorization of these ten answers.
