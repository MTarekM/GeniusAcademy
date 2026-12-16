"""Genius Academy IMO Mock 1: six original proof problems over two days, with full proofs and marking schemes.

Small numerical claims inside the proofs are checked below.
"""
from fractions import Fraction as F
import math, itertools, random
from common import proof, save

# --- checks for numerical claims used in the solutions
assert [n for n in range(1, 60) if math.isqrt(n * 2**n + 1) ** 2 == n * 2**n + 1] == [2, 3]
assert all(2 ** (n - 2) > n + 1 for n in range(5, 200))
def lex(n):  # n-digit numbers with digits 1,2 divisible by 2^n
    return [int("".join(t)) for t in itertools.product("12", repeat=n) if int("".join(t)) % 2**n == 0]
assert all(len(lex(n)) == 1 for n in range(1, 15))
random.seed(1)
for _ in range(2000):
    a, b, c = (random.uniform(0.01, 10) for _ in range(3))
    lhs = sum(x**3 / (x * x + x * y + y * y) for x, y in ((a, b), (b, c), (c, a)))
    assert lhs >= (a + b + c) / 3 - 1e-12

P = []
P.append(proof(1, "Combinatorics: invariants",
 r"""Each cell of an $m\times n$ board ($m, n \ge 2$) is coloured black or white. A move chooses one whole row or one whole column and switches the colour of every cell in it.

Prove that the board can be made completely white by a sequence of moves if and only if every choice of two rows and two columns gives four cells (at the corners of a rectangle) containing an even number of black cells.""",
 r"Look for something a move cannot change (an invariant) to prove the 'only if' part. For the 'if' part, use moves to clean the first column, then show every other column has become a single colour.",
 [r"**A move keeps the parity of every rectangle.** Fix two rows and two columns. Switching a row changes exactly 2 of the four corner cells if it is one of the two rows, and none otherwise. The same holds for columns. Changing the colour of 2 cells changes the number of black cells among the four by $-2$, $0$ or $+2$, so whether that number is even never changes.",
  r"**Only if.** On an all-white board every rectangle has 0 black corners, an even number. By the invariant, a board that can be turned all white must already have an even number in every rectangle.",
  r"**If, step 1.** Suppose every rectangle has an even number of black corners. For each row whose first cell is black, switch that row. Now the whole first column is white, and (by the invariant) every rectangle still has an even number of black corners.",
  r"**If, step 2.** Take any column $j \ge 2$ and any two rows $i$ and $k$. In the rectangle on rows $i, k$ and columns $1, j$, the two cells in column 1 are white, so the cells $(i, j)$ and $(k, j)$ must have the same colour (otherwise there would be exactly one black corner). Hence every column is entirely white or entirely black.",
  r"**If, step 3.** Switch every column that is entirely black. The board is now all white. $\blacksquare$"],
 [(2, "Proves that a move does not change the parity of black cells in any 2-by-2 rectangle, and deduces the 'only if' direction."),
  (2, "Makes the first column white with row moves and notes the condition still holds."),
  (2, "Proves that every other column is then a single colour, using rectangles that include column 1."),
  (1, "Finishes by switching the black columns, with the argument complete and clearly written.")],
 check=r"On a $2\times 2$ board with one black cell the condition fails, and indeed no sequence of moves clears it: every move changes 2 cells, so the number of black cells stays odd.",
 trap=r"Proving only one direction. An 'if and only if' statement needs both, and the marking scheme gives each its own points."))

