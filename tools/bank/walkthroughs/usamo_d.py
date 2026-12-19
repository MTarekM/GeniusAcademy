"""USAMO 1984-1987: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1984-P1", "Two roots of x^4 - 18x^3 + kx^2 + 200x - 1984 = 0 have product -32. Find k.",
  "86",
  "Split the quartic into two quadratics, one for each pair of roots.",
  ["All four roots multiply to -1984, so the other pair multiplies to 62: the quartic is (x^2 + ax - 32)(x^2 + bx + 62).", "Matching x^3 and x: a + b = -18 and 62a - 32b = 200, so b = -14, a = -4.", "Matching x^2: k = -32 + 62 + ab = 30 + 56 = 86."],
  "With k = 86 the roots are -4, 8 and 7 +- sqrt 13 i, and -4 x 8 = -32.",
  "Using -62 for the second product by getting the sign of the constant term wrong.")

q(A + "1984-P2", "(i) For which n is there a set of n distinct positive integers such that the geometric mean of every subset is an integer? (ii) Is there an infinite set with this property?",
  "(i) Every n; (ii) no",
  "Use high powers of distinct primes for (i); for (ii) compare two subsets that differ in one element.",
  ["(i) Take n different primes, each raised to the power n!. A subset of size m has geometric mean equal to a product of primes to the power n!/m, a whole number since m <= n.", "(ii) Suppose S is infinite and a, b are in S. For any m, add the same m - 1 other elements to a and to b; both geometric means are integers, so (a/b)^(1/m) is rational for every m.", "Then each prime's power in a/b must be divisible by every m, so it is 0 and a = b, a contradiction."],
  "n = 2: {2^2, 3^2} = {4, 9} gives means 4, 9 and 6.",
  "In (ii), trying to build the set step by step without noticing the obstruction.")

q(A + "1984-P5", "P has degree 3n, P(0) = P(3) = ... = P(3n) = 2, P(1) = P(4) = ... = 1, P(2) = P(5) = ... = 0, and P(3n + 1) = 730. Find n.",
  "n = 4",
  "A degree-3n polynomial has alternating binomial sum 0 over 3n + 2 consecutive points; evaluate it with cube roots of unity.",
  ["With N = 3n + 1: the sum of (-1)^k C(N, k) P(k) for k = 0..N is 0.", "The values 2, 1, 0 repeat with period 3, so they can be written with w = e^(2 pi i/3); the sums become powers of 1 - w-bar = sqrt 3 e^(i pi/6). This gives P(N) - 1 = -(-1)^N x 2 x 3^(3n/2) x sin(2 pi/3 + N pi/6).", "730 - 1 = 3^6 needs the sine to be +-1/2 and 3^(3n/2) = 3^6, so n = 4 (and the sign checks out)."],
  "Exact interpolation by computer gives P(3n + 1) = 10, -26, -242, 730 for n = 1, 2, 3, 4.",
  "Trying to write P out explicitly for general n.")

q(A + "1985-P1", "Are there distinct positive integers x_1, ..., x_1985 and integers y, z with sum of x_i^2 = y^3 and sum of x_i^3 = z^2?",
  "Yes",
  "Scale the numbers 1, 2, ..., 1985 by a well-chosen factor.",
  ["Let A = 1^2 + ... + 1985^2 and B = 1 + ... + 1985, and try x_i = c i.", "Then the sum of squares is c^2 A and the sum of cubes is c^3 B^2 (since 1^3 + ... + n^3 = (1 + ... + n)^2).", "c = A^4 works: c^2 A = A^9 is a cube and c^3 B^2 = (A^6 B)^2 is a square."],
  "The same trick with n = 2: A = 5, c = 625: 625^2 x 5 = 5^9 = 125^3 and 625^3 x 9 = (5^6 x 3)^2.",
  "Looking for a clever small example instead of scaling.")

q(A + "1985-P5", "a_1, a_2, ... is a non-decreasing sequence of positive integers and b_m is the least n with a_n >= m. If a_19 = 85, find the largest possible value of a_1 + ... + a_19 + b_1 + ... + b_85.",
  "1700 (the sum is always 1700)",
  "Count the cells of a staircase picture in two ways.",
  ["b_m = 1 + (number of i with a_i < m).", "Adding over m = 1..85: the sum of b_m is 85 plus, for each i, the number of m <= 85 above a_i, which is 85 - a_i.", "So the sum of b's is 85 + 19 x 85 - (a_1 + ... + a_19), and the total is always 20 x 85 = 1700."],
  "All a_i = 85: a's add to 1615 and every b_m = 1, giving 85; total 1700.",
  "Trying to maximise by choosing a clever sequence when the sum never changes.")

q(A + "1986-P3", "Find the smallest n > 1 for which the root mean square of 1, 2, ..., n is a whole number.",
  "337",
  "The condition is (n + 1)(2n + 1) = 6k^2, and the two factors share no common factor.",
  ["The mean of the squares is (n + 1)(2n + 1)/6, so we need (n + 1)(2n + 1) = 6k^2. 2n + 1 is odd and coprime to n + 1.", "So either n + 1 = 2a^2, 2n + 1 = 3b^2, or n + 1 = 6a^2, 2n + 1 = b^2. The second gives b^2 = 12a^2 - 1, impossible mod 3.", "The first gives (2a)^2 - 3b^2 = 1, a Pell equation with solutions 2, 7, 26, 97, ... for 2a; the first even one after 2 is 26, so a = 13 and n = 2 x 169 - 1 = 337."],
  "(338 x 675)/6 = 38025 = 195^2.",
  "Missing that 2a must be even, which skips 7 and 97.")

q(A + "1987-P1", "Find all non-zero integers m, n with (m^2 + n)(m + n^2) = (m - n)^3.",
  "(m, n) = (-1, -1), (8, -10), (9, -6), (9, -21)",
  "After expanding, it is a quadratic in n; its discriminant must be a square.",
  ["Expanding and cancelling m^3 leaves n(2n^2 + (m^2 - 3m)n + 3m^2 + m) = 0, and n is not 0.", "The discriminant of 2n^2 + (m^2 - 3m)n + 3m^2 + m is m(m - 8)(m + 1)^2, so m(m - 8) must be a square (or m = -1). (m - 4)^2 - 16 = square leaves m = -1, 8, 9 (m = 0 is excluded).", "Solving: m = -1 gives n = -1; m = 8 gives n = -10; m = 9 gives n = -6 or -21."],
  "A computer search over |m|, |n| <= 300 finds exactly these four pairs.",
  "Dividing by m - n or similar without checking it is non-zero.")
