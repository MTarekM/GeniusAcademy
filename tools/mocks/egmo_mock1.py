"""Genius Academy EGMO Mock 1: six original proof problems over two days, with full proofs and marking schemes.

Problems are our own or rewritten 'twins' of classic ideas, never copied text.
Every claim a computer can test is checked below, so a wrong statement fails the build.
"""
import itertools, math, random
from common import proof, save

random.seed(23)

# P1: n^2 + 2^n is a square only for n = 6; and the (s, t) table
assert [n for n in range(1, 400) if math.isqrt(n * n + 2 ** n) ** 2 == n * n + 2 ** n] == [6]
assert [(s, t) for t in range(2, 6) for s in range(1, t) if s + t == 2 ** (t - 1) - 2 ** (s - 1)] == [(2, 4)]
assert all(2 ** (t - 2) >= 2 * t for t in range(6, 200))

# P2: Brahmagupta: in a cyclic quadrilateral with perpendicular diagonals, the perpendicular from P to AB bisects CD
def inter(P1, d1, P2, d2):
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    t = ((P2[0] - P1[0]) * (-d2[1]) - (P2[1] - P1[1]) * (-d2[0])) / det
    return (P1[0] + t * d1[0], P1[1] + t * d1[1])
def chord(P, d):  # points where the line P + t d meets the unit circle (t > 0 first)
    a = d[0] ** 2 + d[1] ** 2; b = 2 * (P[0] * d[0] + P[1] * d[1]); c = P[0] ** 2 + P[1] ** 2 - 1
    r = math.sqrt(b * b - 4 * a * c); t1, t2 = (-b + r) / (2 * a), (-b - r) / (2 * a)
    return (P[0] + t1 * d[0], P[1] + t1 * d[1]), (P[0] + t2 * d[0], P[1] + t2 * d[1])
for _ in range(500):
    rr, ph, th = random.uniform(0, .8), random.uniform(0, 2 * math.pi), random.uniform(0, math.pi)
    P = (rr * math.cos(ph), rr * math.sin(ph)); u = (math.cos(th), math.sin(th)); v = (-u[1], u[0])
    A, C = chord(P, u); B, D = chord(P, v)
    ab = (B[0] - A[0], B[1] - A[1]); perp = (-ab[1], ab[0])
    M = inter(P, perp, C, (D[0] - C[0], D[1] - C[1]))
    assert math.dist(M, C) - math.dist(M, D) < 1e-7 and abs(math.dist(M, C) - math.dist(M, D)) < 1e-7

# P3: Erdos-Ginzburg-Ziv for n = 2, 3, 4, 6 (every multiset of 2n-1 residues), and 2n-2 is not enough
def good(vals, n):
    reach = {(0, 0)}
    for x in vals:
        reach |= {(k + 1, (s + x) % n) for k, s in reach if k < n}
    return (n, 0) in reach
for n in (2, 3, 4, 6):
    assert all(good(c, n) for c in itertools.combinations_with_replacement(range(n), 2 * n - 1))
for n in range(2, 12):
    assert not good([0] * (n - 1) + [1] * (n - 1), n)

# P4: sum a/(b^2+1) >= 3/2 when a + b + c = 3
def s4(a, b, c): return a / (b * b + 1) + b / (c * c + 1) + c / (a * a + 1)
assert abs(s4(1, 1, 1) - 1.5) < 1e-12
for _ in range(30000):
    x, y, z = (random.random() ** 2 for _ in range(3)); k = 3 / (x + y + z)
    assert s4(k * x, k * y, k * z) >= 1.5 - 1e-12

# P5: Mantel: triangle-free graphs on 4 and 6 vertices have at most n^2/4 edges, and that is reached
for n in (4, 6):
    E = list(itertools.combinations(range(n), 2)); best = 0
    for bits in range(1 << len(E)):
        es = [E[i] for i in range(len(E)) if bits >> i & 1]
        if len(es) <= best: continue
        adj = [set() for _ in range(n)]
        for a, b in es: adj[a].add(b); adj[b].add(a)
        if not any(adj[a] & adj[b] for a, b in es): best = len(es)
    assert best == n * n // 4

