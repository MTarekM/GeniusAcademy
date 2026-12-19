"""Putnam 1991-2022, more problems with a clear final answer: our own restatements and solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "1991-B5", "p is an odd prime. How many residues mod p are both a square x^2 and of the form y^2 + 1?",
  "(p + 3)/4 if p leaves remainder 1 on division by 4; (p + 1)/4 if it leaves remainder 3",
  "Count the solutions of x^2 - y^2 = 1 two ways.",
  ["(x - y)(x + y) = 1 has exactly p - 1 solutions: pick x - y = u (any non-zero u), then x + y = 1/u.", "Each good residue t gives 4 pairs (+-x, +-y), except t = 1 (x = +-1, y = 0: 2 pairs) and t = 0, which is good only when -1 is a square (2 pairs).", "-1 is a square exactly when p = 1 mod 4. So p - 1 = 4(N - 2) + 4 gives N = (p + 3)/4 then, and p - 1 = 4(N - 1) + 2 gives N = (p + 1)/4 otherwise."],
  "Direct counts: p = 5, 7, 11, 13 give 2, 2, 3, 4.",
  "Forgetting that 0 = 0^2 counts as a square.")

q(A + "1994-A2", "In the first quadrant, region 1 lies between the x-axis, the line y = x/2 and the ellipse x^2/9 + y^2 = 1; region 2 lies between the y-axis, the line y = mx and the same ellipse. Find m > 0 making the areas equal.",
  "2/9",
  "Shrink x by a factor 3 to turn the ellipse into a circle; areas all shrink by the same factor.",
  ["With u = x/3 the ellipse becomes the unit circle and y = x/2 becomes y = 3u/2, a ray at angle a with tan a = 3/2.", "y = mx becomes y = 3mu, a ray at angle b; region 2 is the sector between that ray and the y-axis, of angle pi/2 - b.", "Equal sectors need a = pi/2 - b, so tan b = 2/3, 3m = 2/3 and m = 2/9."],
  "Each area is (3/2) arctan(3/2), about 1.474; a random-point estimate agrees.",
  "Answering m = 2 by matching the slopes instead of the angles.")

q(A + "1997-A3", "Evaluate the integral over x > 0 of (x - x^3/2 + x^5/(2x4) - x^7/(2x4x6) + ...)(1 + x^2/2^2 + x^4/(2^2 4^2) + x^6/(2^2 4^2 6^2) + ...).",
  "sqrt e",
  "The first series is x e^(-x^2/2); integrate the second one term by term.",
  ["x - x^3/2 + x^5/8 - ... = x e^(-x^2/2), and the second series is the sum of x^(2k)/(2^k k!)^2.", "The integral of x^(2k+1) e^(-x^2/2) over x > 0 is 2^k k!.", "So the answer is the sum of 2^k k!/(2^k k!)^2 = the sum of 1/(2^k k!) = e^(1/2)."],
  "Numerical integration gives 1.6487213; sqrt e = 1.6487213.",
  "Trying to multiply the two series together first.")

q(A + "1997-B3", "Write 1 + 1/2 + ... + 1/n = p_n/q_n in lowest terms. For which n is q_n not a multiple of 5?",
  "n = 1-4, 20-24, 100-104, 120-124",
  "Split off the terms whose denominator is a multiple of 5.",
  ["H_n = (terms with 5 not dividing m) + (1/5) H_m with m = floor(n/5); the first part has no 5 in its denominator.", "So 5 is missing from q_n exactly when m = 0, or H_m has no 5 below and a 5 on top.", "So m must be 0 or itself an answer whose H_m has 5 on top. Checking those, only m = 4, 20, 24 qualify (H_4 = 25/12), so m is 0, 4, 20 or 24, giving the four blocks of n."],
  "Exact fractions for n up to 700 give exactly these 19 values.",
  "Stopping at n = 24 and missing 100 to 124.")

q(A + "1998-B2", "Given (a, b) with 0 < b < a, find the smallest perimeter of a triangle with one corner at (a, b), one on the x-axis and one on the line y = x.",
  "sqrt(2(a^2 + b^2))",
  "Reflect (a, b) in both lines to straighten the path.",
  ["Reflecting in the x-axis gives (a, -b); reflecting in y = x gives (b, a).", "The perimeter equals a path from (a, -b) to the x-axis point, then the y = x point, then (b, a), so it is at least the straight distance.", "That distance is sqrt((a - b)^2 + (a + b)^2) = sqrt(2(a^2 + b^2)), and the straight line does cross both lines in the right places."],
  "For (3, 1.2) a computer search gives 4.56946; the formula gives 4.56946.",
  "Reflecting in only one line.")

q(A + "1999-B5", "For n >= 3 let t = 2 pi/n and A be the n by n matrix with entries cos(jt + kt). Find det(I + A).",
  "1 - n^2/4",
  "A has rank 2.",
  ["cos(jt + kt) = cos jt cos kt - sin jt sin kt, so A = c c^T - s s^T with c = (cos jt), s = (sin jt).", "For n >= 3, c and s are perpendicular with c.c = s.s = n/2, so A has eigenvalues n/2, -n/2 and 0 (n - 2 times).", "det(I + A) = (1 + n/2)(1 - n/2) = 1 - n^2/4."],
  "Numerical determinants for n = 3 to 8 give -1.25, -3, -5.25, -8, -11.25, -15.",
  "Assuming c.s = 0 also for n = 2, where it fails.")

q(A + "2000-A1", "Positive numbers x_0, x_1, ... add up to A > 0. What values can the sum of their squares take?",
  "Every value strictly between 0 and A^2",
  "The square of the sum is bigger than the sum of squares; geometric sequences fill the gap.",
  ["(sum x_j)^2 = sum x_j^2 + (positive cross terms), so the sum of squares is less than A^2; it is clearly positive.", "Take x_j = A(1 - r)r^j with 0 < r < 1: the sum is A and the sum of squares is A^2 (1 - r)/(1 + r).", "As r runs over (0, 1) that value runs over all of (0, A^2)."],
  "r = 1/3 gives A^2/2, halfway.",
  "Including A^2 itself, which needs a single non-zero term.")

q(A + "2001-B2", "Solve 1/x + 1/(2y) = (x^2 + 3y^2)(3x^2 + y^2) and 1/x - 1/(2y) = 2(y^4 - x^4) in real numbers.",
  "x = (3^(1/5) + 1)/2, y = (3^(1/5) - 1)/2",
  "Add and subtract the equations to find fifth powers of x + y and x - y.",
  ["Adding: 2/x = x^4 + 10x^2y^2 + 5y^4, so x^5 + 10x^3y^2 + 5xy^4 = 2.", "Subtracting: 1/y = 5x^4 + 10x^2y^2 + y^4, so 5x^4y + 10x^2y^3 + y^5 = 1.", "Adding these gives (x + y)^5 = 3 and subtracting gives (x - y)^5 = 1, so x + y = 3^(1/5), x - y = 1."],
  "Putting the values back in, both equations hold to 15 decimal places.",
  "Dividing by x or y before checking they cannot be 0.")

q(A + "2002-A1", "The n-th derivative of 1/(x^k - 1) is P_n(x)/(x^k - 1)^(n+1). Find P_n(1).",
  "(-k)^n n!",
  "Get a rule from P_n to P_(n+1) and set x = 1.",
  ["Differentiating P_n/(x^k - 1)^(n+1) gives P_(n+1) = (x^k - 1)P_n' - (n + 1)k x^(k-1) P_n.", "At x = 1 the first term is 0, so P_(n+1)(1) = -(n + 1)k P_n(1).", "P_0 = 1, so P_n(1) = (-k)^n n!."],
  "k = 2: 1, -2, 8, -48, 384 from the computer, matching the formula.",
  "Losing the factor n + 1 from the power rule.")

q(A + "2005-B1", "Find a non-zero polynomial P(x, y) with P(floor a, floor 2a) = 0 for every real a.",
  "P(x, y) = (y - 2x)(y - 2x - 1)",
  "floor(2a) - 2 floor(a) is always 0 or 1.",
  ["Write a = m + f with m an integer and 0 <= f < 1.", "floor(2a) = 2m + floor(2f), and floor(2f) is 0 or 1.", "So y - 2x is 0 or 1, and the product (y - 2x)(y - 2x - 1) is always 0."],
  "a = 2.7: floor a = 2, floor 2a = 5, and (5 - 4)(5 - 4 - 1) = 0.",
  "Trying y = 2x alone, which fails when the fractional part is at least 1/2.")

q(A + "2005-B2", "Find all positive integers n, k_1, ..., k_n with k_1 + ... + k_n = 5n - 4 and 1/k_1 + ... + 1/k_n = 1.",
  "n = 1: (1); n = 3: (2, 3, 6) in any order; n = 4: (4, 4, 4, 4)",
  "The sum times the sum of reciprocals is at least n^2.",
  ["(sum k)(sum 1/k) >= n^2 gives 5n - 4 >= n^2, so 1 <= n <= 4, with equality (all k equal) at n = 1 and n = 4.", "n = 2: k_1 + k_2 = 6 and k_1 k_2 = 6, which has no whole-number solutions.", "n = 3: the solutions of 1/a + 1/b + 1/c = 1 are (3, 3, 3), (2, 4, 4), (2, 3, 6) with sums 9, 10, 11; only (2, 3, 6) has sum 11."],
  "A computer search for n up to 5 finds exactly these.",
  "Missing the n = 1 case, k_1 = 1.")

q(A + "2006-B6", "k > 1 is an integer, a_0 > 0 and a_(n+1) = a_n + a_n^(-1/k). Find the limit of a_n^(k+1)/n^k.",
  "((k + 1)/k)^k",
  "Track b_n = a_n^((k+1)/k), which grows by a constant step.",
  ["b_(n+1) - b_n is about ((k + 1)/k) a_n^(1/k) times the step a_n^(-1/k), i.e. about (k + 1)/k, and this becomes exact in the limit since a_n -> infinity.", "So b_n/n -> (k + 1)/k.", "a_n^(k+1) = b_n^k, so a_n^(k+1)/n^k -> ((k + 1)/k)^k."],
  "Running the rule a million times with k = 2 gives 2.25001; (3/2)^2 = 2.25.",
  "Looking at a_n itself, which grows like n^(k/(k+1)) and has no simple step.")

q(A + "2011-B2", "S is the set of prime triples (p, q, r) for which px^2 + qx + r = 0 has a rational root. Which primes appear in at least 7 triples?",
  "2 and 5",
  "A rational root needs q^2 - 4pr to be a square.",
  ["q^2 - 4pr = s^2 means ((q - s)/2)((q + s)/2) = pr (q must be odd), so q = pr + 1 or q = p + r; either way one of p, r is 2, and q = 2t + 1 or q = t + 2 where t is the other one.", "2 is in infinitely many triples. An odd prime t gets 2 triples from each true statement among: 2t + 1 prime, t + 2 prime, t - 2 prime, (t - 1)/2 prime (only 1 triple if (t - 1)/2 = 2).", "Reaching 7 needs all four, including t - 2, t, t + 2 all prime, which forces t = 5 (one of three odd numbers in a row is a multiple of 3). t = 5 gives 2 + 2 + 2 + 1 = 7."],
  "A computer count over primes below 400 finds only 2 and 5.",
  "Forgetting the order matters, so (2, 7, 5) and (5, 7, 2) are different triples.")

q(A + "2014-B1", "An over-expansion of N writes N = sum of d_i 10^i with each d_i in 0..10 and leading digit non-zero. Which N have only one over-expansion?",
  "Exactly those with no digit 0 in their usual decimal form",
  "A 0 digit lets you borrow; without 0s every digit is forced.",
  ["If the usual form has a 0 with a non-zero digit just above it, lowering that digit by 1 and writing 10 in the 0's place gives a second over-expansion.", "If no digit is 0, the last digit d_0 must match N mod 10, which is 1..9, so d_0 is forced (only the digit 10 could stand in for 0).", "Repeat with (N - d_0)/10: every digit is forced, so the over-expansion is unique."],
  "A computer count for N below 300 finds exactly the numbers without a 0 digit.",
  "Thinking only round numbers like 10 have a second form; 101 has one too (10 x 10 + 1).")

q(A + "2016-A2", "M(n) is the largest m with C(m, n - 1) > C(m - 1, n). Find the limit of M(n)/n.",
  "(3 + sqrt 5)/2",
  "Divide the two binomial coefficients.",
  ["C(m - 1, n)/C(m, n - 1) = (m - n)(m - n + 1)/(mn).", "So the condition is (m - n)(m - n + 1) < mn. With m = cn and n large this becomes (c - 1)^2 < c.", "c^2 - 3c + 1 < 0 holds up to c = (3 + sqrt 5)/2, which is the limit."],
  "M(2000)/2000 = 2.6175; (3 + sqrt 5)/2 = 2.6180.",
  "Comparing C(m, n) instead of C(m, n - 1).")

q(A + "2016-B4", "A is a 2n by 2n matrix of independent random 0s and 1s (each with probability 1/2). Find the expected value of det(A - A^T).",
  "(2n)!/(4^n n!)",
  "A skew matrix's determinant is the square of its Pfaffian, a sum over pairings.",
  ["B = A - A^T has independent entries above the diagonal, each 1, -1 or 0 with probabilities 1/4, 1/4, 1/2: mean 0 and mean square 1/2.", "det B = Pf(B)^2, and Pf(B) is a signed sum over the (2n - 1)!! ways to pair up 1..2n of products of n entries. Squaring and averaging, cross terms vanish (some entry appears once, mean 0).", "So E = (2n - 1)!! (1/2)^n = (2n)!/(4^n n!)."],
  "n = 2: all 65536 matrices give an average of 3/4, matching 24/32.",
  "Thinking the average is 0 because B is as likely as -B (but det(-B) = det B for even size).")

q(A + "2018-B3", "Find all n < 10^100 with n dividing 2^n, n - 1 dividing 2^n - 1 and n - 2 dividing 2^n - 2.",
  "n = 4, 16, 65536",
  "Use gcd(2^a - 1, 2^b - 1) = 2^gcd(a,b) - 1 three times.",
  ["n | 2^n means n = 2^a. Then 2^a - 1 | 2^n - 1 means a | n = 2^a, so a = 2^b.", "n - 2 | 2^n - 2 means 2^(a-1) - 1 | 2^(n-1) - 1, i.e. a - 1 | 2^a - 1, i.e. 2^b - 1 | 2^(2^b) - 1, i.e. b | 2^b, so b = 2^c.", "n = 2^(2^(2^c)): c = 0, 1, 2 give 4, 16, 65536; c = 3 gives 2^256, which is above 10^100."],
  "A computer check up to 200000 finds 4, 16, 65536.",
  "Including n = 2, where n - 2 = 0.")

q(A + "2021-A2", "g(x) is the limit as r -> 0 of ((x + 1)^(r+1) - x^(r+1))^(1/r). Find the limit of g(x)/x as x -> infinity.",
  "e",
  "At r = 0 the inside is 1, so the limit is e to the derivative.",
  ["(1 + h)^(1/r) with h -> 0 behaves like e^(h/r); here h/r tends to the derivative in r at 0, which is (x + 1) ln(x + 1) - x ln x.", "So g(x) = (x + 1)^(x+1)/x^x and g(x)/x = (1 + 1/x)^(x+1).", "That tends to e."],
  "x = 10^6 gives 2.7182832; e = 2.7182818.",
  "Putting r = 0 straight in and getting 1^infinity.")

q(A + "2022-A4", "X_1, X_2, ... are uniform on [0, 1]. k is the first index with X_k < X_(k+1). Find the expected value of S = X_1/2 + X_2/4 + ... + X_k/2^k.",
  "2 sqrt e - 3",
  "Term i is included exactly when X_1 > X_2 > ... > X_i.",
  ["E[S] = sum over i of E[X_i/2^i, counted only when X_1 > ... > X_i].", "Given X_i = x, the chance that X_1 > ... > X_(i-1) are all above x in falling order is (1 - x)^(i-1)/(i - 1)!; integrating x times that gives 1/(i + 1)!.", "E[S] = sum of 1/(2^i (i + 1)!) = 2(e^(1/2) - 1 - 1/2) = 2 sqrt e - 3."],
  "A simulation of 2 million runs gives 0.2974; 2 sqrt e - 3 = 0.2974.",
  "Forgetting the 1/(i - 1)! for the ordering.")