P.append(proof(2, "Number theory: factoring",
 r"Find all positive integers $n$ such that $n\cdot 2^{n} + 1$ is a perfect square.",
 r"$n\cdot 2^n = k^2 - 1 = (k-1)(k+1)$. The two factors are consecutive even numbers, so after dividing by 4 they become consecutive integers $a$ and $a+1$; one is odd and takes no factor of 2, which forces $2^{n-2}$ into a number that is at most about $n$.",
 [r"**Answer: $n = 2$ and $n = 3$.** Indeed $2\cdot 4 + 1 = 9 = 3^2$ and $3\cdot 8 + 1 = 25 = 5^2$. For $n = 1$ we get $3$, not a square. From now on let $n \ge 2$ and suppose $n\cdot 2^n + 1 = k^2$ with $k > 0$.",
  r"$k^2$ is odd, so $k = 2a + 1$ with $a \ge 1$. Then $n\cdot 2^n = k^2 - 1 = 4a(a+1)$, that is, $n\cdot 2^{n-2} = a(a+1)$.",
  r"Write $n = 2^s t$ with $t$ odd, so $a(a+1) = 2^{\,n-2+s}\,t$. The numbers $a$ and $a+1$ have no common factor and one of them is odd. The odd one has no factor 2, so the even one, call it $e$, contains all of $2^{n-2+s}$: $e \ge 2^{n-2+s} \ge 2^{n-2}$. The odd one, call it $o$, divides $t$, so $o \le t \le n$.",
  r"Since $e$ and $o$ are consecutive integers, $e \le o + 1 \le n + 1$. Together: $2^{n-2} \le n + 1$.",
  r"This fails for every $n \ge 5$: for $n = 5$, $8 > 6$; and if $2^{n-2} > n+1$ then $2^{n-1} > 2n + 2 > n + 2$, so by induction it fails for all larger $n$. Hence $n \le 4$.",
  r"Check $n = 2, 3, 4$: $9$ and $25$ are squares, $4\cdot 16 + 1 = 65$ is not. So the answer is $n = 2$ and $n = 3$. $\blacksquare$"],
 [(1, r"Rewrites the condition as $n\cdot 2^{n-2} = a(a+1)$ (or an equivalent factorisation into $(k-1)(k+1)$)."),
  (2, "Uses that $a$ and $a+1$ are coprime with one odd, to bound the even one below by $2^{n-2}$ and the odd one above by $n$."),
  (2, r"Deduces $2^{n-2} \le n+1$ and proves this forces $n \le 4$."),
  (1, "Checks the small cases correctly."),
  (1, "States the final answer $n = 2, 3$ with both verified.")],
 check=r"A computer search up to $n = 60$ finds only $n = 2$ and $n = 3$, matching the proof.",
 trap=r"Saying 'one of $a$, $a+1$ must be a power of 2'. That is false in general (the odd part of $n$ can sit in the even factor); the proof only needs the inequality.",
 note="Finding the answers n = 2, 3 by trial alone, with no proof that there are no others, is worth 1 point at most."))

P.append(proof(3, "Algebra: inequalities",
 r"""Prove that for all positive real numbers $a$, $b$, $c$,
$$\frac{a^3}{a^2+ab+b^2} + \frac{b^3}{b^2+bc+c^2} + \frac{c^3}{c^2+ca+a^2} \ \ge\ \frac{a+b+c}{3}.$$""",
 r"Each fraction is hard alone, but the 'mirror' sum with $b^3, c^3, a^3$ on top is exactly equal to it, because $a^3 - b^3 = (a-b)(a^2+ab+b^2)$. Averaging the two sums gives fractions $\frac{a^3+b^3}{a^2+ab+b^2}$, which are easy to bound.",
 [r"**Step 1: the two sums are equal.** Since $a^3 - b^3 = (a-b)(a^2 + ab + b^2)$, $$\frac{a^3 - b^3}{a^2+ab+b^2} + \frac{b^3 - c^3}{b^2+bc+c^2} + \frac{c^3-a^3}{c^2+ca+a^2} = (a-b) + (b-c) + (c-a) = 0.$$ So the left side $S$ equals $\dfrac{b^3}{a^2+ab+b^2} + \dfrac{c^3}{b^2+bc+c^2} + \dfrac{a^3}{c^2+ca+a^2}$.",
  r"**Step 2: average them.** Adding the two expressions for $S$ and halving: $$S = \frac12\left(\frac{a^3+b^3}{a^2+ab+b^2} + \frac{b^3+c^3}{b^2+bc+c^2} + \frac{c^3+a^3}{c^2+ca+a^2}\right).$$",
  r"**Step 3: a two-variable bound.** We claim $\dfrac{x^3+y^3}{x^2+xy+y^2} \ge \dfrac{x+y}{3}$ for $x, y > 0$. Since $x^3 + y^3 = (x+y)(x^2 - xy + y^2)$, this is $3(x^2 - xy + y^2) \ge x^2 + xy + y^2$, that is, $2(x-y)^2 \ge 0$. True.",
  r"**Step 4: add up.** $S \ge \frac12\left(\frac{a+b}{3} + \frac{b+c}{3} + \frac{c+a}{3}\right) = \frac{a+b+c}{3}$, with equality exactly when $a = b = c$. $\blacksquare$"],
 [(3, "Shows the sum equals the same sum with numerators $b^3, c^3, a^3$ (or another valid reduction to a two-variable inequality)."),
  (3, r"Proves the two-variable bound, for example $(x^3+y^3)/(x^2+xy+y^2) \ge (x+y)/3$ or the tangent-line bound $x^3/(x^2+xy+y^2) \ge (2x-y)/3$."),
  (1, "Adds the bounds correctly to finish.")],
 check=r"$a = b = c = 1$: each fraction is $\tfrac13$, so both sides equal 1. Equality holds, which tells you any bound you use must be tight when the variables are equal.",
 trap=r"Using AM-GM on each fraction separately: $\frac{a^3}{a^2+ab+b^2}$ alone can be much smaller than $\frac a3$ (take $b$ huge), so a term-by-term bound in $a$ only cannot work.",
 note=r"Another full-mark route: prove $\dfrac{a^3}{a^2+ab+b^2} \ge \dfrac{2a-b}{3}$, which reduces to $(a+b)(a-b)^2 \ge 0$, and add the three copies."))