# P6: Sperner: largest family of subsets of an n-set with none inside another is C(n, floor(n/2)), n = 1..4
def max_antichain(n):
    S = list(range(1 << n)); best = 0
    def rec(i, chosen):
        nonlocal best
        best = max(best, len(chosen))
        if len(chosen) + (len(S) - i) <= best: return
        for j in range(i, len(S)):
            x = S[j]
            if all((x & y) != x and (x & y) != y for y in chosen): rec(j + 1, chosen + [x])
    rec(0, []); return best
assert [max_antichain(n) for n in range(1, 5)] == [math.comb(n, n // 2) for n in range(1, 5)]

P = []
P.append(proof(1, "Number theory: factoring",
 r"Find all positive integers $n$ such that $n^2 + 2^n$ is a perfect square.",
 r"Write $n^2 + 2^n = m^2$ as $(m - n)(m + n) = 2^n$. Both factors are powers of 2, and they differ by $2n$, which is small compared with the larger factor. That leaves only a few cases.",
 [r"**Answer: $n = 6$.** Indeed $36 + 64 = 100 = 10^2$.",
  r"Suppose $n^2 + 2^n = m^2$ with $m > n \ge 1$. Then $(m - n)(m + n) = 2^n$, so $m - n = 2^s$ and $m + n = 2^t$ with $s < t$ and $s + t = n$.",
  r"The two factors differ by $2n$, an even number, so they have the same parity. Their product $2^n$ is even, so both are even: $s \ge 1$.",
  r"Subtracting, $2n = 2^t - 2^s$, so $n = 2^{t-1} - 2^{s-1} \ge 2^{t-1} - 2^{t-2} = 2^{t-2}$. Also $n = s + t < 2t$. Hence $2^{t-2} < 2t$.",
  r"This fails for $t = 6$ ($16 \ge 12$), and if $2^{t-2} \ge 2t$ then $2^{t-1} \ge 4t \ge 2(t+1)$, so it fails for every $t \ge 6$. Thus $t \le 5$.",
  r"Check every pair $1 \le s < t \le 5$ against $s + t = 2^{t-1} - 2^{s-1}$: the right side is $1, 3, 7, 15$ for $s = 1$; $2, 6, 14$ for $s = 2$; $4, 12$ for $s = 3$; $8$ for $s = 4$ (with $t$ increasing). The only match is $s = 2$, $t = 4$, where both sides are 6. So $n = 6$. $\blacksquare$"],
 [(2, r"Factors as $(m-n)(m+n) = 2^n$ and writes both factors as powers of 2, with $s \ge 1$ justified."),
  (3, r"Proves a bound such as $t \le 5$ (or $n \le$ some explicit number)."),
  (1, r"Checks the remaining cases completely."),
  (1, r"States the answer $n = 6$ and verifies it.")],
 check=r"A computer search up to $n = 400$ finds only $n = 6$.",
 trap=r"Forgetting that $m - n$ could be 1. Parity rules it out, but the proof has to say so.",
 note="The answer n = 6 found by trial, with no proof that there are no others, is worth 1 point at most."))

P.append(proof(2, "Geometry: angle chasing",
 r"""Let $ABCD$ be a convex quadrilateral inscribed in a circle, whose diagonals $AC$ and $BD$ are perpendicular and meet at $P$. The line through $P$ perpendicular to $AB$ meets the side $CD$ at $M$.

Prove that $M$ is the midpoint of $CD$.""",
 r"Show that $M$ is the same distance from $P$ as from $C$, and also from $D$. Each equality comes from an isosceles triangle, found by chasing equal angles through the circle and the right angles at $P$.",
 [r"Let the line through $P$ perpendicular to $AB$ meet $AB$ at $E$. Since $E$ and $M$ lie on opposite sides of $P$, and so do $A$ and $C$, the angles $\angle APE$ and $\angle MPC$ are vertical angles, so they are equal.",
  r"**In triangle $APB$.** It has a right angle at $P$, and $PE$ is its altitude. So $\angle APE = 90^\circ - \angle PAB = \angle PBA$, that is, $\angle APE = \angle DBA$.",
  r"**In the circle.** $\angle DBA$ and $\angle DCA$ stand on the same arc $AD$, so $\angle DBA = \angle DCA = \angle MCP$.",
  r"Together: $\angle MPC = \angle MCP$, so triangle $MPC$ is isosceles and $MP = MC$.",
  r"**The other half.** Triangle $CPD$ has a right angle at $P$. So $\angle MPD = 90^\circ - \angle MPC = 90^\circ - \angle MCP = \angle MDP$, and triangle $MPD$ is isosceles: $MP = MD$.",
  r"Hence $MC = MP = MD$, and since $M$ lies on $CD$, it is the midpoint. $\blacksquare$"],
 [(1, r"Identifies the vertical angles at $P$ (or sets up an equivalent angle relation)."),
  (2, r"Shows $\angle APE = \angle ABD$ using the right angle at $P$."),
  (2, r"Uses the circle to get $\angle ABD = \angle ACD$ and concludes $MP = MC$."),
  (2, r"Shows $MP = MD$ and finishes.")],
 check=r"A computer test on 500 random such quadrilaterals finds $MC = MD$ every time.",
 trap=r"Proving only $MP = MC$. That alone does not place $M$ in the middle; the second isosceles triangle, with the right angle at $P$, finishes the job.",
 note="A correct proof with coordinates (for example with P at the origin and the diagonals along the axes) earns full marks."))

P.append(proof(3, "Combinatorics: zero-sum subsets",
 r"""Call a positive integer $n$ *good* if among any $2n - 1$ integers one can always choose $n$ of them whose sum is divisible by $n$.

(a) Prove that 2 and 3 are good.

(b) Prove that if $a$ and $b$ are good, then $ab$ is good.

(c) Prove that for every $n \ge 2$ there are $2n - 2$ integers among which no $n$ have a sum divisible by $n$.""",
 r"For (b), work in two layers: first pull out many groups of $a$ numbers whose sums are multiples of $a$, then treat those multiples as $2b - 1$ new numbers and use that $b$ is good.",
 [r"**(a), $n = 2$.** Among 3 integers two have the same parity, and their sum is even.",
  r"**(a), $n = 3$.** Look at 5 integers modulo 3. If all three remainders 0, 1, 2 appear, one number of each has sum $\equiv 0 + 1 + 2 \equiv 0$. Otherwise at most two remainders appear among 5 numbers, so one remainder $r$ appears at least 3 times, and three such numbers have sum $\equiv 3r \equiv 0$.",
  r"**(b), first layer.** Take $2ab - 1$ integers. As long as at least $2a - 1$ of them remain, choose $a$ of them with sum divisible by $a$ (possible since $a$ is good) and set them aside. After setting aside $j$ groups, $2ab - 1 - ja$ numbers remain, which is at least $2a - 1$ while $j \le 2b - 2$. So we can set aside $2b - 1$ groups.",
  r"**(b), second layer.** Write the sums of these groups as $a c_1, a c_2, \dots, a c_{2b-1}$. Since $b$ is good, some $b$ of the $c_i$ have a sum divisible by $b$. The corresponding $b$ groups contain $ab$ numbers, with total $a\cdot(\text{a multiple of } b)$, which is divisible by $ab$. So $ab$ is good.",
  r"**(c)** Take $n - 1$ copies of 0 and $n - 1$ copies of 1. Any $n$ of them include $k$ ones with $1 \le k \le n - 1$, so their sum is $k$, not divisible by $n$.",
  r"**Conclusion.** By (a) and (b), every $n = 2^x 3^y$ is good, and (c) shows that $2n - 1$ cannot be lowered to $2n - 2$. $\blacksquare$"],
 [(2, r"Proves (a) for both 2 and 3."),
  (4, r"Proves (b), with the count of $2b - 1$ groups justified."),
  (1, r"Gives a correct example for (c).")],
 check=r"A computer check over every list of $2n - 1$ remainders confirms that 2, 3, 4 and 6 are good. In fact every positive integer is good (the Erdős-Ginzburg-Ziv theorem), but the general case needs a harder argument for primes.",
 trap=r"In (b), stopping too early: you need $2b - 1$ groups, not $b$, because $b$ being good only promises $b$ good groups out of $2b - 1$.",
 note="Part (a) alone is worth at most 2 points."))

P.append(proof(4, "Algebra: inequalities",
 r"Let $a$, $b$, $c$ be positive real numbers with $a + b + c = 3$. Prove that $$\frac{a}{b^2 + 1} + \frac{b}{c^2 + 1} + \frac{c}{a^2 + 1} \ \ge\ \frac32.$$",
 r"The squares in the denominators are awkward. Write each term as $a$ minus something, and bound that something from above using $b^2 + 1 \ge 2b$: the square disappears.",
 [r"**Rewrite one term.** $\dfrac{a}{b^2+1} = a - \dfrac{ab^2}{b^2 + 1}$.",
  r"**Bound the part taken away.** Since $b^2 + 1 \ge 2b$ (as $(b - 1)^2 \ge 0$), $\dfrac{ab^2}{b^2+1} \le \dfrac{ab^2}{2b} = \dfrac{ab}{2}$. So $\dfrac{a}{b^2+1} \ge a - \dfrac{ab}{2}$.",
  r"**Add the three terms.** The sum is at least $(a + b + c) - \dfrac{ab + bc + ca}{2} = 3 - \dfrac{ab + bc + ca}{2}$.",
  r"**Finish.** From $(a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0$ we get $ab + bc + ca \le \dfrac{(a+b+c)^2}{3} = 3$. So the sum is at least $3 - \dfrac32 = \dfrac32$. Equality holds when $a = b = c = 1$. $\blacksquare$"],
 [(3, r"Writes each term as $a - \dfrac{ab^2}{b^2+1}$ and bounds it below by $a - \dfrac{ab}{2}$."),
  (2, r"Adds the three bounds."),
  (2, r"Proves $ab + bc + ca \le 3$ and finishes.")],
 check=r"At $a = b = c = 1$ every term is $\tfrac12$ and the sum is exactly $\tfrac32$. A computer test on 30,000 random triples never goes below $\tfrac32$.",
 trap=r"Using $b^2 + 1 \ge 2b$ directly in the denominator: that gives $\dfrac{a}{b^2+1} \le \dfrac{a}{2b}$, an upper bound, which points the wrong way.",
 note="Checking a few numerical cases proves nothing and earns 0 points."))

P.append(proof(5, "Combinatorics: graphs",
 r"""At a party there are $2k$ people ($k \ge 1$), and some pairs are friends.

Prove that if there are more than $k^2$ pairs of friends, then some three people are all friends with each other. Show also that $k^2$ pairs of friends are possible with no such three.""",
 r"If no three are mutual friends, two friends have no friend in common, so their numbers of friends add up to at most $2k$. Add this over all pairs of friends and compare with the total number of friendships.",
 [r"Let $n = 2k$, let $e$ be the number of pairs of friends, and let $d(v)$ be the number of friends of person $v$. Then $\sum_v d(v) = 2e$, since each friendship is counted twice. Suppose no three people are all friends with each other.",
  r"**Two friends share no friend.** If $u$ and $v$ are friends, a common friend would make three mutual friends. So the friends of $u$ and the friends of $v$ are two separate groups among the $n$ people, giving $d(u) + d(v) \le n$.",
  r"**Add over friendships.** Summing over all $e$ pairs of friends, $\sum_{uv} \big(d(u) + d(v)\big) \le ne$. On the left, each person $v$ appears once for each of their $d(v)$ friendships, so the left side is $\sum_v d(v)^2$.",
  r"**Cauchy-Schwarz.** $\sum_v d(v)^2 \ge \dfrac{\left(\sum_v d(v)\right)^2}{n} = \dfrac{4e^2}{n}$. So $\dfrac{4e^2}{n} \le ne$, that is, $e \le \dfrac{n^2}{4} = k^2$. This contradicts $e > k^2$, so three mutual friends exist.",
  r"**$k^2$ is possible.** Split the people into two groups of $k$ and make everyone friends with everyone in the other group and nobody in their own. There are $k \cdot k = k^2$ friendships, and any three people include two from the same group, who are not friends. $\blacksquare$"],
 [(2, r"Shows that two friends have at most $n$ friends between them when there is no triangle."),
  (2, r"Turns the sum over friendships into $\sum d(v)^2$."),
  (2, r"Uses Cauchy-Schwarz (or another valid step) to reach $e \le k^2$."),
  (1, r"Gives the example with $k^2$ friendships and no triangle.")],
 check=r"A computer search over every friendship pattern among 4 and among 6 people finds at most 4 and 9 friendships without a triangle, which is $k^2$ for $k = 2, 3$.",
 trap=r"Proving the bound but skipping the example. The problem asks for both, and the example shows the bound cannot be improved.",
 note="The example alone is worth 1 point."))

P.append(proof(6, "Combinatorics: families of sets",
 r"""A club has $n \ge 1$ members. It forms several different committees (any group of members can be a committee) so that no committee is contained in another.

Prove that there are at most $\dbinom{n}{\lfloor n/2 \rfloor}$ committees, and show that this number can be reached.""",
 r"Count orderings of all $n$ members. A committee of size $a$ 'opens' an ordering if its members come first; exactly $a!\,(n-a)!$ orderings are opened by it. No ordering is opened by two committees, because the two would be nested.",
 [r"**Orderings opened by a committee.** For a committee $A$ with $a$ members, call an ordering of all $n$ members *opened by $A$* if its first $a$ people are exactly the members of $A$. There are $a!\,(n - a)!$ such orderings.",
  r"**No ordering is opened twice.** If an ordering is opened by $A$ (size $a$) and by $B$ (size $b$) with $a \le b$, then the first $a$ people form $A$ and the first $b$ form $B$, so $A \subseteq B$. This is not allowed for two different committees.",
  r"**Count.** Adding over all committees: $\sum_A |A|!\,(n - |A|)! \le n!$, that is, $$\sum_A \frac{1}{\binom{n}{|A|}} \le 1.$$",
  r"**Largest binomial coefficient.** $\binom{n}{a+1} \big/ \binom{n}{a} = \frac{n - a}{a + 1}$, which is at least 1 exactly when $a \le \frac{n-1}{2}$. So the coefficients rise and then fall, and every $\binom{n}{a} \le \binom{n}{\lfloor n/2\rfloor}$.",
  r"Hence each term in the sum is at least $1 \big/ \binom{n}{\lfloor n/2\rfloor}$, and the number of committees is at most $\binom{n}{\lfloor n/2\rfloor}$.",
  r"**Reaching it.** Take every group of exactly $\lfloor n/2 \rfloor$ members as a committee. Different groups of the same size are never contained in one another, and there are $\binom{n}{\lfloor n/2\rfloor}$ of them. $\blacksquare$"],
 [(3, r"Introduces a counting of orderings (or of maximal chains) with $a!\,(n-a)!$ for a committee of size $a$."),
  (2, r"Shows that no ordering is counted for two committees."),
  (1, r"Uses the largest binomial coefficient to finish the bound."),
  (1, r"Gives the example reaching the bound.")],
 check=r"For $n = 4$ the bound is $\binom42 = 6$: the six pairs of members work, and a computer search confirms that no 7 committees can avoid containment.",
 trap=r"Trying to show the committees must all have the same size. They need not; the counting argument handles mixed sizes at once.",
 note="The example alone is worth 1 point."))

paper = {
 "id": "egmo-mock-1", "competition": "egmo", "title": "EGMO Mock 1",
 "description": "Six original proof problems in the EGMO format: two days, 4 hours 30 minutes each, marked out of 7 per problem. Problems 1 and 4 are the most approachable, 3 and 6 the hardest.",
 "minutes": 270,
 "sessions": [{"title": "Day 1", "minutes": 270, "problems": [1, 2, 3]}, {"title": "Day 2", "minutes": 270, "problems": [4, 5, 6]}],
 "instructions": ["Two days, three problems each, 4 hours 30 minutes per day. Sit them on different days if you can.",
                  "Write full proofs on paper. Use the notes box for your outline if you like.",
                  "After the time is up, read our full solution and mark yourself against the scheme (0 to 7 per problem). Be strict: an unproved claim earns nothing.",
                  "No calculator, no books. Ruler and compass are allowed."],
 "scoring": {"mode": "rubric", "max_per_problem": 7},
 "problems": P,
}
save("content/mocks/egmo/egmo-mock-1.json", paper)
