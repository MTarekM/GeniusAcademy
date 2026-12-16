"""Genius Academy Putnam Mock 1: twelve original proof problems in two 3-hour sessions, with full proofs and 10-point marking schemes.

Problems are our own or rewritten 'twins' of classic ideas, never copied text.
Every claim a computer can test is checked below, so a wrong statement fails the build.
"""
import math, random
from fractions import Fraction as F
from common import proof, save

random.seed(11)

# A1: sum n^2 / 2^n = 6
assert abs(sum(F(n * n, 2 ** n) for n in range(1, 200)) - 6) < F(1, 10 ** 30)

# A2: idempotent matrices have trace = rank (random examples P D P^-1)
def matmul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
def inv(M):
    n = len(M); A = [list(map(F, r)) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c: A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]
def rank(M):
    A = [list(map(F, r)) for r in M]; rk = 0
    for c in range(len(A[0])):
        p = next((r for r in range(rk, len(A)) if A[r][c] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(len(A)):
            if r != rk: A[r] = [x - A[r][c] / A[rk][c] * y for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk
for _ in range(40):
    n = random.randint(2, 5); r = random.randint(0, n)
    while True:
        P = [[random.randint(-3, 3) for _ in range(n)] for _ in range(n)]
        if rank(P) == n: break
    D = [[int(i == j and i < r) for j in range(n)] for i in range(n)]
    A = matmul(matmul(P, D), inv(P))
    assert matmul(A, A) == A and sum(A[i][i] for i in range(n)) == r == rank(A)

# A4: subsets of {1..2026} with sum divisible by 3
cnt = [1, 0, 0]
for k in range(1, 2027):
    cnt = [cnt[r] + cnt[(r - k) % 3] for r in range(3)]
assert cnt[0] == (2 ** 2026 + 2 ** 675) // 3 and (2 ** 2026 + 2 ** 675) % 3 == 0

# A5: a_{n+1} = a_n + 1/a_n, 2n - 1 <= a_n^2 <= 2n + ln n
a = 1.0
for n in range(1, 200001):
    assert 2 * n - 1 - 1e-6 <= a * a <= 2 * n + math.log(n) + 1e-6
    a += 1 / a

# A6: an example with AB - BA = A, and A^n = 0 there
A6a, A6b = [[0, 1], [0, 0]], [[0, 0], [0, 1]]
assert [[x - y for x, y in zip(r, s)] for r, s in zip(matmul(A6a, A6b), matmul(A6b, A6a))] == A6a and matmul(A6a, A6a) == [[0, 0], [0, 0]]

# B1: integral of 1/(1 + tan^2026 x) over [0, pi/2] is pi/4 (midpoint rule)
N = 200000; h = (math.pi / 2) / N
def g1(x):
    t = math.tan(x)
    return 0.0 if t > 1.01 else (1.0 if t < 0.99 else 1 / (1 + t ** 2026))
assert abs(sum(g1((i + .5) * h) for i in range(N)) * h - math.pi / 4) < 1e-4

# B2: x^n solves P(x^2) = P(x)^2; x^n + c (c != 0) and 2x^n do not
for n in range(0, 6):
    for x in (-2, -1, 0.5, 3):
        assert x ** (2 * n) == (x ** n) ** 2
    assert any(abs((x * x) ** n + 1 - (x ** n + 1) ** 2) > 1e-9 for x in (2, 3))

# B3: three random points on a circle; P(centre inside) = 1/4 (Monte Carlo)
hits = 0; T = 200000
for _ in range(T):
    t = sorted(random.random() for _ in range(3)); gaps = (t[1] - t[0], t[2] - t[1], 1 - t[2] + t[0])
    hits += max(gaps) < 0.5
assert abs(hits / T - 0.25) < 0.006

# B4: (1/n) sum (floor(2n/k) - 2 floor(n/k)) -> 2 ln 2 - 1
n4 = 400000
assert abs(sum(2 * n4 // k - 2 * (n4 // k) for k in range(1, n4 + 1)) / n4 - (2 * math.log(2) - 1)) < 1e-3

# B5: partial sums of e^x: even degree has no real root, odd degree exactly one, no repeated roots
def p(n, x): return sum(x ** k / math.factorial(k) for k in range(n + 1))
for n in range(1, 13):
    xs = [i / 20 for i in range(-800, 801)]
    vals = [p(n, F(x).limit_denominator(20)) for x in xs]
    if n % 2 == 0: assert min(vals) > 0
    else: assert sum(1 for u, v in zip(vals, vals[1:]) if (u < 0) != (v < 0)) == 1 and all(u < v for u, v in zip(vals, vals[1:]))

# B6: Wolstenholme: p | numerator of H_{p-1} for p >= 3, p^2 for p >= 5
def H(m): return sum(F(1, k) for k in range(1, m + 1))
for q in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73]:
    num = H(q - 1).numerator
    assert num % q == 0 and (q < 5 or num % (q * q) == 0)
assert H(2).numerator % 9 != 0  # p = 3: p^2 fails, so p >= 5 is needed

NOTE = "The real Putnam gives only 0, 1, 2, 8, 9 or 10 points: a complete proof with a small slip gets 8 or 9, a good start 1 or 2. Our scheme splits the points so you can see which steps you have."

P = []
P.append(proof(1, "A1. Analysis: series",
 r"Find the exact value of $$\sum_{n=1}^{\infty} \frac{n^2}{2^n}.$$",
 r"Shift the series against itself: $S - \tfrac12 S$ turns $n^2$ into $n^2 - (n-1)^2 = 2n - 1$, which needs only the easier sums $\sum n/2^n$ and $\sum 1/2^n$.",
 [r"**Answer: 6.** All three series below converge, for example by the ratio test, so we may rearrange them term by term.",
  r"Let $G = \sum_{n\ge1} 2^{-n} = 1$ and $T = \sum_{n\ge1} n\,2^{-n}$. Then $T - \tfrac12 T = \sum_{n \ge 1} \big(n - (n-1)\big) 2^{-n} = G = 1$, so $T = 2$.",
  r"Let $S = \sum_{n \ge 1} n^2 2^{-n}$. Then $S - \tfrac12 S = \sum_{n\ge1} \big(n^2 - (n-1)^2\big) 2^{-n} = \sum_{n \ge 1} (2n - 1) 2^{-n} = 2T - G = 3$.",
  r"So $\tfrac12 S = 3$ and $S = 6$. $\blacksquare$",
  r"**Another route.** Differentiating $\sum x^n = \frac{1}{1-x}$ twice (allowed inside $|x|<1$) gives $\sum n^2 x^n = \frac{x(1+x)}{(1-x)^3}$; at $x = \tfrac12$ this is $\frac{(1/2)(3/2)}{1/8} = 6$."],
 [(2, "Justifies convergence (or works with power series inside their radius)."),
  (3, r"Finds $\sum n/2^n = 2$ (or the closed form of $\sum n x^n$)."),
  (5, r"Reaches $\sum n^2/2^n = 6$ with every step correct.")],
 check=r"The first terms $\tfrac12 + 1 + \tfrac98 + 1 + \tfrac{25}{32} + \dots$ add up to about $5.6$ after 8 terms, and the partial sums approach 6.",
 trap=r"Shifting the index wrongly in $S - \tfrac12 S$. Write out the first three terms of both series before subtracting.", note=NOTE, max_points=10))

P.append(proof(2, "A2. Linear algebra",
 r"Let $A$ be a real $n \times n$ matrix with $A^2 = A$. Prove that the trace of $A$ equals the rank of $A$.",
 r"$A$ acts as the identity on its image and as zero on its kernel, and every vector splits into one part of each: $x = Ax + (x - Ax)$. In a basis adapted to this split, $A$ is diagonal with $r$ ones.",
 [r"Let $U = \operatorname{im} A$ and $W = \ker A$, and let $r = \dim U = \operatorname{rank} A$.",
  r"**$A$ fixes $U$.** If $u = Ax$ then $Au = A^2 x = Ax = u$.",
  r"**$\mathbb{R}^n = U \oplus W$.** Every $x$ equals $Ax + (x - Ax)$, with $Ax \in U$ and $A(x - Ax) = Ax - A^2x = 0$, so $x - Ax \in W$. If $v \in U \cap W$ then $v = Av = 0$. So the sum is direct and $\dim W = n - r$.",
  r"**Trace.** Take a basis $u_1, \dots, u_r$ of $U$ and $w_1, \dots, w_{n-r}$ of $W$. Together they form a basis of $\mathbb{R}^n$, and in it $A$ is the diagonal matrix with $r$ ones and $n - r$ zeros. Trace does not change under a change of basis ($\operatorname{tr}(P^{-1}AP) = \operatorname{tr}(A)$), so $\operatorname{tr} A = r = \operatorname{rank} A$. $\blacksquare$"],
 [(3, r"Shows $A$ is the identity on its image and zero on its kernel."),
  (3, r"Proves $\mathbb{R}^n = \operatorname{im} A \oplus \ker A$."),
  (4, r"Concludes with the adapted basis and the invariance of trace (or an eigenvalue argument with diagonalisability justified).")],
 check=r"$A = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ has $A^2 = A$, trace 1 and rank 1. A computer test on 40 random idempotent matrices of size up to 5 agrees.",
 trap=r"Saying 'the eigenvalues are 0 and 1, so the trace counts the ones' without showing $A$ is diagonalisable. A non-diagonalisable matrix can have eigenvalues 0 and 1 with trace different from rank.", note=NOTE, max_points=10))

P.append(proof(3, "A3. Analysis: zeros",
 r"Let $f\colon [0,1] \to \mathbb{R}$ be continuous with $$\int_0^1 f(x)\,dx = \int_0^1 x f(x)\,dx = 0.$$ Prove that $f$ has at least two zeros in the open interval $(0,1)$.",
 r"If $f$ had at most one zero $c$ inside, then $f$ keeps one sign on each side of $c$. Multiplying by $x - c$ makes the sign the same everywhere, yet $\int (x-c) f = 0$ by the two conditions.",
 [r"If $f \equiv 0$ there is nothing to prove, so assume not. Suppose, for contradiction, that $f$ has at most one zero in $(0,1)$.",
  r"**No zeros.** By the intermediate value theorem $f$ has one sign on $(0,1)$, say $f > 0$. A continuous function that is positive on $(0,1)$ has positive integral, contradicting $\int_0^1 f = 0$.",
  r"**Exactly one zero $c$.** On $(0,c)$ and on $(c,1)$, $f$ has no zero, so it keeps one sign on each piece. If the two signs were equal, $f \ge 0$ (or $\le 0$) with $f \ne 0$ except at one point, and again $\int_0^1 f \ne 0$. So the signs differ.",
  r"Then $(x - c) f(x)$ has one sign on all of $(0,1)$ (both factors change sign at $c$) and is non-zero except at $c$. Hence $\int_0^1 (x - c) f(x)\,dx \ne 0$.",
  r"But $\int_0^1 (x - c) f(x)\,dx = \int_0^1 x f(x)\,dx - c\int_0^1 f(x)\,dx = 0 - 0 = 0$. This contradiction shows $f$ has at least two zeros in $(0,1)$. $\blacksquare$"],
 [(2, r"Shows $f$ has at least one zero in $(0,1)$."),
  (3, r"With exactly one zero $c$, shows the signs on the two sides differ."),
  (5, r"Uses $\int (x - c) f = 0$ to reach the contradiction.")],
 check=r"$f(x) = 6x^2 - 6x + 1$ satisfies both conditions ($\int f = 2 - 3 + 1 = 0$, $\int xf = \tfrac32 - 2 + \tfrac12 = 0$) and has the two zeros $\tfrac12 \pm \tfrac{\sqrt3}{6}$ in $(0,1)$.",
 trap=r"Forgetting that the one zero might be a touching point where $f$ does not change sign. That case needs its own line, and it fails because then $\int f \ne 0$.", note=NOTE, max_points=10))

P.append(proof(4, "A4. Combinatorics: roots of unity",
 r"How many subsets of $\{1, 2, \dots, 2026\}$ (including the empty set) have a sum divisible by 3?",
 r"Expand $F(x) = \prod_{k=1}^{2026}(1 + x^k)$: each subset contributes $x^{\text{its sum}}$. Averaging $F$ over the cube roots of unity keeps exactly the exponents divisible by 3.",
 [r"**Answer: $\dfrac{2^{2026} + 2^{675}}{3}$.**",
  r"Let $F(x) = \prod_{k=1}^{2026} (1 + x^k) = \sum_S x^{\sigma(S)}$, where $\sigma(S)$ is the sum of the subset $S$. Let $\omega = e^{2\pi i/3}$. Since $1 + \omega^j + \omega^{2j}$ is 3 when $3 \mid j$ and 0 otherwise, the count we want is $N = \frac13\big(F(1) + F(\omega) + F(\omega^2)\big)$.",
  r"$F(1) = 2^{2026}$. Among $1, \dots, 2026$ there are 675 numbers $\equiv 0$, 676 numbers $\equiv 1$ and 675 numbers $\equiv 2 \pmod 3$ (since $2026 = 3\cdot 675 + 1$).",
  r"So $F(\omega) = 2^{675} (1 + \omega)^{676} (1 + \omega^2)^{675}$. Now $(1 + \omega)(1 + \omega^2) = 1 + \omega + \omega^2 + 1 = 1$, so $F(\omega) = 2^{675}(1 + \omega)$. In the same way $F(\omega^2) = 2^{675} (1 + \omega^2)$.",
  r"Then $F(\omega) + F(\omega^2) = 2^{675}(2 + \omega + \omega^2) = 2^{675}$, and $N = \dfrac{2^{2026} + 2^{675}}{3}$. $\blacksquare$"],
 [(3, r"Sets up the generating function and the roots-of-unity filter (or an equivalent recursion on residues)."),
  (2, r"Counts the residues of $1, \dots, 2026$ modulo 3 correctly."),
  (4, r"Evaluates $F(\omega)$ and $F(\omega^2)$ correctly."),
  (1, r"States the final count.")],
 check=r"A computer count, adding the numbers 1 to 2026 one at a time and tracking how many subsets have each remainder, gives exactly $(2^{2026} + 2^{675})/3$. For $\{1, 2, 3, 4\}$ the formula idea gives $(16 + 2)/3 = 6$, and indeed the subsets are $\varnothing, \{3\}, \{1,2\}, \{2,4\}, \{1,2,3\}, \{2,3,4\}$.",
 trap=r"Miscounting the residue classes: 2026 leaves remainder 1, so the class $\equiv 1$ has one extra number. That extra factor $(1+\omega)$ is what makes the answer differ from $(2^{2026} + 2\cdot 2^{675})/3$.", note=NOTE, max_points=10))

P.append(proof(5, "A5. Analysis: recursions",
 r"Define $a_1 = 1$ and $a_{n+1} = a_n + \dfrac{1}{a_n}$ for $n \ge 1$. Prove that $$\lim_{n\to\infty} \frac{a_n}{\sqrt{2n}} = 1.$$",
 r"Square the recursion: $a_{n+1}^2 = a_n^2 + 2 + \frac{1}{a_n^2}$. The 2 grows like $2n$; the small extra term adds up to at most a logarithm.",
 [r"All $a_n$ are positive, and $a_{n+1}^2 = a_n^2 + 2 + \dfrac{1}{a_n^2}$.",
  r"**Lower bound.** Dropping the last term, $a_{n+1}^2 \ge a_n^2 + 2$, so $a_n^2 \ge 1 + 2(n-1) = 2n - 1$.",
  r"**Upper bound.** Adding the identity from $1$ to $n-1$: $a_n^2 = 2n - 1 + \sum_{k=1}^{n-1} \frac{1}{a_k^2} \le 2n - 1 + \sum_{k=1}^{n-1} \frac{1}{2k-1} \le 2n - 1 + \sum_{k=1}^{n-1} \frac1k \le 2n + \ln n$, using $\sum_{k=1}^{m} \frac1k \le 1 + \ln m$.",
  r"Dividing by $2n$: $1 - \frac{1}{2n} \le \frac{a_n^2}{2n} \le 1 + \frac{\ln n}{2n}$. Both bounds tend to 1, so $a_n^2/(2n) \to 1$, and since $a_n > 0$, $a_n/\sqrt{2n} \to 1$. $\blacksquare$"],
 [(2, r"Squares the recursion."),
  (3, r"Proves the lower bound $a_n^2 \ge 2n - 1$."),
  (4, r"Proves an upper bound of the form $2n + o(n)$, using the lower bound to control $\sum 1/a_k^2$."),
  (1, r"Concludes the limit with the squeeze theorem.")],
 check=r"$a_2 = 2$, $a_3 = 2.5$, $a_4 = 2.9$; and $2n - 1 \le a_n^2 \le 2n + \ln n$ holds for every $n$ up to 200,000 in a computer run.",
 trap=r"Bounding $\sum 1/a_k^2$ by a constant. It is about $\tfrac12 \ln n$, which grows; the proof only needs it to be small compared with $n$.", note=NOTE, max_points=10))

P.append(proof(6, "A6. Linear algebra: commutators",
 r"Let $A$ and $B$ be real $n \times n$ matrices with $AB - BA = A$. Prove that $A^n = 0$.",
 r"Commuting with $B$ multiplies $A^k$ by $k$: $A^kB - BA^k = kA^k$. So every non-zero power of $A$ is an eigenvector of one fixed linear map, with eigenvalue $k$, and a linear map on a finite-dimensional space has only finitely many eigenvalues.",
 [r"**Claim.** $A^k B - B A^k = k A^k$ for all $k \ge 1$. For $k = 1$ it is the hypothesis. If it holds for $k$, then $$A^{k+1}B - BA^{k+1} = A(A^kB - BA^k) + (AB - BA)A^k = kA^{k+1} + A^{k+1}.$$",
  r"**Eigenvalues.** Define the linear map $T(X) = XB - BX$ on the space of real $n\times n$ matrices, which has dimension $n^2$. By the claim, $T(A^k) = kA^k$. If $A^k \ne 0$ for every $k$, then each $k = 1, 2, 3, \dots$ would be an eigenvalue of $T$. A linear map on an $n^2$-dimensional space has at most $n^2$ eigenvalues. So $A^m = 0$ for some $m$: $A$ is nilpotent.",
  r"**From nilpotent to $A^n = 0$.** If $Av = \lambda v$ for a complex vector $v \ne 0$, then $0 = A^m v = \lambda^m v$, so $\lambda = 0$. Hence the characteristic polynomial of $A$ is $x^n$, and by the Cayley-Hamilton theorem $A^n = 0$. $\blacksquare$"],
 [(3, r"Proves $A^kB - BA^k = kA^k$ by induction."),
  (4, r"Shows $A$ is nilpotent, for example with the eigenvalues of $X \mapsto XB - BX$ (or by taking traces: $\operatorname{tr}(A^k) = 0$ for all $k$, with the step to nilpotency justified)."),
  (3, r"Deduces $A^n = 0$ from nilpotency.")],
 check=r"$A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$ satisfy $AB - BA = A$, and indeed $A^2 = 0$.",
 trap=r"Stopping at 'A is nilpotent'. The problem asks for the exact power $A^n$, which needs the extra eigenvalue and Cayley-Hamilton step.", note=NOTE, max_points=10))

P.append(proof(7, "B1. Analysis: integrals",
 r"Evaluate $$\int_0^{\pi/2} \frac{dx}{1 + (\tan x)^{2026}}.$$",
 r"Replace $x$ by $\frac{\pi}{2} - x$: $\tan$ becomes $\cot$, and the new integrand added to the old one is exactly 1.",
 [r"**Answer: $\pi/4$.** Call the integral $I$. The integrand is continuous on $[0, \pi/2)$, between 0 and 1, and tends to 0 at $\pi/2$, so $I$ exists.",
  r"Substitute $x = \frac{\pi}{2} - u$. Since $\tan(\frac{\pi}{2} - u) = \frac{1}{\tan u}$, $$I = \int_0^{\pi/2} \frac{du}{1 + (\tan u)^{-2026}} = \int_0^{\pi/2} \frac{(\tan u)^{2026}}{(\tan u)^{2026} + 1}\,du.$$",
  r"Adding the two forms of $I$: $2I = \int_0^{\pi/2} 1\,dx = \frac{\pi}{2}$, so $I = \frac{\pi}{4}$. $\blacksquare$"],
 [(5, r"Makes the substitution $x \mapsto \frac{\pi}{2} - x$ and rewrites the integrand."),
  (4, r"Adds the two forms to get $2I = \frac{\pi}{2}$."),
  (1, r"States $I = \frac{\pi}{4}$.")],
 check=r"The exponent never matters: with exponent 0 the integrand is $\tfrac12$ and the integral is $\tfrac{\pi}{4}$ directly. A numerical integration with exponent 2026 also gives $0.78540$.",
 trap=r"Trying to integrate $(\tan x)^{2026}$ directly. The symmetry does all the work.", note=NOTE, max_points=10))

P.append(proof(8, "B2. Algebra: polynomials",
 r"Find all polynomials $P$ with real coefficients such that $P(x^2) = P(x)^2$ for all real $x$.",
 r"Compare leading terms to get leading coefficient 1, then write $P = x^n + Q$ with $\deg Q < n$ and compare degrees once more.",
 [r"**Answer: $P \equiv 0$ and $P(x) = x^n$ for $n = 0, 1, 2, \dots$.** These work, since $(x^2)^n = (x^n)^2$.",
  r"Let $P \ne 0$ have degree $n$ and leading coefficient $c$. The leading term of $P(x^2)$ is $cx^{2n}$ and that of $P(x)^2$ is $c^2x^{2n}$, so $c = c^2$ and $c = 1$.",
  r"If $P \ne x^n$, write $P(x) = x^n + Q(x)$ with $Q \ne 0$ of degree $m < n$. Then $P(x^2) = x^{2n} + Q(x^2)$ and $P(x)^2 = x^{2n} + 2x^nQ(x) + Q(x)^2$, so $$Q(x^2) - Q(x)^2 = 2x^nQ(x).$$",
  r"The left side has degree at most $2m$; the right side has degree exactly $n + m > 2m$. This is impossible, so $Q = 0$ and $P = x^n$. $\blacksquare$"],
 [(2, r"Checks that $0$ and $x^n$ work."),
  (3, r"Shows the leading coefficient is 1."),
  (5, r"Rules out a lower-order part $Q$ by comparing degrees.")],
 check=r"$P(x) = x^2 + 1$ fails: $P(x^2) = x^4 + 1$ but $P(x)^2 = x^4 + 2x^2 + 1$.",
 trap=r"Missing the constant solutions: $P \equiv 0$ and $P \equiv 1$ (which is $x^0$) both work.", note=NOTE, max_points=10))

P.append(proof(9, "B3. Probability: geometry",
 r"Three points are chosen independently and uniformly at random on a circle. What is the probability that the triangle they form contains the centre of the circle?",
 r"The triangle misses the centre exactly when all three points lie in some half-circle. Split that event by which point comes first, going clockwise, at the start of the half-circle.",
 [r"**Answer: $\tfrac14$.** Ignore events of probability 0, such as two points being diametrically opposite.",
  r"The centre is inside the triangle unless some line through the centre has all three points on one side, that is, unless all three lie in a half-circle.",
  r"For each point $X_i$ let $E_i$ be the event that the other two lie in the half-circle starting at $X_i$ and going clockwise. Each of the other points lands there with probability $\tfrac12$, independently, so $P(E_i) = \tfrac14$.",
  r"If all three lie in some half-circle, then exactly one point is the first of them clockwise in it, and the event $E_i$ holds for that point and for no other. So the events $E_1, E_2, E_3$ do not overlap and together they make up 'all in a half-circle'. Its probability is $3\cdot\tfrac14 = \tfrac34$.",
  r"Therefore the triangle contains the centre with probability $1 - \tfrac34 = \tfrac14$. $\blacksquare$"],
 [(3, r"Reduces to the event that all three points lie in a half-circle."),
  (4, r"Computes that probability as $\tfrac34$, with the non-overlap of the three cases justified."),
  (3, r"States the answer $\tfrac14$.")],
 check=r"A simulation of 200,000 random triangles gives a fraction within 0.006 of 0.25.",
 trap=r"Adding the three probabilities without checking that the cases do not overlap. They do not here (up to probability 0), but the proof has to say why.", note=NOTE, max_points=10))

P.append(proof(10, "B4. Analysis: Riemann sums",
 r"Find $$\lim_{n\to\infty} \frac1n \sum_{k=1}^{n} \left( \left\lfloor \frac{2n}{k} \right\rfloor - 2\left\lfloor \frac nk \right\rfloor \right).$$",
 r"The term is $g(k/n)$ for $g(t) = \lfloor 2/t \rfloor - 2\lfloor 1/t\rfloor$, which is 1 when the fractional part of $1/t$ is at least $\tfrac12$ and 0 otherwise. So the sum is a Riemann sum for $\int_0^1 g$, and the integral becomes a famous alternating series.",
 [r"**Answer: $2\ln 2 - 1$.**",
  r"For real $y$, $\lfloor 2y \rfloor - 2\lfloor y \rfloor$ is 1 if the fractional part of $y$ is at least $\tfrac12$, and 0 otherwise. With $g(t) = \lfloor 2/t \rfloor - 2\lfloor 1/t\rfloor$ on $(0,1]$, the sum is $\frac1n\sum_{k=1}^n g(k/n)$.",
  r"**Riemann sum.** $g$ takes only the values 0 and 1. Fix $\delta > 0$: on $[\delta, 1]$ it has finitely many jumps, so the sum over $k/n \ge \delta$ tends to $\int_\delta^1 g$; the terms with $k/n < \delta$ contribute at most about $\delta$. Letting $\delta \to 0$, the limit is $\int_0^1 g(t)\,dt$.",
  r"**The integral.** Substitute $u = 1/t$: $\int_0^1 g(t)\,dt = \int_1^\infty \frac{h(u)}{u^2}\,du$, where $h(u) = 1$ when the fractional part of $u$ is at least $\tfrac12$. This equals $$\sum_{m \ge 1} \int_{m + 1/2}^{m+1} \frac{du}{u^2} = \sum_{m\ge1} \left(\frac{2}{2m+1} - \frac{2}{2m+2}\right) = 2\left(\tfrac13 - \tfrac14 + \tfrac15 - \tfrac16 + \cdots\right).$$",
  r"Since $1 - \tfrac12 + \tfrac13 - \tfrac14 + \cdots = \ln 2$, the bracket is $\ln 2 - \tfrac12$, and the limit is $2\ln 2 - 1$. $\blacksquare$"],
 [(2, r"Identifies the term as 0 or 1 according to the fractional part of $n/k$."),
  (3, r"Justifies the passage from the sum to $\int_0^1 g$."),
  (4, r"Evaluates the integral as an alternating series."),
  (1, r"States $2\ln 2 - 1$.")],
 check=r"$2\ln 2 - 1 \approx 0.3863$, and the sum with $n = 400{,}000$ gives the same value to three decimal places.",
 trap=r"Treating the floors as if they cancel: $\lfloor 2y \rfloor$ is not $2\lfloor y \rfloor$. The difference is exactly what the problem measures.", note=NOTE, max_points=10))

P.append(proof(11, "B5. Algebra: polynomials and calculus",
 r"""For $n \ge 1$ let $p_n(x) = 1 + x + \dfrac{x^2}{2!} + \cdots + \dfrac{x^n}{n!}$.

(a) Prove that $p_n$ has no repeated root (real or complex).

(b) Prove that if $n$ is even, $p_n$ has no real root, and if $n$ is odd, $p_n$ has exactly one real root.""",
 r"The derivative is the previous partial sum: $p_n'(x) = p_{n-1}(x)$, so $p_n - p_n' = x^n/n!$. At a point where $p_n'$ vanishes, $p_n$ equals $x^n/n!$.",
 [r"**Key identity.** $p_n'(x) = p_{n-1}(x)$, so $p_n(x) - p_n'(x) = \dfrac{x^n}{n!}$.",
  r"**(a)** A repeated root $r$ has $p_n(r) = p_n'(r) = 0$. Then $r^n/n! = 0$, so $r = 0$; but $p_n(0) = 1$. So there is no repeated root.",
  r"**(b), $n$ even.** The leading term $x^n/n!$ makes $p_n(x) \to +\infty$ as $x \to \pm\infty$, so the continuous function $p_n$ has a global minimum at some $r$, where $p_n'(r) = 0$. Then $p_n(r) = r^n/n! \ge 0$, and $r \ne 0$ because $p_n'(0) = 1$. So the minimum value $r^n/n!$ is positive (as $n$ is even), and $p_n$ has no real root.",
  r"**(b), $n$ odd.** Now $p_n' = p_{n-1}$ has even degree $n - 1$, so by the even case (or directly when $n = 1$, where $p_0 = 1$) it is positive everywhere. Hence $p_n$ is strictly increasing. It goes from $-\infty$ to $+\infty$, so it has exactly one real root. $\blacksquare$"],
 [(2, r"States and uses $p_n - p_n' = x^n/n!$."),
  (3, r"Proves (a)."),
  (3, r"Proves the even case of (b), with the existence of the minimum justified."),
  (2, r"Proves the odd case of (b).")],
 check=r"$p_2(x) = 1 + x + x^2/2$ has discriminant $1 - 2 < 0$, so no real roots; $p_1(x) = 1 + x$ has exactly one. A computer check for $n$ up to 12 agrees.",
 trap=r"In the even case, forgetting to show a minimum exists. A function can stay positive at every critical point and still have no minimum; the limits at $\pm\infty$ are what make it exist.", note=NOTE, max_points=10))

P.append(proof(12, "B6. Number theory: harmonic sums",
 r"""Let $p$ be a prime and write $1 + \dfrac12 + \dfrac13 + \cdots + \dfrac{1}{p-1} = \dfrac ab$ in lowest terms.

(a) Prove that $p \mid a$ for $p \ge 3$.

(b) Prove that $p^2 \mid a$ for $p \ge 5$.""",
 r"Pair $\frac1k$ with $\frac1{p-k}$: each pair is $\frac{p}{k(p-k)}$. That gives one factor of $p$. For the second, work modulo $p$ with fractions whose denominators are prime to $p$: $\frac{1}{k(p-k)} \equiv -\frac{1}{k^2}$, and the sum of $\frac{1}{k^2}$ is the sum of all squares modulo $p$.",
 [r"**Fractions modulo $p$.** For rationals whose denominators are not divisible by $p$, reduction modulo $p$ respects sums and products, and such a fraction $c/d$ is $\equiv 0 \pmod p$ exactly when $p \mid c$.",
  r"**(a)** For $p \ge 3$ pair the terms: $\frac1k + \frac{1}{p-k} = \frac{p}{k(p-k)}$ for $k = 1, \dots, \frac{p-1}{2}$. So $\frac ab = p\cdot S$ with $S = \sum_{k=1}^{(p-1)/2} \frac{1}{k(p-k)}$. Write $S = c/d$ with $p \nmid d$. Then $\frac ab = \frac{pc}{d}$, and reducing this fraction cannot remove the factor $p$ from the top, because $p \nmid d$. So $p \mid a$.",
  r"**(b)** It is enough to show $S \equiv 0 \pmod p$, that is, $p \mid c$; then $p^2 \mid pc$ and, as before, $p^2 \mid a$.",
  r"Modulo $p$, $\frac{1}{k(p-k)} \equiv \frac{1}{k(-k)} = -\frac{1}{k^2}$, so $S \equiv -\sum_{k=1}^{(p-1)/2} \frac{1}{k^2}$. Since $\frac{1}{(p-k)^2} \equiv \frac{1}{k^2}$, this half-sum is half of the full sum: $2\sum_{k=1}^{(p-1)/2} \frac{1}{k^2} \equiv \sum_{k=1}^{p-1} \frac{1}{k^2}$.",
  r"As $k$ runs over $1, \dots, p-1$, so does its inverse modulo $p$. Hence $\sum_{k=1}^{p-1} \frac{1}{k^2} \equiv \sum_{j=1}^{p-1} j^2 = \frac{(p-1)p(2p-1)}{6}$. For $p \ge 5$, $\gcd(6, p) = 1$, so this is $\equiv 0 \pmod p$.",
  r"Since 2 is invertible modulo $p$, the half-sum is $\equiv 0$ too, so $S \equiv 0 \pmod p$ and $p^2 \mid a$. $\blacksquare$"],
 [(3, r"Proves (a) by pairing, with the lowest-terms step justified."),
  (2, r"Reduces (b) to $\sum 1/k^2 \equiv 0 \pmod p$ (or an equivalent statement)."),
  (3, r"Shows $\sum_{k=1}^{p-1} 1/k^2 \equiv \sum j^2 \pmod p$ using that inverses permute the residues."),
  (2, r"Uses $p \ge 5$ to finish.")],
 check=r"For $p = 5$: $1 + \frac12 + \frac13 + \frac14 = \frac{25}{12}$, and $25 = 5^2$. For $p = 3$: $1 + \frac12 = \frac32$, divisible by 3 but not 9, so (b) really needs $p \ge 5$. A computer check confirms both parts for every prime up to 73.",
 trap=r"In (b), using $\sum j^2 = \frac{(p-1)p(2p-1)}{6}$ for $p = 3$: the 6 then shares the factor 3 with $p$, and the conclusion fails.", note=NOTE, max_points=10))

for q in P:
    q["label"], q["topic"] = q["topic"].split(". ", 1)

paper = {
 "id": "putnam-mock-1", "competition": "putnam", "title": "Putnam Mock 1",
 "description": "Twelve original proof problems in the Putnam format: session A and session B, 3 hours each, marked out of 10 per problem. As in the real contest, A1 and B1 are the most approachable and A6 and B6 the hardest.",
 "minutes": 180,
 "sessions": [{"title": "Session A", "minutes": 180, "problems": [1, 2, 3, 4, 5, 6]}, {"title": "Session B", "minutes": 180, "problems": [7, 8, 9, 10, 11, 12]}],
 "instructions": ["Two sessions, A and B, each 3 hours with six problems. Sit them on the same day with a break, or on different days.",
                  "Write full proofs on paper. Use the notes box for your outline if you like.",
                  "After the time is up, read our full solution and mark yourself against the scheme (0 to 10 per problem). The real Putnam gives only 0, 1, 2, 8, 9 or 10: nearly all the points go to complete solutions.",
                  "No calculator, no books, no notes."],
 "scoring": {"mode": "rubric", "max_per_problem": 10},
 "problems": P,
}
save("content/mocks/putnam/putnam-mock-1.json", paper)
