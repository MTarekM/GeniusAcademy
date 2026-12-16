"""Genius Academy AIME Mock 1: 15 original problems, integer answers 000 to 999, answers checked."""
import itertools, math
from fractions import Fraction as F
from math import lcm, comb
from common import integer, save, isprime

P = []

def solve_xy():
    # x + y = 10, x^3 + y^3 = 400  ->  xy = 20
    xy = F(10**3 - 400, 3 * 10)
    assert 100 - 4 * xy > 0  # real x, y
    return int(10**2 - 2 * xy)

P.append(integer(1, "Algebra: symmetric sums",
 r"Real numbers $x$ and $y$ satisfy $x + y = 10$ and $x^3 + y^3 = 400$. Find $x^2 + y^2$.", solve_xy(),
 r"Express everything with $s = x+y$ and $p = xy$: $x^3+y^3 = s^3 - 3ps$ and $x^2+y^2 = s^2 - 2p$.",
 [r"$x^3 + y^3 = (x+y)^3 - 3xy(x+y)$, so $400 = 1000 - 30xy$ and $xy = 20$.",
  r"$x^2 + y^2 = (x+y)^2 - 2xy = 100 - 40 = 60$."],
 r"$x, y = 5 \pm \sqrt5$ are real (the discriminant $100 - 80$ is positive), and $(5+\sqrt5)^2 + (5-\sqrt5)^2 = 2(25 + 5) = 60$. ✓",
 r"Trying to solve for $x$ and $y$ first. You never need them."))

P.append(integer(2, "Counting: multiples",
 r"How many positive integers less than $1000$ are divisible by $7$ but not by $11$?",
 sum(1 for k in range(1, 1000) if k % 7 == 0 and k % 11), r"Count multiples of 7, then remove those that are also multiples of 11, that is, multiples of 77.",
 [r"Multiples of 7 below 1000: $\lfloor 999/7 \rfloor = 142$.", r"Multiples of 77 below 1000: $\lfloor 999/77\rfloor = 12$ (since $77\cdot 12 = 924$, $77 \cdot 13 = 1001$).",
  r"$142 - 12 = 130$."],
 r"$7\cdot 142 = 994 < 1000 < 7\cdot 143 = 1001$. ✓", r"Using 1000 itself: 'less than 1000' stops at 999 (here it happens not to matter, but it often does)."))

def ndiv(n): return sum(1 for d in range(1, n + 1) if n % d == 0)

P.append(integer(3, "Number theory: divisors",
 r"How many positive divisors of $20^6$ are not divisors of $20^5$?",
 sum(1 for a in range(13) for b in range(7) if not (a <= 10 and b <= 5)),
 r"Divisors are described by exponents: $20^6 = 2^{12}5^6$ and $20^5 = 2^{10}5^5$.",
 [r"Divisors of $20^6$: $2^a 5^b$ with $0\le a\le 12$, $0\le b \le 6$: $13\cdot 7 = 91$.",
  r"Every divisor of $20^5$ ($0\le a\le 10$, $0\le b\le 5$) also divides $20^6$: there are $11\cdot 6 = 66$ of them.", r"$91 - 66 = 25$."],
 r"Count directly: $a \in \{11,12\}$ gives $2\cdot 7 = 14$; $a \le 10$ and $b = 6$ gives $11$. Total $25$. ✓",
 r"Writing $20^6 = 2^6 5^6$. Remember $20 = 2^2 \cdot 5$."))

def zeros(n):
    z, p = 0, 5
    while p <= n: z += n // p; p *= 5
    return z

P.append(integer(4, "Number theory: factorials",
 r"How many zeros are at the end of the number $2026!$ (the product $1\cdot 2\cdot 3\cdots 2026$)?", zeros(2026),
 r"Each final zero needs a factor $10 = 2\cdot 5$. There are far more 2s than 5s, so count the 5s (Legendre's formula).",
 [r"Multiples of 5: $\lfloor 2026/5\rfloor = 405$.", r"Multiples of 25 give one extra 5 each: $\lfloor 2026/25\rfloor = 81$.",
  r"Multiples of 125: $16$. Multiples of 625: $3$. Multiples of 3125: $0$.", r"Total: $405 + 81 + 16 + 3 = 505$."],
 r"Roughly $n/4 = 506.5$ is the usual estimate for the number of 5s, and 505 is just below it. ✓",
 r"Stopping at $\lfloor 2026/5 \rfloor$ and missing the extra 5s inside 25, 125 and 625."))

