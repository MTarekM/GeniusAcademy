"""Putnam 1985-2004: our own restatements and step-by-step solutions for problems with a clear final answer (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "1985-A5", "I_m is the integral from 0 to 2 pi of cos x cos 2x ... cos mx. For which m from 1 to 10 is I_m not zero?",
  "m = 3, 4, 7, 8",
  "Turn the product of cosines into a sum of single cosines.",
  ["Writing each cos kx as (e^(ikx) + e^(-ikx))/2, the product is an average of terms e^(i(+-1 +-2 ... +-m)x).", "Over a full turn each term integrates to 0 unless its exponent is 0, so I_m is not 0 exactly when some choice of signs makes +-1 +-2 ... +-m = 0.", "That needs 1 + 2 + ... + m = m(m + 1)/2 to be even, i.e. m leaves remainder 0 or 3 on division by 4, and such signs then exist (for example 1 + 2 - 3 = 0). In 1..10 that is m = 3, 4, 7, 8."],
  "Numerical integration gives non-zero values exactly for m = 3, 4, 7, 8.",
  "Counting m = 1 or 2, where no sign pattern sums to 0.")

q(A + "1986-A1", "Find the largest value of x^3 - 3x over all real x with x^4 + 36 <= 13x^2.",
  "18",
  "Factor the condition to find the allowed x.",
  ["x^4 - 13x^2 + 36 = (x^2 - 4)(x^2 - 9) <= 0 means 4 <= x^2 <= 9, so x is in [-3, -2] or [2, 3].", "The derivative 3x^2 - 3 is positive there, so x^3 - 3x grows on each piece.", "Compare the right ends: f(-2) = -2 and f(3) = 18. The largest value is 18."],
  "f(3) = 27 - 9 = 18.",
  "Using the stationary points x = +-1, which are outside the allowed set.")

q(A + "1986-A3", "Find the sum over n = 0, 1, 2, ... of arccot(n^2 + n + 1), where arccot takes values in (0, pi/2] for non-negative inputs.",
  "pi/2",
  "Each term is a difference of two arctangents.",
  ["arccot(n^2 + n + 1) = arctan(1/(n^2 + n + 1)).", "Since tan(a - b) = (tan a - tan b)/(1 + tan a tan b), arctan(n + 1) - arctan n = arctan(1/(1 + n(n + 1))), the same thing.", "The sum telescopes to the limit of arctan(N + 1) - arctan 0 = pi/2."],
  "Adding 200000 terms on a computer gives 1.570791, close to pi/2 = 1.570796.",
  "Forgetting the n = 0 term, arccot 1 = pi/4.")

q(A + "1987-B1", "Evaluate the integral from 2 to 4 of sqrt(ln(9 - x)) / (sqrt(ln(9 - x)) + sqrt(ln(x + 3))).",
  "1",
  "Reflect the interval: x -> 6 - x.",
  ["Under x -> 6 - x, 9 - x becomes x + 3 and x + 3 becomes 9 - x, and [2, 4] maps to itself.", "So the integral also equals the same expression with the two logs swapped in the top.", "Adding the two versions, the integrand becomes 1, so 2I = 4 - 2 = 2 and I = 1."],
  "Numerical integration gives 1.0000.",
  "Trying to find an antiderivative, which does not exist in simple terms.")

q(A + "1988-A1", "Find the area of the region of points (x, y) with |x| - |y| <= 1 and |y| <= 1.",
  "6",
  "Slice horizontally.",
  ["For a fixed y with |y| <= 1, the condition says |x| <= 1 + |y|.", "So the slice at height y has length 2 + 2|y|.", "Area = integral from -1 to 1 of (2 + 2|y|) dy = 4 + 2 = 6."],
  "It is a hexagon with corners (+-1, 0), (+-2, +-1): a 4 by 2 rectangle minus four triangles of area 1/2 each, 8 - 2 = 6.",
  "Drawing |x| - |y| <= 1 as a diamond instead of the region between two V shapes.")

q(A + "1989-A1", "How many primes have base-10 digits 1, 0, 1, 0, ..., 1 (alternating, starting and ending with 1)?",
  "1 (only 101)",
  "Write such a number with k ones as (10^(2k) - 1)/99 and factor.",
  ["N = (10^k - 1)(10^k + 1)/99.", "If k is even, 99 divides 10^k - 1, so N = ((10^k - 1)/99)(10^k + 1); for k >= 4 both factors exceed 1. For k = 2 it is 101, a prime.", "If k is odd (k >= 3), N = ((10^k - 1)/9)((10^k + 1)/11), both factors above 1. k = 1 gives 1, not prime."],
  "10101 = 3 x 7 x 13 x 37 and 1010101 = 101 x 10001, as the factorisation says.",
  "Stopping after testing a few numbers instead of proving none after 101 work.")

q(A + "1989-A3", "Every root z of 11z^10 + 10iz^9 + 10iz - 11 = 0 has the same |z|. What is it?",
  "1",
  "Compare sizes on both sides of z^9 = (11 - 10iz)/(11z + 10i).",
  ["Rearranging the equation gives z^9 = (11 - 10iz)/(11z + 10i).", "A direct calculation shows |11 - 10iz|^2 - |11z + 10i|^2 = 21(1 - |z|^2).", "If |z| > 1 the right side has size below 1 while |z^9| > 1; if |z| < 1 it is the other way round. So |z| = 1."],
  "Numerically all 10 roots have |z| = 1.000.",
  "Trying to find the roots explicitly.")

q(A + "1989-B1", "A dart lands uniformly at random on a square. Find the probability it is closer to the centre than to the edge.",
  "(4 sqrt 2 - 5)/3",
  "Use symmetry to cut the square into 8 equal triangles.",
  ["Take the square [-1, 1]^2 and the triangle 0 <= y <= x <= 1 (area 1/2); the nearest edge there is x = 1.", "Closer to the centre means sqrt(x^2 + y^2) < 1 - x, i.e. x < (1 - y^2)/2. Together with x >= y this needs y < sqrt 2 - 1.", "Area = integral from 0 to sqrt 2 - 1 of ((1 - y^2)/2 - y) dy = (4 sqrt 2 - 5)/6; divide by 1/2 to get (4 sqrt 2 - 5)/3."],
  "A simulation with 4 million darts gives 0.2193; (4 sqrt 2 - 5)/3 = 0.2190.",
  "Using a circle around the centre, which ignores the edge's shape.")

q(A + "1992-A6", "Four points are chosen at random on a sphere. Find the probability that the centre is inside their tetrahedron.",
  "1/8",
  "Pair each point with its opposite point.",
  ["Fix the fourth point P4 and the lines through the centre on which P1, P2, P3 lie; each Pi is equally likely to be at either end.", "Of the 8 choices of ends, exactly one gives a tetrahedron containing the centre (the centre is a unique mix of P1, P2, P3, P4 with signed weights, and only one sign pattern makes all weights positive).", "So the probability is 1/8."],
  "A simulation with a million random tetrahedra gives 0.1245.",
  "Guessing 1/4 by analogy with the 3-point circle problem, whose answer is 1/4 only in 2D.")

q(A + "1993-B1", "Find the smallest positive integer n such that for every m with 0 < m < 1993 there is an integer k with m/1993 < k/n < (m + 1)/1994.",
  "3987",
  "Look at m = 1992, where the two fractions are closest.",
  ["For m = 1992 the gap is between 1992/1993 and 1993/1994, and 1993 x 1993 - 1992 x 1994 = 1, so these are neighbours: any fraction strictly between has denominator at least 1993 + 1994 = 3987.", "For n = 3987 take k = 2m + 1.", "m/1993 < (2m + 1)/3987 and (2m + 1)/3987 < (m + 1)/1994 both reduce to m < 1993, which holds."],
  "A computer search confirms 3987 works and no smaller n does.",
  "Trying n = 1994 or 1993 + 1, which fails for large m.")

q(A + "1993-B3", "x and y are uniform random numbers in (0, 1). Find the probability that the integer nearest to x/y is even.",
  "(5 - pi)/4",
  "Split by which even integer is nearest.",
  ["Nearest integer 0 means x < y/2: probability 1/4.", "Nearest integer 2k (k >= 1) means 2k - 1/2 < x/y < 2k + 1/2; this region has area 1/(4k - 1) - 1/(4k + 1).", "Summing: 1/4 + (1/3 - 1/5 + 1/7 - ...) = 1/4 + (1 - pi/4) = (5 - pi)/4."],
  "A simulation gives 0.4648; (5 - pi)/4 = 0.4646.",
  "Forgetting the case where the nearest integer is 0.")

q(A + "1994-B1", "Find all positive integers n such that exactly 15 perfect squares lie within 250 of n (that is, |k^2 - n| <= 250).",
  "n = 315 to 325 and n = 332 to 350",
  "The squares in the window [n - 250, n + 250] form a block a^2, ..., (a + 14)^2.",
  ["The block must fit in width 500: (a + 14)^2 - a^2 = 28a + 196 <= 500, so a <= 10. If n <= 250, all squares from 0 up to n + 250 >= 251 count, which is at least 16, too many.", "We also need (a - 1)^2 < n - 250 and (a + 15)^2 > n + 250, with (a + 14)^2 - 250 <= n <= a^2 + 250.", "a = 9 gives 315..325 and a = 10 gives 332..350; a <= 8 gives no n."],
  "A computer count over n from 1 to 2000 gives exactly these 30 values.",
  "Forgetting that 0 = 0^2 is a perfect square.")

q(A + "1995-B4", "Evaluate the 8th root of 2207 - 1/(2207 - 1/(2207 - ...)). Give it as (a + b sqrt c)/d.",
  "(3 + sqrt 5)/2",
  "If x is the continued fraction, x + 1/x = 2207; take square roots step by step.",
  ["x = 2207 - 1/x gives x + 1/x = 2207.", "(sqrt x + 1/sqrt x)^2 = x + 1/x + 2 = 2209 = 47^2; then 47 + 2 = 49 = 7^2; then 7 + 2 = 9 = 3^2.", "So y = x^(1/8) satisfies y + 1/y = 3, giving y = (3 + sqrt 5)/2."],
  "(3 + sqrt 5)/2 = 2.6180, and 2.6180^8 = 2206.9995, matching x.",
  "Picking the root (3 - sqrt 5)/2, which belongs to 1/x.")

q(A + "1997-B1", "{t} is the distance from t to the nearest integer. For each positive integer n find the sum over m = 1, ..., 6n - 1 of min({m/6n}, {m/3n}).",
  "n",
  "Use the symmetry m -> 6n - m and split at m = 2n.",
  ["The terms for m and 6n - m are equal, and the m = 3n term is 0, so the sum is twice the sum over m = 1, ..., 3n - 1.", "There {m/6n} = m/6n and {m/3n} = min(m, 3n - m)/3n; the minimum is m/6n for m <= 2n and (3n - m)/3n for 2n < m < 3n.", "Half-sum = (2n + 1)/6 + (n - 1)/6 = n/2, so the total is n."],
  "Exact computer sums for n = 1 to 5 give 1, 2, 3, 4, 5.",
  "Treating {t} as the fractional part instead of the distance to the nearest integer.")

q(A + "1998-B1", "Find the smallest value of ((x + 1/x)^6 - (x^6 + 1/x^6) - 2)/((x + 1/x)^3 + (x^3 + 1/x^3)) for x > 0.",
  "6",
  "The top is a difference of two squares.",
  ["Let a = (x + 1/x)^3 and b = x^3 + 1/x^3. Then b^2 = x^6 + 2 + 1/x^6, so the top is a^2 - b^2.", "The fraction is (a^2 - b^2)/(a + b) = a - b = 3(x + 1/x).", "x + 1/x >= 2 with equality at x = 1, so the minimum is 6."],
  "At x = 1: (64 - 2 - 2)/(8 + 2) = 6.",
  "Expanding the sixth power term by term and getting lost.")

q(A + "1999-A4", "Sum over all positive integers m, n of m^2 n / (3^m (n 3^m + m 3^n)).",
  "9/32",
  "Rewrite with a_k = k/3^k and swap m and n.",
  ["n 3^m + m 3^n = 3^(m+n)(a_m + a_n), so each term is a_m^2 a_n/(a_m + a_n).", "Swapping m and n gives the same sum with a_m a_n^2 on top; averaging the two, each term becomes a_m a_n/2.", "So S = (1/2)(sum of a_k)^2, and sum of k/3^k = 3/4, giving S = 9/32."],
  "A direct computer sum gives 0.28125 = 9/32.",
  "Not noticing the symmetry and trying to sum one index first.")

q(A + "2001-A5", "Find the positive integers a and n with a^(n+1) - (a + 1)^n = 2001.",
  "a = 13, n = 2",
  "Reduce the equation modulo a and modulo a + 1.",
  ["Modulo a: -1 = 2001, so a divides 2002 = 2 x 7 x 11 x 13.", "Modulo a + 1 (where a is -1): +-1 = 2001, so a + 1 divides 2000 or 2002. Of the divisors of 2002 only a = 1, 7, 13 pass; a = 1 is impossible and a = 7 gives 41, 1889, then too big for odd n.", "a = 13: 14 divides 2002 forces n even, and n = 2 gives 2197 - 196 = 2001; n = 4 is already far too big."],
  "13^3 - 14^2 = 2197 - 196 = 2001, and a computer search finds no other pair.",
  "Testing small cases without the divisibility conditions to narrow down a.")

q(A + "2001-B3", "<n> is the integer nearest to sqrt n. Evaluate the sum over n >= 1 of (2^<n> + 2^(-<n>))/2^n.",
  "3",
  "Group the n with the same <n> = k.",
  ["<n> = k exactly for k^2 - k + 1 <= n <= k^2 + k.", "The sum of 2^(-n) over that block is 2^(-(k^2 - k)) - 2^(-(k^2 + k)); multiplying by 2^k + 2^(-k) gives 2 x 2^(-(k-1)^2) - 2 x 2^(-(k+1)^2).", "Summing over k >= 1 telescopes to 2(2^0 + 2^(-1)) = 3."],
  "A direct computer sum gives 3.0000.",
  "Getting the block for k wrong by one at either end.")

q(A + "2003-A3", "Find the smallest value of |sin x + cos x + tan x + cot x + sec x + csc x| over real x.",
  "2 sqrt 2 - 1",
  "Write everything in terms of t = sin x + cos x.",
  ["sin x cos x = (t^2 - 1)/2, tan x + cot x = 1/(sin x cos x) and sec x + csc x = t/(sin x cos x).", "The expression is t + 2(1 + t)/(t^2 - 1) = t + 2/(t - 1), with t in [-sqrt 2, sqrt 2], t not +-1.", "With u = t - 1: for u < 0, u + 2/u <= -2 sqrt 2, so the expression is at most 1 - 2 sqrt 2 (reached at t = 1 - sqrt 2); for u > 0 it is large. Minimum of the absolute value: 2 sqrt 2 - 1."],
  "A fine numerical scan gives 1.828427; 2 sqrt 2 - 1 = 1.828427.",
  "Forgetting that t is limited to [-sqrt 2, sqrt 2].")

q(A + "2004-B5", "Evaluate the limit as x -> 1 from below of the product over n >= 0 of ((1 + x^(n+1))/(1 + x^n))^(x^n).",
  "2/e",
  "Take logs and shift the index (summation by parts).",
  ["The log is the sum of x^n(ln(1 + x^(n+1)) - ln(1 + x^n)); shifting the first part gives (1/x - 1) times the sum over n >= 1 of x^n ln(1 + x^n), minus ln 2.", "(1 - x) times the sum of x^n ln(1 + x^n) is a Riemann sum for the integral of ln(1 + t) from 0 to 1, which is 2 ln 2 - 1.", "The log tends to 2 ln 2 - 1 - ln 2 = ln 2 - 1, so the limit is 2/e."],
  "At x = 0.9999 the product is 0.73575; 2/e = 0.73576.",
  "Plugging in x = 1 directly, which makes every factor 1.")