P.append(proof(4, "Geometry: angle chasing",
 r"""Let $ABC$ be a triangle with incentre $I$ and let $J$ be the centre of the excircle opposite $A$ (the circle tangent to side $BC$ and to the extensions of $AB$ and $AC$). The line $AI$ meets the circumcircle of $ABC$ again at $M$.

Prove that $MB = MC = MI = MJ$.""",
 r"$M$ is the midpoint of the arc $BC$. Chase angles to show triangle $MBI$ is isosceles. Then use that the internal and external bisectors at $B$ are perpendicular, so $B$ lies on the circle with diameter $IJ$.",
 [r"Write $\alpha, \beta, \gamma$ for half of the angles $A, B, C$. The point $J$ lies on line $AI$, because the excentre also lies on the bisector of angle $A$.",
  r"**$MB = MC$.** Since $AM$ bisects angle $A$, the inscribed angles $\angle BAM$ and $\angle MAC$ are equal, so the chords $MB$ and $MC$ are equal.",
  r"**$MB = MI$.** $M$ is on the arc $BC$ not containing $A$, so $M$ and $A$ are on opposite sides of $BC$, while $I$ is inside the triangle. Hence $\angle MBI = \angle MBC + \angle CBI$. The inscribed angles on chord $MC$ give $\angle MBC = \angle MAC = \alpha$, and $\angle CBI = \beta$. So $\angle MBI = \alpha + \beta$.",
  r"$\angle MIB$ is the exterior angle at $I$ of triangle $ABI$, so $\angle MIB = \angle IAB + \angle IBA = \alpha + \beta$. Triangle $MBI$ has two equal angles, so $MB = MI$.",
  r"**$MI = MJ$.** $BI$ and $BJ$ bisect the interior and exterior angles at $B$, which add up to $180^\circ$, so $\angle IBJ = 90^\circ$. Let $N$ be the midpoint of $IJ$; in the right triangle $IBJ$ the midpoint of the hypotenuse is equally far from all three vertices, so $NB = NI = NJ$.",
  r"Both $M$ and $N$ lie on line $IJ$ and are equally far from $B$ and $I$, so both lie on the perpendicular bisector of $BI$. That bisector meets line $IJ$ in only one point, because $IJ$ is not perpendicular to $BI$ ($\angle AIB = 90^\circ + \gamma \ne 90^\circ$). So $M = N$, and $MJ = MI$. $\blacksquare$"],
 [(1, "Proves $MB = MC$."),
  (2, "Computes $\\angle MBI = \\alpha + \\beta$ with the configuration justified."),
  (2, "Computes $\\angle MIB = \\alpha + \\beta$ and concludes $MB = MI$."),
  (2, "Proves $MJ = MI$, for example via the right angle $IBJ$ and the midpoint of $IJ$.")],
 check=r"In an equilateral triangle, $M$ is the reflection of the centre $O$ in $BC$, $MB = R$, and $MI = R$ as well (since $I = O$ and $OM = R$). ✓",
 trap=r"Assuming $M$ lies between $I$ and $J$ without proof. The argument above avoids needing it.",
 note="A correct diagram alone earns nothing; each equality needs its own justification."))