pairs = [(m, n) for m in range(1, 100) for n in range(1, 100) if m * n == 2 * (m + n) + 10]
P.append(integer(5, "Number theory: factoring trick",
 r"Find the sum of $mn$ over all ordered pairs $(m, n)$ of positive integers that satisfy $mn = 2(m+n) + 10$.",
 sum(m * n for m, n in pairs),
 r"Move everything to one side and complete the rectangle: $mn - 2m - 2n + 4 = (m-2)(n-2)$.",
 [r"$mn - 2m - 2n = 10$, so $(m-2)(n-2) = 14$.",
  r"Since $m \ge 1$, $m - 2 \ge -1$; the only negative option would be $(-1)(-14)$, which needs $n = -12$. So both factors are positive.",
  r"Factor pairs of 14: $(1,14), (2,7), (7,2), (14,1)$, giving $(m,n) = (3,16), (4,9), (9,4), (16,3)$.",
  r"$mn$ values: $48, 36, 36, 48$. Sum: $168$."],
 r"$(4,9)$: $36 = 2\cdot 13 + 10$. ✓", r"Forgetting ordered pairs count $(4,9)$ and $(9,4)$ separately."))

P.append(integer(6, "Geometry: medians",
 r"Triangle $ABC$ has $AB = 13$, $BC = 14$, $CA = 15$. Let $M$ be the midpoint of $BC$. Find $AM^2$.",
 (2 * 13**2 + 2 * 15**2 - 14**2) // 4,
 r"Use coordinates with $BC$ on the $x$-axis, or Apollonius's formula $AM^2 = \dfrac{2b^2 + 2c^2 - a^2}{4}$.",
 [r"Put $B = (0,0)$, $C = (14, 0)$. The foot of the altitude from $A$ is at $x = 5$ (because $13^2 - 5^2 = 15^2 - 9^2 = 144$), so $A = (5, 12)$.",
  r"$M = (7, 0)$, so $AM^2 = (7-5)^2 + 12^2 = 4 + 144 = 148$."],
 r"Apollonius: $(2\cdot 225 + 2\cdot 169 - 196)/4 = 592/4 = 148$. ✓", r"Mixing up which side the median goes to: the median to $BC$ uses $a = 14$ with a minus sign."))

P.append(integer(7, "Geometry: inscribed circle",
 r"A rhombus has diagonals of lengths $30$ and $40$. A circle is drawn inside the rhombus touching all four sides. The area of the circle is $k\pi$. Find $k$.",
 int((F(30 * 40, 2) / (2 * 25)) ** 2),
 r"The diagonals of a rhombus cut it into 4 right triangles. The circle's radius is the height of one of those triangles onto its hypotenuse.",
 [r"Half-diagonals are 15 and 20, so each side is $\sqrt{15^2+20^2} = 25$.",
  r"In the right triangle with legs 15, 20 and hypotenuse 25, the height to the hypotenuse is $\dfrac{15\cdot 20}{25} = 12$. That height runs from the centre to a side, so it is the radius.",
  r"Area $= 12^2\pi = 144\pi$, so $k = 144$."],
 r"Area of rhombus $= \tfrac12\cdot 30\cdot 40 = 600$ and also $=$ perimeter $\times r / 2 = 100 r/2$, so $r = 12$. ✓",
 r"Using half a diagonal (15 or 20) as the radius."))

good = sum(1 for a, b in itertools.combinations(range(1, 11), 2) if isprime(a + b))
pr = F(good, comb(10, 2))
P.append(integer(8, "Probability: counting",
 r"Two different cards are drawn at random from ten cards numbered $1$ to $10$. The probability that the sum of their numbers is prime is $\tfrac{m}{n}$, where $m$ and $n$ are relatively prime positive integers. Find $m + n$.",
 pr.numerator + pr.denominator,
 r"There are $\binom{10}{2} = 45$ equally likely pairs. A prime sum above 2 is odd, so one card is odd and one is even: list by the prime.",
 [r"Possible prime sums: $3, 5, 7, 11, 13, 17, 19$ (the sum is between 3 and 19).",
  r"Pairs: sum 3: $\{1,2\}$ (1). Sum 5: $\{1,4\},\{2,3\}$ (2). Sum 7: $\{1,6\},\{2,5\},\{3,4\}$ (3). Sum 11: $\{1,10\},\{2,9\},\{3,8\},\{4,7\},\{5,6\}$ (5).",
  r"Sum 13: $\{3,10\},\{4,9\},\{5,8\},\{6,7\}$ (4). Sum 17: $\{7,10\},\{8,9\}$ (2). Sum 19: $\{9,10\}$ (1).",
  rf"Total ${good}$ pairs, so the probability is $\tfrac{{{good}}}{{45}} = \tfrac{{{pr.numerator}}}{{{pr.denominator}}}$ and $m + n = {pr.numerator + pr.denominator}$."],
 r"Each prime $p \le 11$ gives $\lfloor (p-1)/2 \rfloor$ pairs, and above 11 the count shrinks because cards stop at 10; the totals 1, 2, 3, 5, 4, 2, 1 follow that shape. ✓",
 r"Counting ordered pairs (90) for some primes and unordered (45) for others. Pick one and stay with it."))

