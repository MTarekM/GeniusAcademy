"""Putnam 2014-2018: our own restatements and step-by-step solutions for problems with a clear final answer (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "2014-A2", "A is the n by n matrix with entry 1/min(i, j) in row i, column j. Find det(A).",
  "(-1)^(n-1)/((n - 1)! n!)",
  "Subtract each row from the one above it to create zeros.",
  ["Row i minus row i + 1 (for i < n) is 0 in columns 1 to i and 1/i - 1/(i + 1) = 1/(i(i + 1)) in the later columns. The last row stays 1, 1/2, ..., 1/n.", "Moving the last row to the top (n - 1 swaps) gives a triangular matrix with diagonal 1, 1/(1 x 2), 1/(2 x 3), ..., 1/((n - 1)n).", "det = (-1)^(n-1) times the product of 1/(i(i + 1)) = (-1)^(n-1)/((n - 1)! n!)."],
  "n = 2: det of [[1, 1], [1, 1/2]] = -1/2, matching the formula.",
  "Forgetting the sign from moving the last row.")

q(A + "2014-A3", "a_0 = 5/2 and a_k = a_(k-1)^2 - 2. Find the infinite product of (1 - 1/a_k) for k >= 0.",
  "3/7",
  "a_k = x + 1/x with x = 2^(2^k), since squaring and subtracting 2 squares x.",
  ["1 - 1/a_k = (x^2 - x + 1)/(x^2 + 1) = (x^3 + 1)/((x + 1)(x^2 + 1)).", "Products of (y^(2^k) + 1) for k = 0 to K telescope to (y^(2^(K+1)) - 1)/(y - 1). Use this with y = 8 (top), y = 2 and y = 4 (bottom).", "The ratio tends to (1/7)/((1/1)(1/3)) = 3/7."],
  "The first eight factors already multiply to 0.428571.",
  "Trying to compute the terms, which grow extremely fast.")

q(A + "2014-B2", "f on [1, 3] has -1 <= f <= 1 and integral 0. How large can the integral of f(x)/x be?",
  "ln(4/3)",
  "Put the positive values where 1/x is largest.",
  ["Try g = 1 on [1, 2] and g = -1 on [2, 3]: its integral of g/x is ln 2 - ln(3/2) = ln(4/3).", "For any f: (f - g)(1/x - 1/2) <= 0 everywhere, since f <= g where 1/x > 1/2 and f >= g where 1/x < 1/2.", "Integrating: the integral of f/x minus that of g/x is at most (1/2)(0 - 0) = 0. So ln(4/3) is the maximum."],
  "ln(4/3) is about 0.288.",
  "Using f = 1 everywhere, which breaks the zero-integral rule.")

q(A + "2015-A2", "a_0 = 1, a_1 = 2 and a_n = 4a_(n-1) - a_(n-2). Find an odd prime factor of a_2015.",
  "181",
  "a_n = T_n(2), a Chebyshev polynomial value, so a_(mk) = T_k(a_m).",
  ["For odd k, T_k has only odd powers, so a_m divides a_(mk).", "2015 = 5 x 403 with 403 odd, so a_5 divides a_2015.", "a_5: 1, 2, 7, 26, 97, 362 = 2 x 181. So 181 divides a_2015."],
  "A computer check gives a_2015 modulo 181 = 0.",
  "Checking only small primes like 3 and 7.")

q(A + "2015-A3", "Compute log_2 of the product over a, b from 1 to 2015 of (1 + e^(2 pi i ab/2015)).",
  "13725",
  "For fixed a, the numbers ab modulo 2015 repeat in a simple way.",
  ["With g = gcd(a, 2015) and m = 2015/g, the values e^(2 pi i ab/2015) run over the m-th roots of 1, each g times.", "For odd m, the product of (1 + z) over the m-th roots z is 2 (put x = -1 into x^m - 1). So the inner product is 2^g.", "log_2 total = sum of gcd(a, 2015) = (2 x 5 - 1)(2 x 13 - 1)(2 x 31 - 1) = 9 x 25 x 61 = 13725."],
  "A direct computer sum of gcd(a, 2015) gives 13725.",
  "Treating every inner product as 2.")

q(A + "2015-B4", "T is the set of positive-integer triples (a, b, c) that are sides of a triangle. Find the sum over T of 2^a/(3^b 5^c).",
  "17/21",
  "Use p = b + c - a, q = a + c - b, r = a + b - c: positive, all odd or all even.",
  ["a = (q + r)/2, b = (p + r)/2, c = (p + q)/2, so each term is u^p v^q w^r with u^2 = 1/15, v^2 = 2/5, w^2 = 2/3.", "All odd: (uvw)/((1 - u^2)(1 - v^2)(1 - w^2)) = (2/15)/(14/75) = 5/7. All even: (uvw)^2/(14/75) = 2/21.", "Total 5/7 + 2/21 = 17/21."],
  "A computer sum over sides up to 60 gives 0.8095238.",
  "Forgetting that p, q, r must share parity.")

q(A + "2016-A1", "Find the smallest j such that for every integer polynomial p and every integer k, the j-th derivative p^(j)(k) is divisible by 2016.",
  "8",
  "The j-th derivative of x^m is m!/(m - j)! x^(m - j), a multiple of j!.",
  ["So every p^(j)(k) is a multiple of j!, and p = x^j gives exactly j!.", "We need 2016 = 2^5 x 3^2 x 7 to divide j!.", "7! has only 2^4; 8! = 40320 = 2016 x 20. So j = 8."],
  "8!/2016 = 20.",
  "Stopping at 7 because 7 is the largest prime factor.")

q(A + "2016-A3", "f satisfies f(x) + f(1 - 1/x) = arctan x for all x not 0. Find the integral of f from 0 to 1.",
  "3 pi/8",
  "The map x -> 1 - 1/x cycles with period 3: x, 1 - 1/x, 1/(1 - x).",
  ["Writing the equation at all three points and solving gives f(x) = (arctan x - arctan(1 - 1/x) + arctan(1/(1 - x)))/2.", "On [0, 1]: the integral of arctan x is pi/4 - (ln 2)/2; of arctan(1/(1 - x)) is pi/4 + (ln 2)/2; of arctan(1 - 1/x) is -pi/4.", "Integral of f = (1/2)(3 pi/4) = 3 pi/8."],
  "Numerical integration gives 1.17810 = 3 pi/8.",
  "Using the equation at one point only.")

q(A + "2016-B1", "x_0 = 1 and x_(n+1) = ln(e^(x_n) - x_n). Show the series x_0 + x_1 + ... converges and find its sum.",
  "e - 1",
  "The rule says e^(x_(n+1)) = e^(x_n) - x_n.",
  ["So x_n = e^(x_n) - e^(x_(n+1)), and the partial sums telescope to e - e^(x_(N+1)).", "e^x - x > 1 for x > 0, so all x_n stay positive and keep decreasing; their limit L satisfies L = ln(e^L - L), forcing L = 0.", "The sum is e - e^0 = e - 1."],
  "Adding 200 terms numerically gives 1.71828.",
  "Not checking that x_n tends to 0.")

q(A + "2017-B2", "N can be written as a sum of k consecutive positive integers for k = 2017 but for no other k > 1. What is the smallest possible first term a?",
  "16",
  "Sums of consecutive positive integers match the odd divisors of N.",
  ["Each odd divisor d of N gives one way, with k = min(d, 2N/d) terms; d = 1 gives k = 1.", "Exactly one way besides k = 1 means N = 2017 x 2^e, and it must have 2017 terms, so 2017 < 2N/2017 = 2^(e+1), i.e. e >= 10.", "N = 2017 x 1024 = 2017a + 2017 x 1008 gives a = 16."],
  "A computer check confirms N = 2017 x 1024 has only the 2017-term sum.",
  "Taking e = 0 and getting a negative first term.")

q(A + "2018-A1", "Find all pairs of positive integers (a, b) with 1/a + 1/b = 3/2018.",
  "(673, 1358114), (674, 340033), (1009, 2018), (2018, 1009), (340033, 674), (1358114, 673)",
  "Clear denominators and factor.",
  ["(3a - 2018)(3b - 2018) = 2018^2 = 4 x 1009^2. Both factors must be positive here.", "Each factor is 1 more than a multiple of 3. Divisors 2^i 1009^j of 4 x 1009^2 have this property exactly when i is even (1009 leaves remainder 1).", "d = 1, 4, 1009, 4036, 1009^2, 4 x 1009^2 give a = (d + 2018)/3: 673, 674, 1009, 2018, 340033, 1358114, with b from the partner factor."],
  "1/1009 + 1/2018 = 3/2018.",
  "Missing the pairs where a is the large one.")
