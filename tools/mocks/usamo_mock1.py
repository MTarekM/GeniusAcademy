"""Genius Academy USAMO Mock 1: six original proof problems over two days, with full proofs and marking schemes.

Problems are our own or rewritten 'twins' of classic ideas, never copied text.
Every claim a computer can test is checked below, so a wrong statement fails the build.
"""
import itertools, math, random
from common import proof, save

random.seed(7)

# P1: only n = 1 divides 5^n - 4^n
assert [n for n in range(1, 3001) if (pow(5, n, n) - pow(4, n, n)) % n == 0] == [1]

# P2: the claimed solutions satisfy f(3a) + 3f(b) = f(f(a+b)), and nearby linear maps do not
def ok2(f, R=range(-12, 13)):
    return all(f(3 * a) + 3 * f(b) == f(f(a + b)) for a in R for b in R)
assert ok2(lambda x: 0) and all(ok2(lambda x, c=c: 3 * x + c) for c in range(-5, 6))
assert not any(ok2(lambda x, k=k, c=c: k * x + c) for k in range(-4, 6) for c in range(-4, 5) if (k, c) != (0, 0) and k != 3)

# P3: Erdos-Szekeres with m, n; and the block construction of length mn fails both
def lis(s): return max(len(t) for r in range(1, len(s) + 1) for t in itertools.combinations(s, r) if list(t) == sorted(t))
def lds(s): return lis([-x for x in s])
for m, n in [(1, 1), (1, 3), (2, 2), (2, 3), (3, 2)]:
    assert all(lis(s) >= m + 1 or lds(s) >= n + 1 for s in itertools.permutations(range(m * n + 1)))
    block = [i * n - j for i in range(1, m + 1) for j in range(n)]
    assert len(block) == m * n and lis(block) == m and lds(block) == n

# P4: AH = 2 OM and the reflection of H in M lies on the circumcircle (random acute triangles)
def circ(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax*ax + ay*ay) * (by - cy) + (bx*bx + by*by) * (cy - ay) + (cx*cx + cy*cy) * (ay - by)) / d
    uy = ((ax*ax + ay*ay) * (cx - bx) + (bx*bx + by*by) * (ax - cx) + (cx*cx + cy*cy) * (bx - ax)) / d
    return ux, uy