def catalan(n): return comb(2 * n, n) // (n + 1)

def below_diag(n):
    g = {(0, 0): 1}
    for i in range(n + 1):
        for j in range(n + 1):
            if (i, j) == (0, 0) or j > i: continue
            g[(i, j)] = g.get((i - 1, j), 0) + g.get((i, j - 1), 0)
    return g[(n, n)]

assert catalan(6) == below_diag(6)
P.append(integer(9, "Counting: Catalan numbers",
 r"A path from $(0,0)$ to $(6,6)$ uses unit steps right $(1,0)$ and up $(0,1)$. How many such paths never go above the line $y = x$ (they may touch it)?",
 below_diag(6),
 r"Count bad paths with the reflection trick: a path that goes above $y=x$ first touches $y = x+1$; reflect the part before that point in $y = x+1$.",
 [r"All paths: $\binom{12}{6} = 924$.",
  r"A bad path touches the line $y = x + 1$. Reflecting its start in that line turns $(0,0)$ into $(-1, 1)$, giving a path from $(-1,1)$ to $(6,6)$, and this matching is one-to-one.",
  r"Paths from $(-1,1)$ to $(6,6)$: 7 rights and 5 ups, $\binom{12}{5} = 792$.",
  r"Good paths: $924 - 792 = 132$, the Catalan number $C_6 = \tfrac{1}{7}\binom{12}{6}$."],
 r"Small case $(2,2)$: the good paths are RRUU and RURU, and $C_2 = 2$. ✓",
 r"Reflecting in $y = x$ instead of $y = x+1$: touching $y=x$ is allowed."))

P.append(integer(10, "Number theory: modular arithmetic",
 r"Find the remainder when $2^{2026}$ is divided by $1000$.", pow(2, 2026, 1000),
 r"Work modulo 8 and modulo 125 separately, then combine (Chinese remainder theorem).",
 [r"Modulo 8: $2^{2026} \equiv 0$.",
  r"Modulo 125: Euler's theorem gives $2^{100} \equiv 1$, so $2^{2026} \equiv 2^{26}$. Now $2^{10} = 1024 \equiv 24$, $2^{20} \equiv 24^2 = 576 \equiv 76$, and $2^{26} = 2^{20}\cdot 2^6 \equiv 76\cdot 64 = 4864 \equiv 114 \pmod{125}$.",
  r"We need $N \equiv 114 \pmod{125}$ and $N \equiv 0 \pmod 8$. Try $114, 239, 364, 489, 614, 739, 864$: the first divisible by 8 is $864$ ($864 = 8\cdot 108$)."],
 r"$864 = 125\cdot 6 + 114$ ✓ and $864/8 = 108$ ✓.",
 r"Using Euler's theorem modulo 1000 directly: $\gcd(2, 1000) \neq 1$, so $2^{400} \not\equiv 1 \pmod{1000}$."))

def tilings_3xn(n):
    # transfer-matrix DP over column profiles
    from functools import lru_cache
    @lru_cache(None)
    def go(col, mask):
        if col == n: return 1 if mask == 0 else 0
        res = 0
        def fill(row, cur, nxt):
            nonlocal res
            if row == 3: res += go(col + 1, nxt); return
            if cur >> row & 1: fill(row + 1, cur, nxt); return
            fill(row + 1, cur | 1 << row, nxt | 1 << row)  # horizontal domino into next column
            if row + 1 < 3 and not cur >> (row + 1) & 1: fill(row + 2, cur | 3 << row, nxt)  # vertical
        fill(0, mask, 0)
        return res
    return go(0, 0)

