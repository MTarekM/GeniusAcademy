"""AIME 1983: our own restatements and step-by-step solutions (answers match the official key and were checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1983-Q"

q(A + "1", "x, y, z are all greater than 1 and w > 0, with log_x w = 24, log_y w = 40 and log_(xyz) w = 12. Find log_z w.",
  "60",
  "Flip the logs: log_w x = 1/24 and so on, and logs of a product add.",
  ["log_w x = 1/24, log_w y = 1/40, log_w(xyz) = 1/12.", "log_w z = 1/12 - 1/24 - 1/40 = (10 - 5 - 3)/120 = 1/60.", "So log_z w = 60."],
  "1/24 + 1/40 + 1/60 = (5 + 3 + 2)/120 = 1/12.",
  "Adding the logs 24 + 40 directly instead of their reciprocals.")

q(A + "2", "f(x) = |x - p| + |x - 15| + |x - p - 15| with 0 < p < 15. Find the smallest value of f(x) for p <= x <= 15.",
  "15",
  "On this interval every absolute value has a known sign.",
  ["x - p >= 0, x - 15 <= 0 and x - p - 15 < 0.", "f(x) = (x - p) + (15 - x) + (p + 15 - x) = 30 - x.", "This decreases, so the minimum is at x = 15: f = 15."],
  "f(15) = (15 - p) + 0 + p = 15 for any p.",
  "Looking for the minimum over all x instead of the given interval.")

q(A + "3", "Find the product of the real roots of x^2 + 18x + 30 = 2 sqrt(x^2 + 18x + 45).",
  "20",
  "Let y = sqrt(x^2 + 18x + 45), so the left side is y^2 - 15.",
  ["y^2 - 15 = 2y gives y = 5 or y = -3; a square root cannot be negative, so y = 5.", "x^2 + 18x + 45 = 25, i.e. x^2 + 18x + 20 = 0.", "Its discriminant 324 - 80 is positive, so both roots are real, with product 20."],
  "Both roots make the square root equal 5, so neither is extra.",
  "Squaring both sides straight away and getting a messy quartic.")

q(A + "4", "A tool is a circle of radius sqrt 50 with a notch: points A and C are on the circle, B is inside, AB = 6 straight down from A, BC = 2 to the right of B, and angle ABC = 90 degrees. Find the square of the distance from B to the centre.",
  "26",
  "Put the centre at the origin and write the coordinates of A and C from B = (a, b).",
  ["A = (a, b + 6) and C = (a + 2, b) are on the circle: a^2 + (b + 6)^2 = 50 and (a + 2)^2 + b^2 = 50.", "Subtracting gives a = 3b + 8; substituting gives b^2 + 6b + 5 = 0, so b = -1 or -5.", "b = -1, a = 5 puts B inside the circle: a^2 + b^2 = 26. (The other choice is outside.)"],
  "A = (5, 5) and C = (7, -1) both have distance squared 50.",
  "Keeping the solution with B outside the circle (74).")

q(A + "5", "Complex x, y have x^2 + y^2 = 7 and x^3 + y^3 = 10. What is the largest real value x + y can take?",
  "4",
  "Work with s = x + y and p = xy.",
  ["x^2 + y^2 = s^2 - 2p = 7, so p = (s^2 - 7)/2.", "x^3 + y^3 = s^3 - 3ps = 10 becomes s^3 - 21s + 20 = 0.", "(s - 1)(s - 4)(s + 5) = 0: the largest is 4."],
  "s = 4: p = 9/2, and 64 - 3(9/2)(4) = 10.",
  "Assuming x and y must be real, which is not required.")

q(A + "6", "Let a_n = 6^n + 8^n. Find the remainder when a_83 is divided by 49.",
  "35",
  "Write 6 = 7 - 1 and 8 = 7 + 1, and keep binomial terms below 7^2.",
  ["(7 - 1)^83 is -1 + 83 x 7 modulo 49, and (7 + 1)^83 is 1 + 83 x 7 modulo 49.", "The sum is 2 x 581 = 1162.", "1162 = 23 x 49 + 35, so the remainder is 35."],
  "Fast modular power by computer gives 35.",
  "Using only the -1 and +1 terms, which cancel to 0.")

q(A + "7", "Three of 25 knights at a round table are chosen at random. The probability that at least two of them were neighbours is a fraction in lowest terms. Find numerator + denominator.",
  "57",
  "Count the choices where no two are neighbours and subtract.",
  ["Choosing 3 of 25 seats in a circle with no two adjacent: (25/22) x C(22, 3) = 1750 ways.", "All choices: C(25, 3) = 2300.", "P = 550/2300 = 11/46, so 11 + 46 = 57."],
  "Direct count: 25 x 21 (exactly one adjacent pair) + 25 (three in a row) = 550.",
  "Counting the seats in a line instead of a circle.")

q(A + "8", "What is the largest two-digit prime factor of C(200, 100)?",
  "61",
  "Count how many times a prime p divides 200!/(100! 100!).",
  ["For 50 < p <= 66: 200! has 3 factors of p and each 100! has 1, leaving 1.", "For 67 <= p < 100: 200! has 2 and the two 100!s have 2, leaving 0.", "The largest prime up to 66 is 61."],
  "61 x 3 = 183 <= 200 and 61 x 2 = 122 > 100, as needed.",
  "Choosing 97 because it is the largest two-digit prime.")

q(A + "9", "Find the minimum of (9x^2 sin^2 x + 4)/(x sin x) for 0 < x < pi.",
  "12",
  "Let t = x sin x, which is positive here.",
  ["The expression is 9t + 4/t.", "By AM-GM, 9t + 4/t >= 2 sqrt 36 = 12, with equality at t = 2/3.", "x sin x takes the value 2/3 on (0, pi) (it rises from 0 to about 1.8), so 12 is reached."],
  "At t = 2/3: 6 + 6 = 12.",
  "Forgetting to check that t = 2/3 can actually happen.")

q(A + "10", "How many 4-digit numbers start with 1 and have exactly two identical digits (like 1447, 1005, 1231)?",
  "432",
  "Split by whether the repeated digit is the 1.",
  ["The repeated digit is 1: put the second 1 in one of 3 places and fill the other two with different non-1 digits: 3 x 9 x 8 = 216.", "The repeated digit is not 1: choose it (9 ways), choose its 2 places among 3 (3 ways), and fill the last place with a digit not 1 and not it (8 ways): 216.", "Total 432."],
  "A computer count of 1000 to 1999 gives 432.",
  "Allowing two pairs, like 1221, which has two repeated digits.")

q(A + "11", "A solid has a square base of side s; its top edge is parallel to the base with length 2s, and all other edges have length s. With s = 6 sqrt 2, find its volume.",
  "288",
  "Two copies of this solid make a regular tetrahedron of edge 2s.",
  ["Extend the slanted edges below the base: they meet to form a regular tetrahedron with edge 2s, cut in half by the base plane.", "Regular tetrahedron volume: a^3/(6 sqrt 2) with a = 12 sqrt 2: (12 sqrt 2)^3/(6 sqrt 2) = 576.", "The solid is half: 288."],
  "(12 sqrt 2)^3 = 3456 sqrt 2, and 3456 sqrt 2/(6 sqrt 2) = 576.",
  "Treating the solid as a prism.")

q(A + "12", "Diameter AB of a circle is a two-digit integer; reversing its digits gives the length of a chord CD perpendicular to AB. The distance from their crossing point H to the centre O is a positive rational. Find AB.",
  "65",
  "Use the right triangle with hypotenuse the radius.",
  ["With AB = 10a + b and CD = 10b + a: OH^2 = ((10a + b)/2)^2 - ((10b + a)/2)^2 = 99(a - b)(a + b)/4.", "For OH to be rational, 11(a - b)(a + b) must be a perfect square, so a + b = 11 and a - b is a square: 1.", "a = 6, b = 5: AB = 65."],
  "OH^2 = 99 x 11/4 = 1089/4, so OH = 33/2.",
  "Forgetting the 11 in 99 and trying a - b = 4.")

q(A + "13", "For each nonempty subset of {1, ..., 7}, list it in decreasing order and alternately add and subtract (largest first). Find the total of all these alternating sums.",
  "448",
  "Pair each subset without 7 with the same subset plus 7.",
  ["Adding 7 at the front flips every other sign, so the two alternating sums add to 7.", "There are 2^6 = 64 such pairs (the subset {7} pairs with the empty set).", "Total 64 x 7 = 448."],
  "For n = 2: {1}, {2}, {2, 1} give 1 + 2 + 1 = 4 = 2 x 2.",
  "Forgetting the pair formed by {7} and the empty set.")

q(A + "14", "Circles of radius 8 and 6 have centres 12 apart and meet at P. A line through P cuts chords QP (in the first circle) and PR (in the second) of equal length. Find QP^2.",
  "130",
  "The midpoints of the two chords are the feet of perpendiculars from the centres.",
  ["Put the centres at (0, 0) and (12, 0); then P = (43/6, sqrt 455/6).", "Equal chords on opposite sides of P mean P is the midpoint of the feet; so the line is perpendicular to the segment from P to the midpoint (6, 0) of the centres.", "Then QP^2 = 4 x (64 - distance^2 from (0,0) to the line), which works out to 130."],
  "A numerical search over line directions gives 130.0.",
  "Assuming the line is perpendicular to the line of centres.")

q(A + "15", "In a circle of radius 5, chord BC has length 6 and bisects chord AD, and AD is the only chord from A that BC bisects. B is on minor arc AD. The sine of the central angle of arc AB is m/n in lowest terms. Find mn.",
  "175",
  "The midpoints of chords from A lie on the circle with diameter OA; BC must just touch it.",
  ["Put A = (-5, 0): the midpoint circle has centre (-2.5, 0) and radius 2.5. BC is at distance 4 from O (half-chord 3).", "Tangency gives the line -0.6x + 0.8y = 4, which meets the big circle at (-4.8, 1.4) and (0, 5). B = (-4.8, 1.4).", "cos(angle AOB) = 24/25, so sin = 7/25 and mn = 175."],
  "(-4.8)^2 + 1.4^2 = 25 and the distance from B to C is 6.",
  "Missing that 'only one chord' means tangency.")