done = 0
while done < 500:
    A, B, C = [(random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(3)]
    def ang_ok(P, Q, R): return (Q[0]-P[0])*(R[0]-P[0]) + (Q[1]-P[1])*(R[1]-P[1]) > 0.05
    if not (ang_ok(A, B, C) and ang_ok(B, C, A) and ang_ok(C, A, B)): continue
    O = circ(A, B, C); H = (A[0] + B[0] + C[0] - 2 * O[0], A[1] + B[1] + C[1] - 2 * O[1])
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    assert abs(math.dist(A, H) - 2 * math.dist(O, M)) < 1e-7
    Hr = (2 * M[0] - H[0], 2 * M[1] - H[1])
    assert abs(math.dist(O, Hr) - math.dist(O, A)) < 1e-7
    done += 1

# P5: sum 1/(a^3(2b+c)) >= 1 when abc = 1, equality at a = b = c = 1
def s5(a, b, c): return 1/(a**3*(2*b + c)) + 1/(b**3*(2*c + a)) + 1/(c**3*(2*a + b))
assert abs(s5(1, 1, 1) - 1) < 1e-12
for _ in range(20000):
    a, b = math.exp(random.uniform(-2, 2)), math.exp(random.uniform(-2, 2)); c = 1 / (a * b)
    assert s5(a, b, c) >= 1 - 1e-12

# P6: champions in tournaments (all tournaments with 2 to 6 players)
for n in range(2, 7):
    pairs = list(itertools.combinations(range(n), 2))
    for bits in range(1 << len(pairs)):
        beat = [[False] * n for _ in range(n)]
        for k, (i, j) in enumerate(pairs):
            if bits >> k & 1: beat[i][j] = True
            else: beat[j][i] = True
        champ = [all(q == p or beat[p][q] or any(beat[p][r] and beat[r][q] for r in range(n)) for q in range(n)) for p in range(n)]
        wins = [sum(r) for r in beat]
        assert all(champ[p] for p in range(n) if wins[p] == max(wins))
        assert sum(champ) != 2
        for x in range(n):
            if any(beat[y][x] for y in range(n)): assert any(beat[y][x] and champ[y] for y in range(n))

P = []
P.append(proof(1, "Number theory: orders",
 r"Find all positive integers $n$ such that $n$ divides $5^n - 4^n$.",
 r"Look at the smallest prime $p$ dividing $n$. Then $5^n \equiv 4^n \pmod p$, so the number $a = 5\cdot 4^{-1}$ modulo $p$ satisfies $a^n \equiv 1$. Fermat also gives $a^{p-1} \equiv 1$, and $n$ and $p-1$ share no prime factor because $p$ is the smallest prime of $n$.",
 [r"**Answer: only $n = 1$.** Clearly $n = 1$ works. Suppose $n > 1$ works and let $p$ be the smallest prime dividing $n$.",
  r"$p \ne 2$: the number $5^n - 4^n$ is odd. $p \ne 5$: modulo 5 the number is $-4^n$, which is not divisible by 5. So $p$ divides neither 4 nor 5.",
  r"Let $a \equiv 5\cdot 4^{-1} \pmod p$, which exists because $p \nmid 4$. From $p \mid 5^n - 4^n$ we get $a^n \equiv 1 \pmod p$. By Fermat's little theorem $a^{p-1} \equiv 1 \pmod p$, since $p \nmid a$.",
  r"Let $d$ be the order of $a$ modulo $p$ (the least $d \ge 1$ with $a^d \equiv 1$). Then $d$ divides both $n$ and $p - 1$.",
  r"Every prime factor of $p-1$ is smaller than $p$, and $n$ has no prime factor smaller than $p$. So $\gcd(n, p-1) = 1$, hence $d = 1$ and $a \equiv 1 \pmod p$.",
  r"Then $5 \equiv 4 \pmod p$, so $p \mid 1$, which is impossible. Therefore no $n > 1$ works, and the answer is $n = 1$. $\blacksquare$"],
 [(1, r"Rules out $p = 2$ and $p = 5$ (or otherwise justifies that $4$ is invertible modulo $p$)."),
  (2, r"Introduces $a = 5\cdot 4^{-1}$ (or works with orders directly) and gets $a^n \equiv a^{p-1} \equiv 1 \pmod p$."),
  (3, r"Uses the minimality of $p$ to show $\gcd(n, p-1) = 1$ and deduces that the order is 1."),
  (1, r"Reaches the contradiction $p \mid 1$ and states the answer $n = 1$.")],
 check=r"A computer search up to $n = 3000$ finds only $n = 1$.",
 trap=r"Taking any prime $p$ of $n$ instead of the smallest. For a larger prime, $n$ and $p-1$ can share factors and the order argument breaks.",
 note="The answer n = 1 with no proof that nothing else works is worth 0 points."))

P.append(proof(2, "Algebra: functional equations",
 r"Find all functions $f\colon \mathbb{Z} \to \mathbb{Z}$ such that $$f(3a) + 3f(b) = f\big(f(a+b)\big)$$ for all integers $a$ and $b$.",
 r"The right side depends only on $a + b$. So compare two choices of $(a, b)$ with the same sum: this turns the equation into one with no $f(f(\cdot))$ at all, and that one says $f$ is linear.",
 [r"**Answer: $f(x) = 0$ for all $x$, and $f(x) = 3x + c$ for any integer constant $c$.**",
  r"Put $a = 0$: $f(0) + 3f(b) = f(f(b))$ for every $b$. Replacing $b$ by $a + b$: $f(f(a+b)) = f(0) + 3f(a+b)$. So the equation becomes $f(3a) + 3f(b) = f(0) + 3f(a+b)$.",
  r"Put $b = 0$ in this: $f(3a) + 3f(0) = f(0) + 3f(a)$, so $f(3a) = 3f(a) - 2f(0)$. Substituting back: $3f(a) - 2f(0) + 3f(b) = f(0) + 3f(a+b)$, that is, $f(a) + f(b) = f(a+b) + f(0)$.",
  r"Let $g(x) = f(x) - f(0)$. Then $g(a + b) = g(a) + g(b)$ for all integers, and induction gives $g(x) = kx$ with $k = g(1)$ (first for $x \ge 0$, then $g(-x) = -g(x)$ from $g(0) = 0$). So $f(x) = kx + c$ with $c = f(0)$.",
  r"Put this into $f(f(b)) = f(0) + 3f(b)$: $k(kb + c) + c = c + 3kb + 3c$ for all $b$. Comparing the coefficient of $b$: $k^2 = 3k$; comparing constants: $kc = 3c$.",
  r"If $k = 0$ then $c = 0$, giving $f \equiv 0$. If $k = 3$ then $c$ is free, giving $f(x) = 3x + c$.",
  r"**Check.** For $f(x) = 3x + c$: the left side is $9a + c + 9b + 3c = 9(a+b) + 4c$ and the right side is $3\big(3(a+b) + c\big) + c = 9(a+b) + 4c$. For $f \equiv 0$ both sides are 0. $\blacksquare$"],
 [(2, r"Derives $f(3a) + 3f(b) = f(0) + 3f(a+b)$ (or an equivalent equation without $f(f(\cdot))$)."),
  (2, r"Reaches $f(a) + f(b) = f(a+b) + f(0)$ and concludes $f$ is linear on the integers, with the induction step justified."),
  (2, r"Finds the conditions $k^2 = 3k$ and $kc = 3c$ and solves them."),
  (1, r"Checks that both families really satisfy the equation.")],
 check=r"A computer test on all $a, b$ from $-12$ to $12$ confirms both families and rejects every other linear map $kx + c$ with small $k$ and $c$.",
 trap=r"Forgetting the check at the end, or losing the zero function: $kc = 3c$ with $k = 0$ forces $c = 0$, but $f \equiv 0$ is still a solution.",
 note="Stating the answer with no proof that there are no other solutions is worth 1 point at most."))

P.append(proof(3, "Combinatorics: pigeonhole on labels",
 r"""Let $m$ and $n$ be positive integers.

(a) Prove that every sequence of $mn + 1$ distinct real numbers contains an increasing subsequence of $m + 1$ terms or a decreasing subsequence of $n + 1$ terms.

(b) Show that (a) can fail for a sequence of $mn$ distinct real numbers.""",
 r"Give each term a label: the length of the longest increasing subsequence that ends at that term. If no label reaches $m+1$, there are only $m$ possible labels, so some label is shared by $n+1$ terms, and terms with equal labels must decrease.",
 [r"**(a) Labels.** Write the sequence as $x_1, x_2, \dots, x_{mn+1}$. For each $i$ let $L_i$ be the length of the longest increasing subsequence ending at $x_i$. If some $L_i \ge m + 1$ we are done, so assume $1 \le L_i \le m$ for all $i$.",
  r"**Equal labels mean decreasing.** Take $i < j$. If $x_i < x_j$, then any increasing subsequence ending at $x_i$ can be extended by $x_j$, so $L_j \ge L_i + 1$. Hence if $L_i = L_j$ then $x_i > x_j$ (the numbers are distinct).",
  r"**Pigeonhole.** There are $mn + 1$ terms and only $m$ possible labels. If each label were used at most $n$ times there would be at most $mn$ terms, so some label is used by at least $n+1$ terms.",
  r"Those $n + 1$ terms, taken in their order in the sequence, all have the same label, so by the previous step each is larger than the next: they form a decreasing subsequence of $n + 1$ terms.",
  r"**(b) A sequence of $mn$ terms where (a) fails.** Write $m$ blocks, each block a decreasing run of $n$ numbers, with every block above the one before: $$n, n-1, \dots, 1,\ \ 2n, 2n-1, \dots, n+1,\ \ \dots,\ \ mn, mn-1, \dots, (m-1)n + 1.$$",
  r"An increasing subsequence takes at most one term from each block (inside a block the numbers fall), so it has at most $m$ terms. A decreasing subsequence stays inside one block (any later block is entirely larger), so it has at most $n$ terms. $\blacksquare$"],
 [(1, r"Defines a useful label, such as the longest increasing subsequence ending at each term (or starting at it)."),
  (2, r"Proves that two terms with the same label form a decreasing pair."),
  (2, r"Applies the pigeonhole principle correctly to get $n + 1$ terms with the same label, and concludes (a)."),
  (2, r"Gives a correct sequence of $mn$ terms for (b) and proves it has neither kind of long subsequence.")],
 check=r"For $m = n = 2$: every arrangement of 5 numbers has an increasing or decreasing run of 3 (checked by computer on all 120), while $2, 1, 4, 3$ has neither.",
 trap=r"In (b), giving an example without proving both bounds. 'It looks like it works' earns nothing; the two short block arguments are the proof."))

P.append(proof(4, "Geometry: orthocentre and circumcentre",
 r"""Let $ABC$ be an acute triangle with circumcentre $O$ and orthocentre $H$, and let $M$ be the midpoint of $BC$.

Prove that the reflection of $H$ in $M$ lies on the circumcircle of $ABC$, and that $AH = 2\cdot OM$.""",
 r"Let $A'$ be the point of the circumcircle opposite $A$. Both $BH$ and $A'C$ are perpendicular to $AC$, and both $CH$ and $A'B$ are perpendicular to $AB$, so $BHCA'$ is a parallelogram. Its diagonals bisect each other at $M$.",
 [r"Let $A'$ be the point diametrically opposite $A$ on the circumcircle, so $O$ is the midpoint of $AA'$. Because the triangle is acute, $A'$ differs from $B$ and $C$.",
  r"**Parallel sides.** $BH \perp AC$ because $BH$ lies along an altitude. $A'C \perp AC$ because $\angle ACA'$ stands on the diameter $AA'$, so it is a right angle (Thales). Hence $BH \parallel A'C$. In the same way $CH \perp AB$ and $A'B \perp AB$, so $CH \parallel A'B$.",
  r"**Parallelogram.** Both pairs of opposite sides of $BHCA'$ are parallel, so $BHCA'$ is a parallelogram. Its diagonals $BC$ and $HA'$ bisect each other, so the midpoint $M$ of $BC$ is also the midpoint of $HA'$.",
  r"**First claim.** Therefore the reflection of $H$ in $M$ is $A'$, which lies on the circumcircle.",
  r"**Second claim.** In triangle $AHA'$, $O$ is the midpoint of $AA'$ and $M$ is the midpoint of $HA'$. By the midline theorem, $OM \parallel AH$ and $OM = \tfrac12 AH$, that is, $AH = 2\cdot OM$. $\blacksquare$"],
 [(1, r"Introduces the antipode $A'$ of $A$ (or another point that leads to a correct proof)."),
  (2, r"Proves $BH \parallel A'C$ and $CH \parallel A'B$, with the right angle at $C$ and $B$ justified."),
  (2, r"Deduces that $BHCA'$ is a parallelogram and that $M$ is the midpoint of $HA'$, giving the first claim."),
  (2, r"Uses the midline in triangle $AHA'$ to prove $AH = 2\cdot OM$.")],
 check=r"In an equilateral triangle $H = O$, so $AH = AO = R$ and $OM = R/2$, matching $AH = 2\cdot OM$. A computer test on 500 random acute triangles agrees with both claims.",
 trap=r"Asserting that $BHCA'$ is a parallelogram because 'it looks like one'. Each pair of parallel sides needs its own reason: one altitude and one right angle in a semicircle.",
 note="A correct proof by coordinates or vectors (for example with O at the origin and H = A + B + C) earns full marks."))

P.append(proof(5, "Algebra: inequalities",
 r"Let $a$, $b$, $c$ be positive real numbers with $abc = 1$. Prove that $$\frac{1}{a^3(2b+c)} + \frac{1}{b^3(2c+a)} + \frac{1}{c^3(2a+b)} \ \ge\ 1.$$",
 r"Substitute $x = 1/a$, $y = 1/b$, $z = 1/c$ (so $xyz = 1$). Each term becomes a square over a linear expression, which is exactly the shape for the Cauchy-Schwarz inequality in Engel form.",
 [r"**Substitution.** Let $x = 1/a$, $y = 1/b$, $z = 1/c$; these are positive and $xyz = 1$. The first term is $$\frac{x^3}{2/y + 1/z} = \frac{x^3 yz}{2z + y} = \frac{x^2 \cdot xyz}{y + 2z} = \frac{x^2}{y + 2z}.$$ In the same way the other terms are $\dfrac{y^2}{z + 2x}$ and $\dfrac{z^2}{x + 2y}$.",
  r"**Engel form of Cauchy-Schwarz.** For positive $D_1, D_2, D_3$: $\dfrac{x^2}{D_1} + \dfrac{y^2}{D_2} + \dfrac{z^2}{D_3} \ge \dfrac{(x+y+z)^2}{D_1 + D_2 + D_3}$. (It follows from Cauchy-Schwarz applied to the vectors $(x/\sqrt{D_i})$ and $(\sqrt{D_i})$.)",
  r"Here $D_1 + D_2 + D_3 = (y + 2z) + (z + 2x) + (x + 2y) = 3(x + y + z)$, so the sum is at least $\dfrac{(x+y+z)^2}{3(x+y+z)} = \dfrac{x + y + z}{3}$.",
  r"**AM-GM.** $\dfrac{x+y+z}{3} \ge \sqrt[3]{xyz} = 1$. Combining, the sum is at least 1. Equality needs $x = y = z = 1$, that is, $a = b = c = 1$, where each term is $\tfrac13$. $\blacksquare$"],
 [(2, r"Makes the substitution and simplifies each term to $\dfrac{x^2}{y+2z}$ (or an equivalent form), using $xyz = 1$ correctly."),
  (3, r"Applies Cauchy-Schwarz (or another valid method) to reach $\dfrac{x+y+z}{3}$, with the sum of denominators computed."),
  (2, r"Finishes with AM-GM and $xyz = 1$.")],
 check=r"At $a = b = c = 1$ each term is $1/3$ and the sum is exactly 1. A computer test on 20,000 random triples with $abc = 1$ never finds a sum below 1.",
 trap=r"Using $abc = 1$ in the wrong place: after the substitution the useful fact is $xyz = 1$, which turns $x^3 yz$ into $x^2$. Missing it leaves a messy fraction that resists every standard inequality.",
 note="Checking a few numerical cases proves nothing and earns 0 points."))

P.append(proof(6, "Combinatorics: tournaments",
 r"""In a tournament, each pair of $n \ge 2$ players plays exactly one game and there are no draws. Call a player $P$ a *champion* if for every other player $Q$, either $P$ beat $Q$, or $P$ beat some player who beat $Q$.

(a) Prove that a player with the most wins is a champion.

(b) Prove that if a player $X$ lost at least one game, then some player who beat $X$ is a champion.

(c) Prove that a tournament never has exactly two champions.""",
 r"(a) is a counting argument: a player out of reach of the top player would have beaten everyone that player beat, and the top player too. (b) applies (a) inside the group of players who beat $X$. (c) uses (b) on the stronger of two champions.",
 [r"**(a)** Let $P$ have the most wins, say $w$. Suppose some $Q \ne P$ is out of reach: $P$ did not beat $Q$, and no player beaten by $P$ beat $Q$. Then $Q$ beat $P$, and $Q$ also beat each of the $w$ players that $P$ beat. So $Q$ has at least $w + 1$ wins, more than $P$. This contradicts the choice of $P$, so $P$ is a champion.",
  r"**(b)** Let $S$ be the set of players who beat $X$; it is not empty. Inside the smaller tournament played among the players of $S$, choose $K$ with the most wins among them. By (a) (or trivially if $S$ has one player), every other player of $S$ is beaten by $K$ or by someone $K$ beat.",
  r"We check that $K$ is a champion of the whole tournament. Players in $S$ are covered by the previous step. $X$ itself was beaten by $K$, since $K \in S$. Any other player $Q$ is not in $S$, so $Q$ did not beat $X$: $X$ beat $Q$. Then $K$ beat $X$ and $X$ beat $Q$. So $K$ is a champion, and $K$ beat $X$.",
  r"**(c)** Suppose there are exactly two champions $K_1$ and $K_2$, and say $K_1$ beat $K_2$.",
  r"If $K_1$ lost some game, (b) gives a champion who beat $K_1$. That champion is not $K_1$, and it is not $K_2$ because $K_2$ lost to $K_1$. So there would be a third champion, a contradiction. Hence $K_1$ won every game.",
  r"But then $K_2$ is not a champion: $K_2$ did not beat $K_1$, and nobody beat $K_1$, so no player beaten by $K_2$ beat $K_1$. This contradiction shows there are never exactly two champions. $\blacksquare$"],
 [(2, r"Proves (a): a player out of reach of the top player would have more wins."),
  (3, r"Proves (b): takes a champion of the players who beat $X$ and checks the three kinds of player ($S$, $X$, the rest)."),
  (2, r"Proves (c): uses (b) to show the stronger champion won every game, then that the other cannot be a champion.")],
 check=r"A computer check of every tournament with 2 to 6 players (over 32,000 of them) confirms all three parts. With 3 players in a cycle, all three are champions; with one player beating both others, only that player is.",
 trap=r"In (b), forgetting the players outside $S$. They are the reason to start from the players who beat $X$: each of them lost to $X$, which gives the two-step route through $X$."))

paper = {
 "id": "usamo-mock-1", "competition": "usamo", "title": "USAMO Mock 1",
 "description": "Six original proof problems in the USAMO and USAJMO format: two days, 4 hours 30 minutes each, marked out of 7 per problem. Mock 1 is set at entry level for these contests: problems 1 and 4 are the most approachable, 3 and 6 the hardest.",
 "minutes": 270,
 "sessions": [{"title": "Day 1", "minutes": 270, "problems": [1, 2, 3]}, {"title": "Day 2", "minutes": 270, "problems": [4, 5, 6]}],
 "instructions": ["Two days, three problems each, 4 hours 30 minutes per day. Sit them on different days if you can.",
                  "Write full proofs on paper. Use the notes box for your outline if you like.",
                  "After the time is up, read our full solution and mark yourself against the scheme (0 to 7 per problem). Be strict: an unproved claim earns nothing.",
                  "No calculator, no books. Ruler and compass are allowed."],
 "scoring": {"mode": "rubric", "max_per_problem": 7},
 "problems": P,
}
save("content/mocks/usamo/usamo-mock-1.json", paper)