P.append(proof(5, "Algebra: functional equations",
 r"""Find all functions $f:\mathbb{Q}\to\mathbb{Q}$ such that
$$f(x+y) + f(x-y) = 2f(x) + 2f(y)\quad\text{for all rational } x, y.$$""",
 r"Try $f(x) = cx^2$: it works because $(x+y)^2 + (x-y)^2 = 2x^2 + 2y^2$. To prove nothing else works, find $f(nx)$ for whole numbers $n$ by induction, then pass to fractions.",
 [r"**Answer: $f(x) = cx^2$ for a rational constant $c$.** These work: $c(x+y)^2 + c(x-y)^2 = c(2x^2 + 2y^2) = 2f(x) + 2f(y)$.",
  r"**$f(0) = 0$.** Put $x = y = 0$: $2f(0) = 4f(0)$, so $f(0) = 0$.",
  r"**$f$ is even.** Put $x = 0$: $f(y) + f(-y) = 2f(0) + 2f(y) = 2f(y)$, so $f(-y) = f(y)$.",
  r"**$f(nx) = n^2 f(x)$ for every integer $n \ge 0$.** True for $n = 0, 1$. Put $(x, y) \to (nx, x)$: $f((n+1)x) + f((n-1)x) = 2f(nx) + 2f(x)$. If the claim holds for $n - 1$ and $n$, then $f((n+1)x) = 2n^2 f(x) + 2f(x) - (n-1)^2 f(x) = (n+1)^2 f(x)$. By induction it holds for all $n \ge 0$, and by evenness for negative $n$ too.",
  r"**Fractions.** Let $c = f(1)$. For $x = p/q$ with integers $p$ and $q > 0$: $q^2 f(p/q) = f(q\cdot \tfrac pq) = f(p) = p^2 f(1)$, so $f(p/q) = c\,(p/q)^2$.",
  r"So every solution is $f(x) = cx^2$, and all of these work. $\blacksquare$"],
 [(1, "Finds $f(0) = 0$ and that $f$ is even."),
  (3, "Proves $f(nx) = n^2 f(x)$ for all integers $n$, with a correct induction."),
  (2, "Extends to all rationals, $f(p/q) = (p/q)^2 f(1)$."),
  (1, "Verifies that every $f(x) = cx^2$ satisfies the equation.")],
 check=r"$c = 1$, $x = 3$, $y = 1$: $16 + 4 = 20 = 2\cdot 9 + 2\cdot 1$. ✓",
 trap=r"Claiming $f(x) = cx^2$ on all reals without extra conditions. The domain here is $\mathbb{Q}$ on purpose: over $\mathbb{R}$ there are wild solutions unless $f$ is, say, continuous.",
 note="Guessing the answer without proof is worth 0 points; verifying it is worth 1."))

P.append(proof(6, "Number theory: 2-adic construction",
 r"Prove that for every positive integer $n$ there is **exactly one** $n$-digit number, all of whose digits are $1$ or $2$, that is divisible by $2^n$.",
 r"Build the number one digit at a time from the right (existence), and for uniqueness look at the lowest place where two such numbers differ: the difference has exactly that many factors of 2.",
 [r"**Existence, by induction.** For $n = 1$ the number $2$ works. Suppose $N$ has $k$ digits, all 1 or 2, and $2^k \mid N$; write $N = 2^k m$.",
  r"Put a digit $d \in \{1, 2\}$ in front: $d\cdot 10^k + N = 2^k\,(d\cdot 5^k + m)$. Since $5^k$ is odd, $d\cdot 5^k + m$ is even when $d$ and $m$ have the same parity. Choose $d = 1$ if $m$ is odd and $d = 2$ if $m$ is even. Then $2^{k+1}$ divides the new $(k+1)$-digit number, which completes the induction.",
  r"**Uniqueness.** Suppose $A \ne B$ are two such $n$-digit numbers. Then $A - B = \sum_{i=0}^{n-1} e_i 10^i$ with every $e_i \in \{-1, 0, 1\}$, not all zero.",
  r"Let $j$ be the smallest index with $e_j \ne 0$; note $j \le n - 1$. Then $A - B = 10^j(e_j + 10t)$ for some integer $t$, and $e_j + 10t$ is odd because $e_j = \pm 1$. So the highest power of 2 dividing $A - B$ is $2^j$, with $j < n$.",
  r"But $2^n$ divides both $A$ and $B$, hence $A - B$. Contradiction. So there is exactly one such number. $\blacksquare$"],
 [(1, "Handles the base case and sets up an induction."),
  (3, "Shows how to choose the new leading digit so that divisibility by the next power of 2 holds."),
  (3, "Proves uniqueness, for example by the lowest differing digit giving exactly $2^j$ with $j < n$.")],
 check=r"$n = 1, 2, 3, 4$: the numbers are $2, 12, 112, 2112$, and $2112 = 16\cdot 132$. A computer check up to $n = 14$ finds exactly one for each $n$.",
 trap=r"Proving existence only. The word 'exactly' asks for uniqueness too, and it carries 3 of the 7 points."))

paper = {
 "id": "imo-mock-1", "competition": "imo", "title": "IMO Mock 1",
 "description": "Six original proof problems over two days, 4 hours 30 minutes each, marked out of 7 per problem. Mock 1 is set at entry level, about the difficulty of a strong national olympiad: problems 1 and 4 are the most approachable.",
 "minutes": 270,
 "sessions": [{"title": "Day 1", "minutes": 270, "problems": [1, 2, 3]}, {"title": "Day 2", "minutes": 270, "problems": [4, 5, 6]}],
 "instructions": ["Two days, three problems each, 4 hours 30 minutes per day. Sit them on different days if you can.",
                  "Write full proofs on paper. Use the notes box for your outline if you like.",
                  "After the time is up, read our full solution and mark yourself against the scheme (0 to 7 per problem). Be strict: an unproved claim earns nothing.",
                  "No calculator, no books. Ruler, compass and protractor are allowed."],
 "scoring": {"mode": "rubric", "max_per_problem": 7},
 "problems": P,
}
save("content/mocks/imo/imo-mock-1.json", paper)
