"""Finite regressions for new examples, not proofs of general theorems."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def branch(edges, k):
    if k < 0:
        return False
    if not edges:
        return True
    if k == 0:
        return False
    return any(branch(tuple(e for e in edges if v not in e), k-1) for v in edges[0])

def matching_cover(edges):
    cover = set()
    for u, v in edges:
        if u not in cover and v not in cover:
            cover.update((u, v))
    return cover

class Completion(unittest.TestCase):
    def test_graph_examples_exhaustive(self):
        for n in range(6):
            V = range(n)
            pairs = list(combinations(V, 2))
            for mask in range(1 << len(pairs)):
                edges = [e for i,e in enumerate(pairs) if mask >> i & 1]
                optimum = next(k for k in range(n+1)
                    if any(all(u in s or v in s for u,v in edges)
                           for s in combinations(V,k)))
                for k in range(n+1):
                    self.assertEqual(branch(edges,k), optimum <= k)
                self.assertFalse(branch(edges,-1))
                s = matching_cover(edges)
                self.assertTrue(all(u in s or v in s for u,v in edges))
                self.assertLessEqual(len(s),2*optimum)

    def test_average_example(self):
        for n in range(21):
            self.assertEqual(Fraction(1,2**n)*2**n,1)
        # pushforward from four equiprobable inputs to two outputs
        D = [Fraction(1,4)]*4
        E = [Fraction(1,4),Fraction(3,4)]
        f = [0,0,0,1]
        for cost in product(range(5),repeat=2):
            self.assertLessEqual(sum(D[x]*cost[f[x]] for x in range(4)),
                                 3*sum(p*c for p,c in zip(E,cost)))

    def test_parity_shortcut(self):
        # all assignments on a complete graph of four vertices
        edges = list(combinations(range(4),2))
        charges = set()
        for bits in product((0,1),repeat=len(edges)):
            charges.add(tuple(sum(b for e,b in zip(edges,bits) if v in e)%2
                              for v in range(4)))
        self.assertEqual(charges,{c for c in product((0,1),repeat=4) if sum(c)%2==0})

    def test_chapter_contract(self):
        for n in range(1,24):
            p = ROOT/"chapters"/f"C{n:02}.md"
            self.assertTrue(p.is_file(),str(p))
            s = p.read_text()
            self.assertTrue(s.startswith("# C"),p.name)
            self.assertRegex(s,r"(?im)^## .*Exercises")
            self.assertRegex(s,r"(?im)^## .*Map update")
        for n in (17,18,19,21,22,23):
            s=(ROOT/"chapters"/f"C{n:02}.md").read_text()
            self.assertIn("Editorial candidate",s)
            self.assertIn("Primary sources",s)

class FinalSix(unittest.TestCase):
    def test_fptas_rounding(self):
        for B in range(101):
            eps = Fraction(1, B+1)
            for opt in range(B+1):
                self.assertLess((1+eps)*opt, opt+1)
                self.assertEqual(int((1+eps)*opt), opt)

    def test_average_positive_moment(self):
        for n in range(1, 65):
            p = Fraction(1, 2**(n//2))
            self.assertEqual(p*2**n, 2**(n-n//2))
            self.assertLessEqual(p*p*2**n, 2)

    def test_ordered_pair_parity_star(self):
        for n in range(1, 9):
            edges = [(u,v) for u in range(n) for v in range(n) if u!=v]
            for charges in product((0,1), repeat=n):
                a = {e: charges[e[1]] if e[0]==0 else 0 for e in edges}
                actual = tuple(sum(a[e] for e in edges if v in e)%2 for v in range(n))
                self.assertEqual(actual[1:], charges[1:])
                self.assertEqual(actual==charges, sum(charges)%2==0)
                self.assertEqual(sum(actual)%2, 0)

    def test_endpoint_and_reduction_contract(self):
        patterns = [p for p in product((False,True), repeat=4) if any(p)]
        self.assertEqual(len(patterns), 15)
        self.assertTrue(all(any(p) for p in patterns))
        self.assertTrue(all(any(not p[i] for p in patterns) for i in range(4)))
        source = (ROOT/'figures/src/F23_atlas_maps.tex').read_text()
        self.assertIn('At least one adjacent inclusion is strict', source)
        self.assertIn('Logspace many-one', source)
        self.assertIn('box gives the many-one contract', source)
        self.assertNotIn('No adjacent strictness follows', source)

class BookReadingTests(unittest.TestCase):
    def test_reading_projection_preserves_chapter_text(self):
        import sys
        sys.path.insert(0, str(ROOT/"ci"))
        from book_reading import BOOK, reading_chapter, part_for
        self.assertEqual(len(BOOK["bridges"]), 22)
        self.assertEqual(len(BOOK["parts"]), 5)
        for n in range(1,24):
            source=(ROOT/"chapters"/f"C{n:02}.md").read_text()
            expected="".join(line for i,line in enumerate(source.splitlines(keepends=True))
                             if not (i<6 and line.startswith("**Status:**")))
            for edit in BOOK["reader_projection_edits"].get(f"C{n:02}",[]):
                self.assertEqual(expected.count(edit["old"]+"\n"),1)
                expected=expected.replace(edit["old"]+"\n",(edit["new"]+"\n") if edit["new"] else "")
            self.assertEqual(reading_chapter(source,n),expected)
            self.assertLessEqual(part_for(n)["start"],n)
            self.assertGreaterEqual(part_for(n)["end"],n)

class PedagogicalThreads(unittest.TestCase):
    def test_cover_clique_reduction(self):
        for n in range(5):
            pairs=set(combinations(range(n),2))
            ordered=sorted(pairs)
            for mask in range(1<<len(ordered)):
                edges={e for i,e in enumerate(ordered) if mask>>i&1}
                complement=pairs-edges
                for k in range(n+1):
                    clique=any(all(e in edges for e in combinations(v,2))
                               for v in combinations(range(n),k))
                    cover=branch(tuple(sorted(complement)),n-k)
                    self.assertEqual(clique,cover)

    def test_path_ordering_ensemble(self):
        from itertools import permutations
        path=((1,2),(2,3),(3,4))
        costs=[len(matching_cover(p)) for p in permutations(path)]
        self.assertEqual(sorted(costs),[2,2,4,4,4,4])
        self.assertEqual(Fraction(sum(costs),len(costs)),Fraction(10,3))
        self.assertEqual(Fraction(sum(costs),2*len(costs)),Fraction(5,3))
        self.assertFalse(branch(path,1))
        self.assertTrue(branch(path,2))

    def test_sat_anchor(self):
        witnesses=[(a,b,c) for a,b,c in product((0,1),repeat=3)
                   if (a or b) and (not a or c) and (not b or not c)]
        self.assertEqual(witnesses,[(0,1,0),(1,0,1)])
        self.assertEqual(max(witnesses),(1,0,1))
        self.assertEqual(Fraction(len(witnesses),8),Fraction(1,4))

    def test_distribution_cost_example(self):
        self.assertEqual(Fraction(100,4)+Fraction(3,4),Fraction(103,4))
        self.assertEqual(Fraction(300,4)+Fraction(1,4),Fraction(301,4))
        self.assertLessEqual(Fraction(301,4),3*Fraction(103,4))

class RemainingAnchorThreads(unittest.TestCase):
    def test_reachability_boolean_squaring(self):
        from functools import lru_cache
        # Exhaust all directed loop-free graphs on four vertices.
        n=4
        pairs=[(u,v) for u in range(n) for v in range(n) if u!=v]
        for mask in range(1<<len(pairs)):
            edges={e for i,e in enumerate(pairs) if mask>>i&1}
            @lru_cache(None)
            def R(u,v,j):
                if j==0:
                    return u==v or (u,v) in edges
                return any(R(u,w,j-1) and R(w,v,j-1) for w in range(n))
            M=[[u==v or (u,v) in edges for v in range(n)] for u in range(n)]
            for j in range(1,3):
                M=[[any(M[u][w] and M[w][v] for w in range(n))
                    for v in range(n)] for u in range(n)]
                self.assertTrue(all(M[u][v]==R(u,v,j) for u in range(n) for v in range(n)))
            for u in range(n):
                seen={u}
                for _ in range(n-1):
                    seen |= {v for a,v in edges if a in seen}
                self.assertEqual({v for v in range(n) if M[u][v]},seen)

    def test_factor_order_and_bounded_divisor(self):
        from math import gcd, prod, isqrt
        def query(n,b):
            return 2<=b<n and any(n%d==0 for d in range(2,b+1))
        def prime(n):
            return n>=2 and not any(n%d==0 for d in range(2,isqrt(n)+1))
        self.assertEqual([pow(2,j,21) for j in range(7)],[1,2,4,8,16,11,1])
        self.assertEqual((gcd(8-1,21),gcd(8+1,21)),(7,3))
        for n in range(2,129):
            m=n; factors=[]
            while m>1:
                if m==2 or not query(m,m-1):
                    factors.append(m); break
                lo,hi=2,m-1
                while lo<hi:
                    mid=(lo+hi)//2
                    if query(m,mid):hi=mid
                    else:lo=mid+1
                factors.append(lo); m//=lo
            self.assertEqual(prod(factors),n)
            self.assertTrue(all(prime(p) for p in factors))
            for b in range(2,n):
                self.assertEqual(query(n,b),min(factors)<=b)
            for a in range(2,n):
                if gcd(a,n)!=1:continue
                r=next(j for j in range(1,n) if pow(a,j,n)==1)
                if r%2==0 and pow(a,r//2,n)!=n-1:
                    t=pow(a,r//2,n)
                    for g in (gcd(t-1,n),gcd(t+1,n)):
                        self.assertTrue(1<g<n and n%g==0)

    def test_metric_shortcut_contract(self):
        from itertools import permutations
        for diagonal in (4,7):
            def w(a,b):
                return 0 if a==b else 2 if (a-b)%4 in (1,3) else diagonal
            def cost(path):
                return sum(w(a,b) for a,b in zip(path,path[1:]))
            optimum=min(cost((0,)+p+(0,)) for p in permutations((1,2,3)))
            metric=all(w(a,c)<=w(a,b)+w(b,c)
                       for a,b,c in product(range(4),repeat=3))
            self.assertEqual(optimum,8)
            self.assertEqual(metric,diagonal==4)
            self.assertEqual(cost((1,0,1,2,3,2,1)),12)
            self.assertEqual(cost((1,0,2,3,1)),4+2*diagonal)
            self.assertEqual(cost((1,0,2,3,1))<=2*optimum,metric)

class TransferWorkshopTests(unittest.TestCase):
    def test_workshop_keys_and_part_alignment(self):
        import re, sys
        sys.path.insert(0,str(ROOT/"ci"))
        from book_reading import WORKSHOP, SOLUTIONS, WORKSHOP_IDS, BOOK, part_workshop_ids
        self.assertEqual(re.findall(r"^## (W[0-9]{2})$",WORKSHOP,re.M),WORKSHOP_IDS)
        self.assertEqual(re.findall(r"^## (W[0-9]{2})$",SOLUTIONS,re.M),WORKSHOP_IDS)
        for key in WORKSHOP_IDS:
            block=SOLUTIONS.split("## "+key+"\n",1)[1].split("\n## ",1)[0]
            self.assertEqual(re.findall(r"^\*\*([1-6])\. ",block,re.M),list("123456"))
        self.assertEqual([i for p in BOOK["parts"] for i in part_workshop_ids(p["end"])],WORKSHOP_IDS)
        self.assertTrue(all(not part_workshop_ids(n) for n in range(1,24) if n not in [5,12,19,22,23]))

    def test_subset_table_and_partition_reduction(self):
        def sums(ws):
            return {sum(w for w,bit in zip(ws,bits) if bit)
                    for bits in product((0,1),repeat=len(ws))}
        for m in range(5):
            for ws in product(range(1,5),repeat=m):
                total=sum(ws); oracle=sums(ws)
                for target in range(total+2):
                    rows=[{0}]
                    for w in ws:
                        rows.append(rows[-1]|{t+w for t in rows[-1] if t+w<=target})
                    self.assertEqual(target in rows[-1],target in oracle)
                    if target in rows[-1]:
                        t=target; selected=[]
                        for i in range(m,0,-1):
                            if t not in rows[i-1]:
                                selected.append(ws[i-1]); t-=ws[i-1]
                        self.assertEqual((t,sum(selected)),(0,target))
                    if 0<target<total:
                        translated=ws+(2*total-target,total+target)
                        self.assertEqual(sum(translated),4*total)
                        self.assertEqual(2*total in sums(translated),target in oracle)
                    else:
                        translated=(1,1) if target in (0,total) else (1,)
                        self.assertEqual(sum(translated)%2==0 and sum(translated)//2 in sums(translated),target in oracle)
        self.assertEqual(sums((3,5,6)),{0,3,5,6,8,9,11,14})

    def test_canonical_witness_oracle(self):
        assignments=list(product((0,1),repeat=3))
        truth=[t for t in assignments if (t[0] or t[1]) and (not t[0] or t[2]) and (not t[2] or t[1])]
        self.assertEqual(truth,[(0,1,0),(0,1,1),(1,1,1)])
        for mask in range(1<<len(assignments)):
            witnesses=[a for i,a in enumerate(assignments) if mask>>i&1]
            if not witnesses:continue
            prefix=()
            for i in range(3):
                positive=prefix+(1,)
                prefix=positive if any(w[:i+1]==positive for w in witnesses) else prefix+(0,)
            self.assertEqual(prefix,max(witnesses))

    def test_compact_cycle_distances(self):
        for k in range(1,7):
            n=2**k
            for a,b in product(range(n),repeat=2):
                length=0; current=a
                while current!=b:
                    current=(current+1)%n; length+=1
                self.assertEqual(length,(b-a)%n)

    def test_random_mask_error(self):
        for n in range(1,7):
            for d in range(1<<n):
                count=sum((d&r).bit_count()%2==0 for r in range(1<<n))
                self.assertEqual(count,2**n if d==0 else 2**(n-1))
        self.assertEqual([r for r in range(8) if (r&1).bit_count()%2==0],[0,2,4,6])

    def test_list_scheduling_bound(self):
        for m in range(6):
            for jobs in product(range(1,5),repeat=m):
                loads=[0,0]
                for p in jobs:loads[0 if loads[0]<=loads[1] else 1]+=p
                opt=min(max(sum(p for p,x in zip(jobs,assign) if x==0),
                            sum(p for p,x in zip(jobs,assign) if x==1))
                        for assign in product((0,1),repeat=m))
                self.assertLessEqual(2*max(loads),3*opt)
        self.assertEqual(max(3,1)*2,3*2)

    def test_cycle_charge_witness_and_deletion(self):
        for n in range(3,7):
            for charges in product((0,1),repeat=n):
                witnesses=[z for z in product((0,1),repeat=n)
                           if all(z[(i-1)%n]^z[i]==charges[i] for i in range(n))]
                self.assertEqual(bool(witnesses),sum(charges)%2==0)
                for omitted in range(n):
                    z=[0]*n
                    for d in range(1,n):
                        i=(omitted+d)%n;z[i]=z[(i-1)%n]^charges[i]
                    self.assertTrue(all(z[(i-1)%n]^z[i]==charges[i] for i in range(n) if i!=omitted))
        self.assertEqual([1^0,1^1,0^1,0^0],[1,0,1,0])

    def test_bounded_witnesses_and_promise_example(self):
        # Finite checks only: no finite regression can decide totality.
        for x in range(8):
            self.assertEqual(next(y for y in range(8) if y>=x),x)
            self.assertEqual([y for y in range(8) if x!=3 and y>=x],
                             [] if x==3 else list(range(x,8)))
        self.assertEqual(sum(bool(a or b) for a,b in product((0,1),repeat=2)),3)
        self.assertFalse(any(a and not a for a in (0,1)))

class SuccessorReview(unittest.TestCase):
    def test_prefix_order_on_every_three_bit_truth_table(self):
        words = list(product((0, 1), repeat=3))
        for mask in range(256):
            models = [w for i, w in enumerate(words) if mask & (1 << i)]
            if not models:
                continue  # initial decision query answers NO
            for first, expected in [(0, min(models)), (1, max(models))]:
                prefix = ()
                for k in range(1, 4):
                    feasible = any(w[:k] == prefix + (first,) for w in models)
                    prefix += (first if feasible else 1-first,)
                self.assertEqual(prefix, expected)
        anchor = [w for w in words if (w[0] or w[1]) and
                  (not w[0] or w[2]) and (not w[1] or not w[2])]
        self.assertEqual(anchor, [(0, 1, 0), (1, 0, 1)])

    def test_odd_prime_power_requires_separate_treatment(self):
        # No coprime base can give a nontrivial square root of 1 here.
        for n in (9, 25, 27, 49, 81, 121, 125):
            roots = [x for x in range(n) if x*x % n == 1]
            self.assertEqual(roots, [1, n-1])
        self.assertEqual([x for x in range(21) if x*x % 21 == 1],
                         [1, 8, 13, 20])

    def test_midpoint_and_matrix_against_graph_search(self):
        from functools import lru_cache
        vertices = range(3)
        pairs = list(product(vertices, repeat=2))
        for mask in range(512):
            edges = {p for i, p in enumerate(pairs) if mask & (1 << i)}
            relation = edges | {(v, v) for v in vertices}
            squared = {(u, v) for u, v in pairs if any(
                (u, m) in relation and (m, v) in relation for m in vertices)}

            @lru_cache(None)
            def reach(u, v, j):
                if not j:
                    return u == v or (u, v) in edges
                return any(reach(u, m, j-1) and reach(m, v, j-1)
                           for m in vertices)

            for u in vertices:
                seen, stack = {u}, [u]
                while stack:
                    a = stack.pop()
                    for b in vertices:
                        if (a, b) in edges and b not in seen:
                            seen.add(b)
                            stack.append(b)
                for v in vertices:
                    self.assertEqual(reach(u, v, 1), v in seen)
                    self.assertEqual((u, v) in squared, v in seen)


from itertools import combinations, permutations
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class PublicationReview(unittest.TestCase):
    def test_tour_reduction(self):
        for n in range(6):
            vertices = range(n)
            pairs = list(combinations(vertices, 2))
            for mask in range(1 << len(pairs)):
                edges = {e for k, e in enumerate(pairs) if mask & (1 << k)}
                # Enumerate paths from zero and separately score every tour.
                def closes(path):
                    if len(path) == n:
                        return (0, path[-1]) in edges
                    return any(closes(path + [v]) for v in vertices
                               if v not in path and tuple(sorted((v, path[-1]))) in edges)

                hamiltonian = n >= 3 and closes([0])
                if n < 3:
                    budget, cost = 2, 3  # fixed unit triangle
                else:
                    budget = n
                    cost = min(sum(1 if tuple(sorted((t[i-1], t[i]))) in edges else 2
                                   for i in vertices) for t in permutations(vertices))
                self.assertEqual(hamiltonian, cost <= budget, (n, mask))

    def test_svg_references(self):
        files = list((Path(__file__).resolve().parents[1]/'figures/generated').glob('*.svg'))
        self.assertEqual(len(files), 32)
        for path in files:
            root = ET.parse(path)
            ids = {e.get('id') for e in root.iter()}
            for element in root.iter():
                for key, value in element.attrib.items():
                    if key.endswith('href') and value.startswith('#'):
                        self.assertIn(value[1:], ids, (path, value))


if __name__=="__main__":
    unittest.main()
