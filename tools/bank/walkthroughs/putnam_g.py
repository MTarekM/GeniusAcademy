"""Putnam 2006-2021, harder problems with a clear final answer: our own restatements and solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "2006-A5", "n is odd and theta/pi is irrational. With a_k = tan(theta + k pi/n) for k = 1..n, find (a_1 + ... + a_n)/(a_1 a_2 ... a_n).",
  "n if n leaves remainder 1 on division by 4; -n if it leaves remainder 3",
  "The a_k are the roots of one polynomial: tan(nx) = tan(n theta).",
  ["Each x = theta + k pi/n has tan(nx) = c, where c = tan(n theta). Writing tan(nx) as a ratio of polynomials in t = tan x gives a degree-n polynomial with roots a_1..a_n.", "Its top coefficient is (-1)^((n-1)/2), the next is -cn(-1)^((n-1)/2) and the constant is -c.", "So the sum of roots is cn and the product is c(-1)^((n-1)/2), and their ratio is n(-1)^((n-1)/2)."],
  "With theta = 0.3 the computer gives -3, 5, -7, 9 for n = 3, 5, 7, 9.",
  "Forgetting the sign (-1)^((n-1)/2) from the top coefficient.")

q(A + "2006-A6", "Four points are chosen at random inside a circle. Find the probability they form a convex quadrilateral.",
  "1 - 35/(12 pi^2)",
  "The shape fails to be convex exactly when one point falls inside the triangle of the other three.",
  ["Those four cases (which point is inside) cannot happen together, so P(not convex) = 4 x P(point 4 lies in triangle 123).", "That chance is the average triangle area divided by the disc's area. For a unit disc the average area of a random triangle is 35/(48 pi), a classical integral.", "So P(not convex) = 4 x 35/(48 pi^2) = 35/(12 pi^2), and the answer is 1 - 35/(12 pi^2)."],
  "A simulation of 2 million sets gives 0.7048; the formula gives 0.7045.",
  "Using the answer for a square, 25/36, which depends on the shape.")

q(A + "2006-B1", "The curve x^3 + 3xy + y^3 = 1 holds exactly one equilateral triangle's three corners. Find its area.",
  "3 sqrt 3/2",
  "Factor: the curve is a line plus one extra point.",
  ["x^3 + y^3 - 1 + 3xy = (x + y - 1)(x^2 - xy + y^2 + x + y + 1), and the second factor is 0 only at (-1, -1).", "Three points cannot all be on the line, so one corner is (-1, -1) and the other two are on x + y = 1.", "The height is the distance from (-1, -1) to the line, 3/sqrt 2, so the area is height^2/sqrt 3 = (9/2)/sqrt 3 = 3 sqrt 3/2."],
  "Side = 2 x height/sqrt 3 = sqrt 6, and (sqrt 3/4) x 6 = 3 sqrt 3/2.",
  "Not spotting the factorisation and treating the curve as a smooth cubic.")

q(A + "2007-A3", "The numbers 1, 2, ..., 3k + 1 are written in random order. Find the probability that no running total is a multiple of 3.",
  "k!(k + 1)!/((3k + 1)(2k)!)",
  "Look only at remainders mod 3: k + 1 ones, k twos, k zeros.",
  ["Ignoring the zeros, the running total (mod 3) must go 1, 2, 1, 2, ...: the order must be 1, 1, 2, 1, 2, ..., 1, 2 (starting with 2 would need more 2s than there are). That order has chance k!(k + 1)!/(2k + 1)!.", "Zeros never change the running total, so they can go anywhere except first.", "The first number is not a multiple of 3 with chance (2k + 1)/(3k + 1); multiplying gives k!(k + 1)!/((3k + 1)(2k)!)."],
  "Checking every order: k = 1, 2, 3 give 1/4, 1/14, 1/50.",
  "Forgetting that a multiple of 3 cannot come first.")

q(A + "2007-B3", "x_0 = 1 and x_(n+1) = 3x_n + floor(x_n sqrt 5), so x_1 = 5, x_2 = 26, x_3 = 136. Find x_2007 in closed form.",
  "x_2007 = 2^2006 F_4017 (Fibonacci numbers)",
  "Spot the pattern: 5 = F_5, 26 = 2 F_7, 136 = 4 F_9, 712 = 8 F_11.",
  ["Guess x_n = 2^(n-1) F_(2n+3). With m = 2n + 3 odd, sqrt 5 F_m = L_m + 2|psi|^m (L = Lucas numbers, psi = (1 - sqrt 5)/2).", "So x_n sqrt 5 = 2^(n-1) L_m + (a number below 1), and the floor is 2^(n-1) L_m.", "Then x_(n+1) = 2^(n-1)(3F_m + L_m) = 2^(n-1) x 2F_(m+2) = 2^n F_(2n+5), so the guess holds for every n."],
  "The rule and the formula agree for the first 60 terms by exact computer arithmetic.",
  "Not proving the leftover part is below 1, which is what makes the floor exact.")

q(A + "2009-B3", "A subset S of {1..n} is mediocre if whenever a, b are in S and (a + b)/2 is a whole number, it is in S too. A(n) counts mediocre subsets. For which n is A(n + 2) - 2A(n + 1) + A(n) = 1?",
  "n = 2^k - 1 (n = 1, 3, 7, 15, ...)",
  "The second difference counts mediocre sets running from 1 up to n + 2.",
  ["Shifting a set doesn't change mediocrity, so the second difference equals the number of mediocre sets whose smallest element is 1 and largest is n + 2.", "Such a set turns out to be evenly spaced, with an odd step d dividing n + 1 (an even step would put a missing whole-number average between two neighbours).", "The count is the number of odd divisors of n + 1, which is 1 exactly when n + 1 is a power of 2."],
  "Brute force over all subsets gives the value 1 at n = 1, 3, 7 below 15.",
  "Counting all evenly spaced sets, including even steps.")

q(A + "2009-B4", "A polynomial in x, y is balanced if its average on every circle centred at the origin is 0. What is the dimension of the space of balanced polynomials of degree at most 2009?",
  "2020050",
  "Count all polynomials, then subtract the independent conditions.",
  ["Polynomials of degree at most 2009 form a space of dimension 2011 x 2010/2 = 2021055.", "The average over the circle of radius r is a polynomial in r^2 of degree at most 1004, so being balanced is 1005 conditions, and they are independent because each power (r^2)^k can occur.", "Dimension = 2021055 - 1005 = 2020050."],
  "(x^2 + y^2)^k has average r^(2k), which shows each of the 1005 conditions really bites.",
  "Counting 2010 conditions, one per degree, though odd degrees average to 0 automatically.")

q(A + "2010-B4", "Find all real polynomials p, q with p(x)q(x + 1) - p(x + 1)q(x) = 1.",
  "p = ax + b, q = cx + d with bc - ad = 1",
  "Use the equation at x and at x + 1 to show p and q have zero second difference.",
  ["Writing the equation at x and at x + 1 and subtracting gives (p(x) + p(x + 2)) q(x + 1) = (q(x) + q(x + 2)) p(x + 1).", "p(x + 1) and q(x + 1) share no factor (their combination is 1), so p(x + 1) divides p(x) + p(x + 2); same degree, so p(x) + p(x + 2) = 2p(x + 1). Then p is linear, and so is q.", "For p = ax + b, q = cx + d the left side works out to bc - ad, so the condition is bc - ad = 1."],
  "p = -x, q = 1: (-x)(1) - (-(x + 1))(1) = 1, and here a = -1, b = 0, c = 0, d = 1 gives bc - ad = 0 + 1 = 1.",
  "Forgetting constant p or q are included (a = 0 or c = 0).")

q(A + "2012-A3", "f is continuous on [-1, 1], f(0) = 1, f(x) = ((2 - x^2)/2) f(x^2/(2 - x^2)), and f(x)/sqrt(1 - x) has a finite limit as x -> 1. Find f.",
  "f(x) = sqrt(1 - x^2)",
  "The last condition suggests a square-root shape; try sqrt(1 - x^2).",
  ["Check: 1 - (x^2/(2 - x^2))^2 = 4(1 - x^2)/(2 - x^2)^2, so ((2 - x^2)/2) sqrt of that is sqrt(1 - x^2). It works, with f(0) = 1.", "For any solution, g = f/sqrt(1 - x^2) satisfies g(x) = g(x^2/(2 - x^2)) on (-1, 1).", "Repeating x -> x^2/(2 - x^2) drives x to 0, so by continuity g(x) = g(0) = 1 and f is unique."],
  "The computer finds the two sides of the equation agree to 10^(-15) on [-1, 1].",
  "Trying f(x) = 1 - x^2, which fails the square-root condition at 1.")

q(A + "2014-A4", "X takes non-negative whole-number values with E[X] = 1, E[X^2] = 2, E[X^3] = 5. Find the smallest possible P(X = 0).",
  "1/3",
  "Pick a cubic that is 0 at 1, 2, 3 and positive beyond.",
  ["E[(X - 1)(X - 2)(X - 3)] = E[X^3] - 6E[X^2] + 11E[X] - 6 = 5 - 12 + 11 - 6 = -2.", "For whole numbers, (X - 1)(X - 2)(X - 3) is -6 at 0, 0 at 1, 2, 3 and positive from 4 on. So -2 >= -6 P(X = 0), i.e. P(X = 0) >= 1/3.", "Equality: P(0) = 1/3, P(1) = 1/2, P(3) = 1/6 has the right three moments."],
  "Moments of that example: 1/2 + 3/6 = 1, 1/2 + 9/6 = 2, 1/2 + 27/6 = 5.",
  "Trying distributions by hand without the polynomial trick.")

q(A + "2015-A4", "f(x) = sum of 2^(-n) over the n >= 1 with floor(nx) even. Find the largest L with f(x) >= L for all x in [0, 1).",
  "4/7",
  "The counted n can never be more than 3 apart.",
  ["n = 1 always counts. If x < 1/2, n = 2 counts too, so f >= 3/4.", "If x >= 1/2, floor(nx) rises by 0 or 1 each step and by at least 1 every two steps, so after an even value the next even value comes within 3 steps. The smallest possible sum is then 1/2 + 1/16 + 1/128 + ... = 4/7.", "x just below 2/3 gives even values exactly at n = 1, 4, 7, ..., so f gets as close to 4/7 as we like."],
  "A scan of 10,000 values of x gives a smallest f of 0.571429 = 4/7.",
  "Answering 1/2 from the n = 1 term alone.")

q(A + "2019-A5", "p is an odd prime and q(x) = sum over k = 1..p-1 of a_k x^k with a_k = k^((p-1)/2) mod p. Find the largest n with (x - 1)^n dividing q(x) mod p.",
  "(p - 1)/2",
  "(x - 1)^n divides q exactly when the sums of a_k k^j are 0 mod p for j < n.",
  ["The j-th 'derivative test' at x = 1 is a combination of the sums of k^(j + (p-1)/2) over k = 1..p-1.", "Mod p, the sum of k^r over k = 1..p-1 is 0 unless p - 1 divides r, when it is -1.", "So the tests pass for j < (p - 1)/2 and fail at j = (p - 1)/2, giving n = (p - 1)/2."],
  "Dividing by (x - 1) repeatedly by computer gives 1, 2, 3, 5, 6 for p = 3, 5, 7, 11, 13.",
  "Using ordinary derivatives, which break down mod p for high orders.")

q(A + "2021-A5", "A is the set of n from 1 to 2021 sharing no factor with 2021, and S(j) is the sum of n^j over A. For which j >= 0 is S(j) a multiple of 2021?",
  "All j that are multiples of neither 42 nor 46",
  "2021 = 43 x 47: check each prime separately.",
  ["Mod 43, the numbers in A cover each non-zero remainder 46 times, so S(j) = 46 x (1^j + ... + 42^j) mod 43.", "That power sum is 0 mod 43 unless 42 divides j (then it is -1). Likewise mod 47 the sum is 0 unless 46 divides j.", "So 2021 divides S(j) exactly when 42 does not divide j and 46 does not divide j."],
  "A direct computer check for j below 200 finds the failures 0, 42, 46, 84, 92, ...",
  "Forgetting that j = 0 is a multiple of both.")