P.append(integer(11, "Counting: tilings",
 r"In how many ways can a $3\times 8$ rectangle be completely covered by twelve $1\times 2$ dominoes (placed either way, no overlaps)?",
 tilings_3xn(8),
 r"Let $a_n$ count tilings of a $3 \times n$ board ($n$ even). Look at how the left edge can be covered, and you get $a_n = 4a_{n-2} - a_{n-4}$.",
 [r"$a_0 = 1$ (the empty board) and $a_2 = 3$ (draw them: three horizontal; one horizontal on top with two vertical below; or the mirror image).",
  r"The left end either closes off after 2 columns (3 ways, then $a_{n-2}$), or it is one of 2 'staggered' patterns that run on for 4, 6, … columns. This gives $a_n = 3a_{n-2} + 2(a_{n-4} + a_{n-6} + \dots + a_0)$, which simplifies to $a_n = 4a_{n-2} - a_{n-4}$.",
  r"$a_4 = 4\cdot 3 - 1 = 11$, $a_6 = 4\cdot 11 - 3 = 41$, $a_8 = 4\cdot 41 - 11 = 153$."],
 r"$a_4 = 11$ can be checked by hand: $3\cdot 3 = 9$ tilings that split into two $3\times 2$ blocks, plus the 2 staggered ones. ✓",
 r"Using the $2\times n$ answer (Fibonacci numbers): a third row changes everything."))

L = [None, 1, 3]
for i in range(3, 101): L.append(L[-1] + L[-2])
P.append(integer(12, "Sequences: modular periods",
 r"A sequence has $a_1 = 1$, $a_2 = 3$ and $a_{n+2} = a_{n+1} + a_n$ for $n \ge 1$. Find the remainder when $a_{100}$ is divided by $1000$.",
 L[100] % 1000,
 r"Work modulo 8 and modulo 125, where the remainders repeat with short periods; or use the doubling rule for these numbers (they are the Lucas numbers): $a_{2n} = a_n^2 - 2(-1)^n$.",
 [r"These are the Lucas numbers $L_n$. Writing $L_n = \varphi^n + \psi^n$ with $\varphi\psi = -1$ gives two shortcuts: $L_{2n} = L_n^2 - 2(-1)^n$ and $L_{2n+1} = L_nL_{n+1} - (-1)^n$.",
  r"List the first terms: $1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, 322, 521$, so $L_{12} = 322$ and $L_{13} = 521$.",
  r"$L_{25} = L_{12}L_{13} - 1 = 322\cdot 521 - 1 = 167761 \equiv 761 \pmod{1000}$.",
  r"$L_{50} = L_{25}^2 + 2 \equiv 761^2 + 2 = 579123 \equiv 123$, and $L_{100} = L_{50}^2 - 2 \equiv 123^2 - 2 = 15127 \equiv 127 \pmod{1000}$."],
 r"Check the doubling rule on small cases: $a_2 = a_1^2 + 2 = 3$ ✓, $a_4 = a_2^2 - 2 = 7$ ✓ (the sequence is 1, 3, 4, 7, 11, 18, …).",
 r"Reducing too early inside the formula for odd indices, or dropping the $\pm 2$ term."))

def lcm_count(x, y, z):
    return sum(1 for a in range(1, x + 1) if x % a == 0 for b in range(1, x + 1) if x % b == 0 and lcm(a, b) == x
               for c in range(1, z + 1) if z % c == 0 and lcm(b, c) == y and lcm(c, a) == z)

P.append(integer(13, "Number theory: lcm and exponents",
 r"Find the number of ordered triples $(a, b, c)$ of positive integers such that $\operatorname{lcm}(a,b) = 72$, $\operatorname{lcm}(b,c) = 600$ and $\operatorname{lcm}(c,a) = 900$.",
 lcm_count(72, 600, 900),
 r"Treat each prime separately. For a prime $p$, the exponent of $p$ in an lcm is the larger of the two exponents.",
 [r"$72 = 2^3 3^2$, $600 = 2^3\cdot 3\cdot 5^2$, $900 = 2^2 3^2 5^2$. Only the primes 2, 3, 5 can appear.",
  r"Prime 2 (exponents $x, y, z$ of $a, b, c$): $\max(x,y) = 3$, $\max(y,z) = 3$, $\max(z,x) = 2$. The last forces $x, z \le 2$, so $y = 3$, and $\max(x,z) = 2$: $(x,z)$ is one of $(2,0),(2,1),(2,2),(0,2),(1,2)$. That is 5 ways.",
  r"Prime 3: $\max(x,y) = 2$, $\max(y,z) = 1$, $\max(z,x) = 2$. Then $y, z \le 1$, so $x = 2$, and $\max(y,z) = 1$ gives 3 ways.",
  r"Prime 5: $\max(x,y) = 0$ forces $x = y = 0$; then $\max(y,z) = 2$ forces $z = 2$. One way.",
  r"Total: $5\cdot 3\cdot 1 = 15$."],
 r"Example: $a = 2^2 3^2 = 36$, $b = 2^3 = 8$, $c = 3\cdot 5^2 = 75$: $\operatorname{lcm}(36,8) = 72$, $\operatorname{lcm}(8,75) = 600$, $\operatorname{lcm}(75,36) = 900$. ✓",
 r"Counting each prime's options as if they were independent of the other conditions, for example letting $y$ be anything up to 3 for the prime 2."))

