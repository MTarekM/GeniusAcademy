"""Putnam 1985-2003, second set: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "1985-A3", "Fix a real d. For each m >= 0 let a_m(0) = d/2^m and a_m(j + 1) = a_m(j)^2 + 2a_m(j). Find the limit of a_n(n) as n -> infinity.",
  "e^d - 1",
  "Add 1: the rule becomes squaring.",
  ["a(j + 1) + 1 = (a(j) + 1)^2, so a_m(j) + 1 = (1 + d/2^m)^(2^j).", "So a_n(n) = (1 + d/2^n)^(2^n) - 1.", "With N = 2^n this is (1 + d/N)^N - 1, which tends to e^d - 1."],
  "For d = 0.7 and n = 30 a computer gives 1.0137527, and e^0.7 - 1 = 1.0137527.",
  "Missing the +1 trick and trying to expand the squares.")

q(A + "1985-A4", "a_1 = 3 and a_(i+1) = 3^(a_i). Which two-digit endings 00 to 99 occur for infinitely many a_i?",
  "Only 87",
  "Work down the chain of remainders: mod 4, then mod 20, then mod 100.",
  ["Every a_i is an odd power of 3, and 3^odd leaves remainder 3 on division by 4.", "Powers of 3 repeat every 4 steps mod 20, so a_i = 3^(a_(i-1)) is 3^3 = 27, i.e. 7, mod 20 (from i = 2 on).", "Powers of 3 repeat every 20 steps mod 100, so a_i = 3^(a_(i-1)) ends like 3^7 = 2187: always 87 from a_3 on."],
  "a_3 = 3^27 = 7625597484987 ends in 87.",
  "Reducing the exponent mod 100 instead of mod 20.")

q(A + "1985-B1", "Find the smallest number k of non-zero coefficients a polynomial (x - m_1)...(x - m_5) with distinct integers m_i can have, and integers that achieve it.",
  "k = 3, for example m = -2, -1, 0, 1, 2",
  "Show 2 terms is impossible, then find a symmetric example.",
  ["With 2 terms, p = x^5 + c x^j = x^j(x^(5-j) + c). Distinct roots force j <= 1, and x^4 + c or x^5 + c has at most 2 real roots, so at most 3 distinct roots in all. With 1 term, p = x^5. So k >= 3.", "Symmetric roots kill the even powers: (x + 2)(x + 1)x(x - 1)(x - 2) = x(x^2 - 1)(x^2 - 4).", "That is x^5 - 5x^3 + 4x: 3 non-zero coefficients."],
  "A computer search over all choices from -6 to 6 finds nothing with fewer than 3.",
  "Forgetting that the roots must be distinct integers, not just real.")

q(A + "1985-B2", "f_0(x) = 1, f_n(0) = 0 for n >= 1, and the derivative of f_(n+1)(x) is (n + 1) f_n(x + 1). Factor f_100(1) into prime powers.",
  "101^99",
  "Compute a few f_n and guess f_n(x) = x(x + n)^(n-1).",
  ["f_1 = x, f_2 = x(x + 2), suggesting f_n(x) = x(x + n)^(n-1).", "Check: the derivative of x(x + n + 1)^n is (x + n + 1)^(n-1)(n + 1)(x + 1), which equals (n + 1) f_n(x + 1); and f_n(0) = 0. So the guess is right.", "f_100(1) = 1 x 101^99, and 101 is prime."],
  "The formula also passes a numerical derivative check for n = 0 to 5.",
  "Integrating without using f_n(0) = 0 to fix the constant.")

q(A + "1985-B5", "Evaluate the integral from 0 to infinity of t^(-1/2) e^(-1985(t + 1/t)) dt, given that the integral of e^(-x^2) over the real line is sqrt pi.",
  "sqrt(pi/1985) e^(-3970)",
  "Substitute t = s^2 and complete the square: s^2 + 1/s^2 = (s - 1/s)^2 + 2.",
  ["With k = 1985 and t = s^2 the integral is 2 e^(-2k) J, where J is the integral of e^(-k(s - 1/s)^2) over s > 0.", "s -> 1/s shows J also equals the same integral with an extra factor 1/s^2; averaging, J = (1/2) times the integral of e^(-k(s - 1/s)^2)(1 + 1/s^2) ds.", "Now u = s - 1/s runs over all reals with du = (1 + 1/s^2) ds, so J = (1/2) sqrt(pi/k). The answer is sqrt(pi/k) e^(-2k)."],
  "With 5 in place of 1985 numerical integration matches sqrt(pi/5) e^(-10) to 10 digits.",
  "Losing the factor 2 from dt = 2s ds.")

q(A + "1986-A2", "What is the last digit of the floor of 10^20000/(10^100 + 3)?",
  "3",
  "With N = 10^100 the top is N^200, and N^200 - 3^200 divides by N + 3.",
  ["N is -3 modulo N + 3, so N^200 - 3^200 = (N + 3)Q for a whole number Q.", "3^200 is less than N + 3, so the floor is exactly Q.", "N^200 - 3^200 ends in 9 (3^200 ends in 1) and N + 3 ends in 3, so 3Q ends in 9 and Q ends in 3."],
  "Python's exact integer division gives last digit 3.",
  "Using a decimal approximation, which cannot see the last digit.")

q(A + "1987-A2", "Write 1, 2, 3, ... one after another as a string of digits. f(n) is the number of digits of the number that contains the 10^n-th digit (f(2) = 2). Find f(1987).",
  "1984",
  "Count the digits used by all numbers with at most m digits.",
  ["Numbers with exactly j digits use 9j 10^(j-1) digits, so up to m digits uses about m 10^m digits (exactly ((9m - 1)10^m + 1)/9).", "m = 1983 uses about 1.98 x 10^1986, less than 10^1987.", "m = 1984 uses about 1.98 x 10^1987, which passes 10^1987. So f(1987) = 1984."],
  "An exact big-number count gives 1984.",
  "Answering 1987 by assuming the digit count matches the exponent.")

q(A + "1988-A3", "For which real x does the sum over n >= 1 of ((1/n) csc(1/n) - 1)^x converge?",
  "x > 1/2",
  "Find how fast the base goes to 0.",
  ["For small y, csc y = 1/y + y/6 + ..., so y csc y - 1 is about y^2/6.", "With y = 1/n the base is about 1/(6n^2), so the terms behave like (6n^2)^(-x).", "That sum converges exactly when 2x > 1."],
  "At n = 100 the base is 1.6667 x 10^(-5), and 1/(6 x 100^2) = 1.6667 x 10^(-5).",
  "Thinking the base is about 1/n, which gives x > 1.")

q(A + "1989-A2", "For positive a and b, evaluate the double integral over 0 <= x <= a, 0 <= y <= b of e^(max(b^2 x^2, a^2 y^2)).",
  "(e^(a^2 b^2) - 1)/(ab)",
  "The diagonal bx = ay splits the rectangle into two halves with a simple integrand each.",
  ["Where bx >= ay the integrand is e^(b^2 x^2); for each x, y runs from 0 to bx/a.", "That half is the integral from 0 to a of (bx/a) e^(b^2 x^2) dx = (e^(a^2 b^2) - 1)/(2ab).", "The other half gives the same by symmetry, so the total is (e^(a^2 b^2) - 1)/(ab)."],
  "With a = 1.3, b = 0.7 numerical integration gives 1.41645 both ways.",
  "Integrating e^(b^2 x^2) in x first, which has no simple antiderivative.")

q(A + "1990-A1", "T_0 = 2, T_1 = 3, T_2 = 6 and T_n = (n + 4)T_(n-1) - 4n T_(n-2) + (4n - 8)T_(n-3). Write T_n as a sum of two well-known sequences.",
  "T_n = n! + 2^n",
  "Look at the list 2, 3, 6, 14, 40, 152, ...: subtract powers of 2.",
  ["T_n - 2^n gives 1, 1, 2, 6, 24, 120: the factorials.", "Both 2^n and n! satisfy the recurrence: for 2^n the right side is 2^(n-3)(4n + 16 - 8n + 4n - 8) = 2^n; for n! it is (n - 3)!(n - 2)(n^2 - n) = n!.", "The rule is linear and n! + 2^n matches the three starting values, so T_n = n! + 2^n for every n."],
  "A computer check of the recurrence up to n = 11 agrees.",
  "Checking only the listed terms without proving the recurrence holds.")

q(A + "1992-B1", "S is a set of n >= 2 distinct reals and A_S is the set of averages of two different elements. What is the smallest possible size of A_S?",
  "2n - 3",
  "Find a chain of averages that must be different.",
  ["Order s_1 < s_2 < ... < s_n.", "(s_1 + s_2)/2 < (s_1 + s_3)/2 < ... < (s_1 + s_n)/2 < (s_2 + s_n)/2 < ... < (s_(n-1) + s_n)/2 gives (n - 1) + (n - 2) = 2n - 3 different averages.", "S = {1, 2, ..., n} has averages 3/2, 2, 5/2, ..., n - 1/2: exactly 2n - 3 values."],
  "A computer search over small sets gives 1, 3, 5, 7, 9, 11 for n = 2 to 7.",
  "Answering n - 1 by only counting averages with s_1.")

q(A + "1993-A1", "The line y = c cuts y = 2x - 3x^3 twice in the first quadrant. Find c so the region between the y-axis, the line and the curve has the same area as the region above the line and under the curve between the two crossings.",
  "4/9",
  "Equal areas means the signed area between the curve and the line from 0 to the right crossing is 0.",
  ["Let b be the right crossing: 2b - 3b^3 = c.", "Zero signed area: b^2 - (3/4)b^4 - cb = 0. Putting in c gives (9/4)b^4 - b^2 = 0, so b = 2/3.", "c = 2(2/3) - 3(8/27) = 4/3 - 8/9 = 4/9."],
  "With c = 4/9 the signed area from 0 to 2/3 computes to 0.",
  "Setting the two crossing points' areas equal separately with the wrong limits.")

q(A + "1994-B2", "For which real c does some straight line meet the graph of y = x^4 + 9x^3 + cx^2 + 9x + 4 in four distinct points?",
  "c < 243/8",
  "Four crossings are possible exactly when the graph is not convex.",
  ["y'' = 12x^2 + 54x + 2c changes sign exactly when 54^2 > 96c, i.e. c < 243/8.", "If y'' >= 0 everywhere, the curve minus any line is convex and has at most 2 zeros.", "If c < 243/8, take the line through the two inflection points; the difference is 0 there, positive between them (concave there) and goes negative just outside before rising to +infinity, giving 4 crossings."],
  "243/8 = 30.375; for c = 30.4 the second derivative never changes sign.",
  "Looking for a tangent line instead of using the inflection points.")

q(A + "1996-A1", "Find the least A such that any two squares with total area 1 fit (sides parallel, no overlap) in some rectangle of area A.",
  "(1 + sqrt 2)/2",
  "Two side-parallel squares must be separated left-right or up-down.",
  ["With sides a >= b and a^2 + b^2 = 1, the smallest rectangle is (a + b) by a, area a^2 + ab.", "Put a = cos t, b = sin t: a^2 + ab = 1/2 + (cos 2t + sin 2t)/2.", "The worst case is 2t = pi/4, giving 1/2 + sqrt 2/2 = (1 + sqrt 2)/2."],
  "(1 + sqrt 2)/2 is about 1.207, more than the single-square case of area 1.",
  "Answering 1 + sqrt 2/2 by a slip in the last step.")

q(A + "1996-B3", "Arrange 1, 2, ..., n around a circle to make the sum of products of neighbours as large as possible. What is the largest sum?",
  "(2n^3 + 3n^2 - 11n + 18)/6",
  "Big numbers want big neighbours: go up through the odd numbers and back down through the even ones.",
  ["Reversing a stretch of the circle between neighbours a | b ... c | d changes the sum by (a - d)(c - b); in a best circle no such reversal helps.", "That forces the zigzag 1, 3, 5, ..., n, ..., 6, 4, 2, where each k sits next to k - 2 and k + 2 except at the ends.", "Its sum is 1x3 + 2x4 + ... + (n - 2)n plus 1x2 plus (n - 1)n, which simplifies to (2n^3 + 3n^2 - 11n + 18)/6."],
  "A computer search over all arrangements for n = 2 to 8 gives 4, 11, 25, 48, 82, 129, 191, matching the formula.",
  "Putting the numbers in order 1, 2, ..., n, which loses at the wrap-around.")

q(A + "1998-A1", "A cone has base radius 1 and height 3. A cube stands on the base inside the cone with its top corners touching the cone. Find the cube's side.",
  "(9 sqrt 2 - 6)/7",
  "At the cube's top, the cone's radius equals half the diagonal of the top face.",
  ["At height s the cone's radius is 1 - s/3.", "The top face's corners are s sqrt 2/2 from the axis, so s sqrt 2/2 = 1 - s/3.", "s = 6/(3 sqrt 2 + 2) = (9 sqrt 2 - 6)/7."],
  "s = 0.6796; both sides of the equation then equal 0.4806.",
  "Using half the side, s/2, instead of half the diagonal.")

q(A + "1998-B5", "N is the 1998-digit number 111...1. Find the 1000th digit after the decimal point of sqrt N.",
  "1",
  "N = (10^1998 - 1)/9, so sqrt N is just below 10^999/3.",
  ["sqrt N = (10^999/3) sqrt(1 - 10^(-1998)), which is about 10^999/3 - (1/6)10^(-999).", "10^999/3 = 333...3.3333... with 3s forever after the point.", "Subtracting about 0.1666 x 10^(-999) leaves 3s in the first 999 places and then ...1666..., so the 1000th digit is 1."],
  "A 2200-digit computer square root gives 1 in place 1000.",
  "Rounding 10^999/3 and losing the tiny correction.")

q(A + "2001-A2", "Coin k lands heads with probability 1/(2k + 1). Toss coins 1 to n. Find the probability of an odd number of heads.",
  "n/(2n + 1)",
  "Use the product of (1 - 2p_k).",
  ["Multiplying out the product of ((1 - p_k) - p_k) gives P(even) - P(odd).", "1 - 2/(2k + 1) = (2k - 1)/(2k + 1), and the product telescopes to 1/(2n + 1).", "P(odd) = (1 - 1/(2n + 1))/2 = n/(2n + 1)."],
  "Exact fractions for n = 1 to 5 give 1/3, 2/5, 3/7, 4/9, 5/11.",
  "Adding the head probabilities instead of combining them.")

q(A + "2002-B1", "A player hits shot 1 and misses shot 2. After that, each shot is a hit with probability equal to the fraction of shots hit so far. Find the probability of exactly 50 hits in the first 100 shots.",
  "1/99",
  "Guess that after n shots every hit count from 1 to n - 1 is equally likely.",
  ["After 2 shots there is exactly 1 hit, which fits the guess.", "If after n shots each count has chance 1/(n - 1), then k hits after n + 1 shots has chance (1/(n - 1))((k - 1)/n + (n - k)/n) = 1/n. So the guess holds for every n.", "After 100 shots each count 1 to 99 has chance 1/99."],
  "An exact computer calculation gives 1/99.",
  "Treating the shots as independent coin flips.")

q(A + "2003-A1", "How many ways can n be written as a_1 + ... + a_k with a_1 <= a_2 <= ... <= a_k <= a_1 + 1 (any k)?",
  "n",
  "For each number of parts k there is exactly one way.",
  ["All parts are q or q + 1 for some q.", "Given k, divide: n = qk + r with 0 <= r < k. The only choice is k - r parts equal to q and r parts equal to q + 1.", "k can be 1, 2, ..., n, so there are n ways."],
  "n = 4: 4, 2+2, 1+1+2, 1+1+1+1, which is 4 ways.",
  "Counting different orders separately, though the parts are listed in order.")
