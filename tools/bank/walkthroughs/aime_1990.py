"""AIME 1990: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 4, 8 and 12 are missing from our source and stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1990-Q"

q(A + "1", "The list 2, 3, 5, 6, 7, 10, 11, ... contains every positive integer that is neither a perfect square nor a perfect cube. Find its 500th term.",
  "528",
  "Count how many numbers up to m are left after removing squares and cubes.",
  ["Up to 528: 22 squares (22^2 = 484), 8 cubes (8^3 = 512), and 2 numbers counted twice (1 and 64).", "528 - 22 - 8 + 2 = 500, and 528 itself is neither a square nor a cube.", "So the 500th term is 528."],
  "529 = 23^2 is the next square, just after 528.",
  "Forgetting to add back the sixth powers 1 and 64.")

q(A + "2", "Find (52 + 6 sqrt 43)^(3/2) - (52 - 6 sqrt 43)^(3/2).",
  "828",
  "52 +/- 6 sqrt 43 is a perfect square: (sqrt 43 +/- 3)^2.",
  ["So the expression is (sqrt 43 + 3)^3 - (sqrt 43 - 3)^3.", "Expanding, the odd powers of 3 double: 2(3 x 43 x 3 + 27) = 2 x 414.", "Answer 828."],
  "Numerically 827.99999..., matching 828.",
  "Taking the square root of 52 alone.")

q(A + "3", "P1 is a regular r-gon and P2 a regular s-gon with r >= s >= 3, and each interior angle of P1 is 59/58 of each interior angle of P2. Find the largest possible s.",
  "117",
  "Interior angle of an n-gon is 180(n - 2)/n.",
  ["58(r - 2)/r = 59(s - 2)/s rearranges to r = 118s/(118 - s).", "r must be positive, so s < 118.", "s = 117 gives r = 118 x 117, a valid r-gon, so s = 117."],
  "As r grows the angle ratio approaches 180/(angle of P2), which allows s up to 117.",
  "Assuming s and r must be close in size.")

q(A + "5", "n is the smallest multiple of 75 with exactly 75 divisors. Find n/75.",
  "432",
  "75 divisors means the exponents plus 1 multiply to 75 = 3 x 5 x 5.",
  ["n must contain 3 and 5^2. Using only the primes 3 and 5 would need exponents like 24 and 2, which is huge, so use 2, 3 and 5 with exponents 4, 4, 2 in some order.", "Put the big exponents on the small primes, keeping at least 2 on 5: 2^4 x 3^4 x 5^2 = 32400.", "n/75 = 432."],
  "32400 has (4 + 1)(4 + 1)(2 + 1) = 75 divisors and is 75 x 432.",
  "Putting the largest exponent on 5.")

q(A + "6", "On May 1 a biologist tags 60 fish. On Sept 1 she samples 70 fish and finds 3 tagged. She assumes 25% of the May fish have left, 40% of the September fish are new, and the sample is representative. How many fish were in the lake on May 1?",
  "840",
  "Only the May fish in the sample can be tagged.",
  ["40% of the 70 sampled fish are new, so 42 are May fish, 3 of them tagged.", "Tagged fish are spread evenly among the May fish still present, so 60/N = 3/42.", "N = 840."],
  "The 25% loss affects tagged and untagged May fish equally, so it cancels.",
  "Using 3/70 instead of 3/42.")

q(A + "7", "Triangle PQR has P = (-8, 5), Q = (-15, -19), R = (1, -7). The bisector of angle P is ax + 2y + c = 0. Find a + c.",
  "89",
  "Add unit vectors along PQ and PR to get the bisector's direction.",
  ["PQ = (-7, -24) has length 25; PR = (9, -12) has length 15.", "Unit sum: (-7/25 + 9/15, -24/25 - 12/15) = (8/25, -44/25), direction (2, -11).", "Line through (-8, 5) with slope -11/2: 11x + 2y + 78 = 0, so a + c = 89."],
  "Check: 11(-8) + 2(5) + 78 = 0.",
  "Bisecting the segment QR instead of the angle.")

q(A + "9", "A fair coin is tossed 10 times. The probability that heads never come up twice in a row is i/j in lowest terms. Find i + j.",
  "73",
  "Count good sequences with a Fibonacci recursion.",
  ["A good sequence of length n ends in T (any good sequence of length n - 1 before it) or in TH (any of length n - 2).", "Counts: 2, 3, 5, 8, ..., reaching 144 for length 10.", "144/1024 = 9/64, so i + j = 73."],
  "Length 2: TT, TH, HT, so 3, as the recursion says.",
  "Forgetting that the probability needs dividing by 2^10.")

q(A + "10", "A is the set of 18th roots of 1 and B the set of 48th roots of 1. How many different products zw (z in A, w in B) are there?",
  "144",
  "Every product is a root of 1 of order dividing lcm(18, 48).",
  ["lcm(18, 48) = 144, so every product is a 144th root of 1.", "e^(2 pi i/18) times e^(2 pi i/48) reaches a primitive 144th root, and its powers give all 144.", "So C has 144 elements."],
  "18 x 48 = 864 products collapse to 144 values.",
  "Multiplying 18 by 48.")

q(A + "11", "6! = 8 x 9 x 10. Find the largest n for which n! is a product of n - 3 consecutive positive integers.",
  "23",
  "Write the product as (k + n - 3)!/k!.",
  ["Setting it equal to n! gives (n + 1)(n + 2)...(n + k - 3) = k!.", "With k = 4: n + 1 = 24, so n = 23. Larger k needs k - 3 numbers above n to multiply to k!, which forces n smaller.", "Largest n = 23."],
  "5 x 6 x ... x 24 (20 numbers) = 24!/4! = 23!.",
  "Not noticing k = 4 gives the biggest n.")

q(A + "13", "T = {9^k : 0 <= k <= 4000}. 9^4000 has 3817 digits and starts with 9. How many elements of T start with 9?",
  "184",
  "Multiplying by 9 adds a digit unless the result starts with 9.",
  ["Going from 9^0 = 1 (1 digit) to 9^4000 (3817 digits) takes 4000 steps but adds only 3816 digits.", "The 184 steps that add no digit are exactly the ones landing on a number starting with 9.", "So 184 elements start with 9."],
  "Direct computation of all 4001 powers gives 184.",
  "Using 3817 instead of 3816 digits added.")

q(A + "14", "Rectangle ABCD has AB = 12 sqrt 3 and BC = 13 sqrt 3, with diagonals meeting at P. Triangle ABP is cut out, AP is joined to BP, and the rest is folded along CP and DP into a pyramid with all faces isosceles. Find its volume.",
  "594",
  "P becomes the apex, equally far from the three base corners.",
  ["The base is triangle C, D and the joined A = B, with sides 12 sqrt 3, 13 sqrt 3, 13 sqrt 3; its area is 18 sqrt 133.", "PC = PD = PA = half the diagonal, sqrt 939/2, so P sits above the base's circumcentre at height 99/sqrt 133.", "Volume = (1/3)(18 sqrt 133)(99/sqrt 133) = 594."],
  "A numerical computation of the same steps gives 594.0.",
  "Using the rectangle's area as the base.")

q(A + "15", "Real a, b, x, y satisfy ax + by = 3, ax^2 + by^2 = 7, ax^3 + by^3 = 16, ax^4 + by^4 = 42. Find ax^5 + by^5.",
  "20",
  "s_n = a x^n + b y^n follows a fixed rule s_(n+2) = p s_(n+1) + q s_n.",
  ["16 = 7p + 3q and 42 = 16p + 7q.", "Solving: p = -14, q = 38.", "s_5 = -14 x 42 + 38 x 16 = 20."],
  "The same rule gives 42 = -14 x 16 + 38 x 7 = -224 + 266.",
  "Expecting the values to keep growing.")