n14 = min(n for n in range(2, 2000) if (n * n - n) % 1001 == 0)
P.append(integer(14, "Number theory: Chinese remainder theorem",
 r"Find the least integer $n > 1$ such that $n^2 - n$ is divisible by $1001$.", n14,
 r"$1001 = 7\cdot 11\cdot 13$ and $n^2 - n = n(n-1)$. A prime divides a product only if it divides a factor, so for each of 7, 11, 13, either $n \equiv 0$ or $n \equiv 1$.",
 [r"So $n \equiv 0$ or $1 \pmod 7$, $n \equiv 0$ or $1 \pmod{11}$, $n \equiv 0$ or $1 \pmod{13}$: 8 combinations, each giving one $n$ between 0 and 1000.",
  r"Two of them are $n = 0$ and $n = 1$, which are too small. Try $n \equiv 1 \pmod{77}$ and $n \equiv 0 \pmod{13}$: $n = 78$ works ($78 = 77 + 1 = 6\cdot 13$).",
  r"To be sure nothing smaller works, list the $n \le 78$ with $n$ or $n-1$ a multiple of 13: $13, 14, 26, 27, 39, 40, 52, 53, 65, 66, 78$. Their remainders mod 7 are $6, 0, 5, 6, 4, 5, 3, 4, 2, 3, 1$; only 14 and 78 give 0 or 1, and $14 \equiv 3 \pmod{11}$ fails. So $n = 78$."],
 r"$78\cdot 77 = 6006 = 6\cdot 1001$. ✓",
 r"Thinking $n$ must be $0$ or $1$ modulo 1001 itself, which gives only $n = 1001$ or $1002$."))

tri = sum(1 for a in range(1, 61) for b in range(a, 61) for c in [60 - a - b] if c >= b and a + b > c)
P.append(integer(15, "Counting: integer triangles",
 r"How many non-congruent triangles have integer side lengths and perimeter $60$?", tri,
 r"Write the sides as $a \le b \le c$ with $a + b + c = 60$. The triangle inequality reduces to $a + b > c$, that is, $c < 30$.",
 [r"So $c \le 29$, and $c \ge 20$ (the largest side is at least the average).",
  r"For a fixed $c$, we need $a \le b \le c$ with $a + b = 60 - c$. The number of choices is the number of $b$ with $\tfrac{60-c}{2} \le b \le c$.",
  r"$c = 20$: $b \in [20,20]$: 1. $c = 21$: $b\in[19.5, 21]$: 2. $c = 22$: $[19, 22]$: 4. $c=23$: $[18.5, 23]$: 5. $c = 24$: $[18,24]$: 7. $c=25$: $[17.5, 25]$: 8. $c = 26$: $[17,26]$: 10. $c=27$: $[16.5,27]$: 11. $c=28$: $[16,28]$: 13. $c = 29$: $[15.5, 29]$: 14.",
  r"Total: $1 + 2 + 4 + 5 + 7 + 8 + 10 + 11 + 13 + 14 = 75$."],
 r"Known rule: for even perimeter $p$ the count is the nearest integer to $p^2/48$, and $3600/48 = 75$. ✓",
 r"Allowing $c = 30$ (a flat 'triangle' with $a + b = c$) or counting the same triangle in several orders."))

paper = {
 "id": "aime-mock-1", "competition": "aime", "title": "AIME Mock 1",
 "description": "15 original problems, each with a whole-number answer from 000 to 999, in 3 hours. Mock 1 sits at the easier end of a real AIME: a strong AMC scorer should aim for 6 or more.",
 "minutes": 180,
 "instructions": ["15 problems, 3 hours. Every answer is a whole number from 0 to 999.", "1 point for each correct answer, no penalty for a wrong one, so answer every problem.",
                  "No calculator. Scrap paper, pencil, ruler and compass are allowed."],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
assert [p["n"] for p in P] == list(range(1, 16))
save("content/mocks/amc/aime-mock-1.json", paper)
