"""USAMO 1988-1991: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1988-P1", "A repeating decimal m/n (in lowest terms) has at least one digit before the repeating part starts. Show that n is divisible by 2 or 5.",
  "Proof: if n shares no factor with 10, the decimal repeats from the very first digit",
  "When n is coprime to 10, some 10^p - 1 is a multiple of n.",
  ["Suppose n has no factor 2 or 5. Then 10 has a finite order mod n: 10^p = 1 mod n for some p >= 1.", "So m/n = (m(10^p - 1)/n)/(10^p - 1), where the top is a whole number. Writing it as an integer part plus N/(10^p - 1) with 0 <= N < 10^p - 1 shows the decimal is the block of N's p digits repeated from the first place after the point.", "A decimal that does not end in repeating 9s is unique, so there cannot also be a non-repeating start. Hence n must have a factor 2 or 5."],
  "1/7 = 0.142857142857... repeats at once, while 1/88 = 0.01136363... has a start, and 88 is even.",
  "Thinking the length of the start equals the number of factors of 2 or 5; only its existence matters here.")

q(A + "1988-P2", "x^3 + ax^2 + bx + c has real roots r >= s >= t. Show k = a^2 - 3b >= 0 and sqrt k <= r - t.",
  "Proof: write k in terms of the gaps between the roots",
  "Use a = -(r + s + t) and b = rs + st + tr.",
  ["k = (r + s + t)^2 - 3(rs + st + tr) = r^2 + s^2 + t^2 - rs - st - tr = ((r - s)^2 + (s - t)^2 + (r - t)^2)/2 >= 0.", "Put x = r - s >= 0 and y = s - t >= 0, so r - t = x + y and k = x^2 + xy + y^2.", "x^2 + xy + y^2 <= (x + y)^2, so sqrt k <= x + y = r - t."],
  "Roots 3, 1, 0: a = -4, b = 3, k = 16 - 9 = 7 and sqrt 7 = 2.65 <= 3.",
  "Forgetting that k >= 0 needs real roots; with complex roots it can be negative.")

q(A + "1988-P5", "p(x) = (1 - x)^(e_1)(1 - x^2)^(e_2)...(1 - x^32)^(e_32) with integer exponents. Expanded, the x coefficient is -2 and the coefficients of x^2 to x^32 are 0. Find e_32.",
  "2^27 - 2^11",
  "Take logarithms: p(x) agrees with 1 - 2x up to x^32.",
  ["log p(x) = -sum of e_d (x^d + x^(2d)/2 + x^(3d)/3 + ...), and log(1 - 2x) = -sum of 2^N x^N/N.", "Comparing the x^N coefficients gives, for every N <= 32, the sum over divisors d of N of d e_d = 2^N.", "Subtract the N = 16 equation from the N = 32 one: 32 e_32 = 2^32 - 2^16, so e_32 = 2^27 - 2^11."],
  "Building all e_d from these equations and multiplying out by computer gives exactly 1 - 2x up to x^32; e_32 = 134215680.",
  "Trying to expand the product directly, which is hopeless.")

q(A + "1989-P1", "S_n = 1 + 1/2 + ... + 1/n, T_n = S_1 + ... + S_n, U_n = T_1/2 + T_2/3 + ... + T_n/(n + 1). Find integers 0 < a, b, c, d < 10^6 with T_1988 = a S_1989 - b and U_1988 = c S_1989 - d.",
  "a = 1989, b = 1989, c = 1990, d = 3978",
  "Find closed forms for T_n and U_n and prove them by induction.",
  ["T_n = (n + 1)S_n - n: true for n = 1, and adding S_(n+1) keeps it true. Also (n + 1)S_n = (n + 1)S_(n+1) - 1, so T_n = (n + 1)S_(n+1) - (n + 1).", "U_n = (n + 2)S_(n+1) - 2(n + 1): true for n = 1, and adding T_(n+1)/(n + 2) keeps it true.", "With n = 1988: T_1988 = 1989 S_1989 - 1989 and U_1988 = 1990 S_1989 - 3978."],
  "Exact fractions for n up to 27 confirm both formulas.",
  "Mixing up S_1988 and S_1989 in the final answer.")

q(A + "1989-P5", "u and v are real with u + u^2 + ... + u^8 + 10u^9 = 8 and v + v^2 + ... + v^10 + 10v^11 = 8. Which is larger?",
  "v",
  "Put u into the second expression and see whether it falls short of 8.",
  ["Both left sides increase for positive inputs, and u, v lie between 0 and 1.", "Let g be the second expression. Then g(u) = 8 - 9u^9 + u^10 + 10u^11 = 8 + u^9(10u - 9)(u + 1), which is less than 8 when u < 9/10.", "u < 9/10 because the first expression at 0.9 equals exactly 9 > 8. So g(u) < 8 = g(v), and v > u."],
  "Numerically u = 0.88261 and v = 0.88440.",
  "Comparing the polynomials term by term, which goes the wrong way for the last terms.")

q(A + "1990-P1", "Licence plates have six digits, and any two plates must differ in at least two places. What is the largest number of plates?",
  "100000",
  "The first five digits must already tell the plates apart.",
  ["Two plates with the same first five digits differ in at most one place, so all plates have different first five digits: at most 10^5 plates.", "Make the sixth digit the sum of the first five, mod 10.", "Two plates differing in exactly one of the first five digits then differ in the last digit too, so every pair differs in at least two places: 10^5 plates."],
  "The starts 02759 and 02059 get check digits 3 and 6, so the plates 027593 and 020596 differ in two places.",
  "Answering 10^6/2 by guessing a halving argument.")

q(A + "1990-P2", "f_1(x) = sqrt(x^2 + 48) and f_(n+1)(x) = sqrt(x^2 + 6 f_n(x)). For each n, solve f_n(x) = 2x.",
  "x = 4 only, for every n",
  "Check x = 4, then show f_n(x) is below 2x for x > 4 and above it for x < 4.",
  ["f_1(4) = sqrt 64 = 8, and if f_n(4) = 8 then f_(n+1)(4) = sqrt(16 + 48) = 8. So x = 4 works.", "For x > 4: f_1(x) < 2x since 48 < 3x^2, and if f_n(x) < 2x then f_(n+1)(x) < sqrt(x^2 + 12x) < 2x since 12x < 3x^2.", "For 0 <= x < 4 the same steps reverse, and for x < 0, 2x < 0 < f_n(x). So 4 is the only solution."],
  "f_2(5) = sqrt(25 + 6 sqrt 73) = 8.73 < 10.",
  "Squaring repeatedly and solving a huge polynomial.")

q(A + "1990-P4", "Count the positive integers whose base-n digits are all different and where every digit after the first differs by 1 from some digit to its left.",
  "2^(n+1) - 2n - 2",
  "The digits used always form a block of consecutive values, growing at one end each time.",
  ["Each new digit extends the block of digits used so far at its left or right end.", "For a block of L consecutive digits, a number using it is fixed by its first digit and by which later steps go left; that gives 2^(L-1) numbers. There are n - L + 1 blocks of length L.", "The total is the sum over L of (n - L + 1)2^(L-1) = 2^(n+1) - n - 2, minus the n strings that start with 0: 2^(n+1) - 2n - 2."],
  "A computer count gives 2, 8, 22, 52, 114, 240 for n = 2 to 7, matching the formula.",
  "Forgetting to remove the strings with a leading 0.")

q(A + "1991-P1", "In triangle ABC, angle A = 2 x angle B, angle C is obtuse, and the sides a, b, c are whole numbers. Find the smallest possible perimeter.",
  "77 (a = 28, b = 16, c = 33)",
  "A = 2B gives a^2 = b(b + c).",
  ["With A = 2B, a^2 = b(b + c). Taking the sides with no common factor, b = m^2, b + c = n^2 and a = mn with gcd(m, n) = 1.", "C obtuse means B < 30 degrees, so cos B = n/(2m) > sqrt 3/2, i.e. n > sqrt 3 m; the triangle inequality c < a + b gives n < 2m.", "The perimeter is n(m + n). m = 1, 2, 3 leave no whole n with sqrt 3 m < n < 2m; m = 4 gives n = 7 and perimeter 77."],
  "A computer search over all sides below 200 confirms 77 is the smallest.",
  "Forgetting that C obtuse forces B below 30 degrees.")

q(A + "1991-P2", "Over all non-empty subsets S of {1, ..., n}, add up (sum of S)/(product of S). Prove the total is (n^2 + 2n) - (1 + 1/2 + ... + 1/n)(n + 1).",
  "Proof: split the sum by each element",
  "Each element k contributes k times the sum of 1/(product) over the sets containing k.",
  ["The total is the sum over k of k x (1/k) x the product over j not k of (1 + 1/j).", "The full product of (1 + 1/j) for j = 1..n is n + 1, so the product without j = k is (n + 1)k/(k + 1).", "Summing, (n + 1) times the sum of k/(k + 1) = (n + 1)(n + 1 - H_(n+1)), which simplifies to n^2 + 2n - (n + 1)H_n."],
  "Exact computation for n = 1 to 7 matches the formula.",
  "Trying to list subsets by size, which makes the algebra much longer.")

q(A + "1991-P3", "Show that for every n >= 1 the tower sequence a_1 = 2, a_(i+1) = 2^(a_i) is eventually constant mod n.",
  "Proof: strong induction on n using Euler's theorem",
  "Mod an odd number, 2^a depends only on a mod phi; mod a power of 2 the terms are eventually 0.",
  ["Write n = 2^e m with m odd. Since the a_i grow, 2^(a_i) is eventually 0 mod 2^e.", "Mod m, 2^(a_i) depends only on a_i mod phi(m) (Euler). phi(m) < n, so by the induction hypothesis a_i mod phi(m) is eventually constant, hence so is a_(i+1) = 2^(a_i) mod m.", "By the Chinese remainder theorem the sequence is eventually constant mod n. (n = 1 is the trivial start.)"],
  "Mod 10: 2, 4, 6, 6, 6, ... since 2^4 = 16 and then 2^16 = 65536 both end in 6.",
  "Using phi(n) directly when n is even, where Euler's theorem does not apply to 2.")
