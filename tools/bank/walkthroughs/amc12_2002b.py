"""AMC 12B 2002: our own restatements and student-friendly solutions.

All 25 problems. Answers match the official key; arithmetic was rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2002-Q"

q(A + "1", "The average of 9, 99, 999, …, 999999999 (nine numbers) is a 9-digit number M with all digits different. Which digit is missing from M?",
  "(A) 0",
  "Each number is a power of 10 minus 1, so the sum is easy to write down.",
  ["Sum = (10 + 100 + ⋯ + 10⁹) − 9 = 1111111110 − 9 = 1111111101.", "Divide by 9: M = 123456789, which has no 0."],
  "9 · 123456789 = 1111111101.",
  "Adding the nines column by column and losing track of carries.",
  ["0", "2", "4", "6", "8"])

q(A + "2", "Find (3x − 2)(4x + 1) − (3x − 2)·4x + 1 when x = 4.", "(D) 11",
  "Factor out (3x − 2) from the first two terms before substituting.",
  ["(3x − 2)[(4x + 1) − 4x] + 1 = (3x − 2) + 1 = 3x − 1.", "At x = 4: 11."],
  "Direct substitution: 10 · 17 − 10 · 16 + 1 = 11.",
  "Reading the last +1 as part of the bracket.",
  ["0", "1", "10", "11", "12"])

q(A + "3", "For how many positive integers n is n² − 3n + 2 prime?", "(B) one",
  "Factor it: a prime cannot be the product of two numbers unless one of them is ±1.",
  ["n² − 3n + 2 = (n − 1)(n − 2).", "For it to be prime one factor must be 1 (the product is positive): n = 3 gives 2 · 1 = 2, prime. n = 2 or n = 1 give 0."],
  "n = 4 gives 6 and every larger n gives a product of two numbers above 1.",
  "Forgetting to factor and testing many values.",
  ["none", "one", "two", "more than two, but finitely many", "infinitely many"])

q(A + "4", "n is a positive integer and 1/2 + 1/3 + 1/7 + 1/n is a whole number. Which statement is false?", "(E) n > 84",
  "The first three add to 41/42, just under 1, so 1/n must top it up to exactly 1.",
  ["1/2 + 1/3 + 1/7 = 41/42.", "The total is between 41/42 and 41/42 + 1 < 2, so it must equal 1, giving n = 42.",
   "42 is divisible by 2, 3, 6 and 7, but it is not bigger than 84."],
  "41/42 + 1/42 = 1.",
  "Not checking that the total can only be 1.",
  ["2 divides n", "3 divides n", "6 divides n", "7 divides n", "n > 84"])

q(A + "5", "A pentagon's angles form an increasing arithmetic sequence v, w, x, y, z. Find x.", "(D) 108",
  "In an arithmetic sequence the middle term is the average.",
  ["A pentagon's angles add to 540°.", "x is the average of the five: 540/5 = 108."],
  "Any common difference works, for example 100, 104, 108, 112, 116.",
  "Using 360° (the outside angles) instead of 540°.",
  ["72", "84", "90", "108", "120"])

q(A + "6", "a and b are non-zero, and x² + ax + b = 0 has roots a and b. Find (a, b).", "(C) (1, −2)",
  "Use Vieta: the roots add to −a and multiply to b.",
  ["a + b = −a and ab = b.", "Since b ≠ 0, the second gives a = 1. Then b = −2a = −2."],
  "x² + x − 2 = (x − 1)(x + 2) has roots 1 and −2. Good.",
  "Writing the sum of roots as +a.",
  ["(−2, 1)", "(−1, 2)", "(1, −2)", "(2, −1)", "(4, 4)"])

q(A + "7", "Three consecutive positive integers have product 8 times their sum. Find the sum of their squares.", "(B) 77",
  "Centre them at n: n − 1, n, n + 1. Their sum is 3n.",
  ["(n − 1)n(n + 1) = 24n, so n² − 1 = 24 and n = 5.", "4² + 5² + 6² = 16 + 25 + 36 = 77."],
  "4 · 5 · 6 = 120 = 8 · 15.",
  "Answering the sum (15) or the product (120).",
  ["50", "77", "110", "149", "194"])

q(A + "8", "July of some year has five Mondays. Which day must appear five times in August? (Both months have 31 days.)", "(D) Thursday",
  "A 31-day month has exactly three days of the week that appear five times: the first three days of the month.",
  ["Five Mondays in July means July 1 is a Saturday, Sunday or Monday.",
   "Then August 1 is a Tuesday, Wednesday or Thursday.",
   "August's five-times days are its first three: in every case Thursday is among them."],
  "July 1 a Monday: August starts Thursday (Thu, Fri, Sat appear five times).",
  "Assuming Monday must repeat in August.",
  ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])

q(A + "9", "Positive a, b, c, d form an increasing arithmetic sequence, and a, b, d form a geometric sequence. Find a/d.", "(C) 1/4",
  "Write everything with a and the common difference r.",
  ["b = a + r, d = a + 3r.", "Geometric: (a + r)² = a(a + 3r), so 2ar + r² = 3ar, giving r = a.",
   "So d = 4a and a/d = 1/4."],
  "1, 2, 3, 4: and 1, 2, 4 is geometric.",
  "Dividing by r without noting r > 0 (it is, since the sequence increases).",
  ["1/12", "1/6", "1/4", "1/3", "1/2"])

q(A + "10", "How many different numbers are sums of three different members of {1, 4, 7, 10, 13, 16, 19}?", "(A) 13",
  "Every member is 1 more than a multiple of 3, so the sums are 3 · (something) + 3; just count the possible 'somethings'.",
  ["Members are 3k + 1 for k = 0 to 6.", "Three different k add to anything from 0 + 1 + 2 = 3 to 4 + 5 + 6 = 15, and every value in between occurs.",
   "That is 13 values."],
  "Smallest sum 12, largest 48, step 3: (48 − 12)/3 + 1 = 13.",
  "Counting choices (C(7, 3) = 35) instead of different sums.",
  ["13", "16", "24", "30", "35"])

q(A + "11", "Positive integers A, B, A − B and A + B are all prime. What can be said about their sum?", "(E) it is prime",
  "If A and B were both odd, A − B and A + B would be even, and two different even primes do not exist.",
  ["So one of them is 2. A > B, so B = 2.", "Then A − 2, A, A + 2 are all prime. One of three numbers spaced by 2 is a multiple of 3, so it must be 3: A = 5.",
   "The primes are 5, 2, 3, 7, adding to 17, which is prime."],
  "3, 5, 7 are all prime.",
  "Testing parity of the sum without first finding the primes.",
  ["even", "divisible by 3", "divisible by 5", "divisible by 7", "prime"])

q(A + "12", "For how many integers n is n/(20 − n) a perfect square?", "(D) 4",
  "Set n/(20 − n) = k² and solve for n; n is a whole number only when k² + 1 divides 20.",
  ["n = 20k²/(k² + 1). Since k² and k² + 1 share no factor, k² + 1 must divide 20.",
   "k² + 1 can be 1, 2, 5 or 10, giving k = 0, 1, 2, 3.",
   "n = 0, 10, 16, 18: four values."],
  "18/2 = 9 = 3², 16/4 = 4, 10/10 = 1, 0/20 = 0.",
  "Forgetting that 0 is a square (n = 0).",
  ["1", "2", "3", "4", "10"])

q(A + "13", "18 consecutive positive integers add to a perfect square. What is the smallest such sum?", "(B) 225",
  "Write the sum with the first number a and pull out the factor 9.",
  ["a + (a + 1) + ⋯ + (a + 17) = 18a + 153 = 9(2a + 17).",
   "It is a square when 2a + 17 is a square. 2a + 17 is odd and at least 19, so the smallest is 25.",
   "Sum = 9 · 25 = 225, with a = 4."],
  "4 + 5 + ⋯ + 21 = 18 · 12.5 = 225.",
  "Picking 169 (13²), which is not a multiple of 9.",
  ["169", "225", "289", "361", "441"])

q(A + "14", "Four different circles are drawn. What is the most points that lie on at least two of them?", "(D) 12",
  "Two circles meet in at most 2 points. Count pairs.",
  ["There are C(4, 2) = 6 pairs, giving at most 12 points.", "Twelve is reachable when no three circles pass through the same point."],
  "Four circles of radius 1 with centres close together on a line give 12 points.",
  "Counting each point once per circle (16).",
  ["8", "9", "10", "12", "16"])

q(A + "15", "How many four-digit numbers N have the property that removing the first digit leaves N/9?", "(D) 7",
  "Write N = 1000a + m, where m is the last three digits.",
  ["1000a + m = 9m, so m = 125a.", "m must have three digits, so a = 1 to 7 (a = 8 gives 1000).", "Seven numbers: 1125, 2250, …, 7875."],
  "1125/9 = 125.",
  "Allowing a = 8, which gives m = 1000.",
  ["4", "5", "6", "7", "8"])

q(A + "16", "Juan rolls an eight-sided die (1 to 8) and Amal rolls a six-sided die. What is the chance their product is a multiple of 3?", "(C) 1/2",
  "Use the complement: the product avoids 3 only if both rolls avoid it.",
  ["Juan avoids a multiple of 3 with chance 6/8; Amal with 4/6.", "Both: (6/8)(4/6) = 1/2, so the answer is 1 − 1/2 = 1/2."],
  "Count directly: 48 pairs, 24 of them have a factor 3.",
  "Adding the two chances of rolling a multiple of 3 (2/8 + 2/6) counts some pairs twice.",
  ["1/12", "1/3", "1/2", "7/12", "2/3"])

q(A + "17", "Andy's lawn is twice Beth's and three times Carlos's. Carlos's mower is half as fast as Beth's and a third as fast as Andy's. Starting together, who finishes first?", "(B) Beth",
  "Pick convenient numbers: time = area ÷ speed.",
  ["Areas: Andy 6, Beth 3, Carlos 2. Speeds: Andy 3, Beth 2, Carlos 1.", "Times: Andy 2, Beth 1.5, Carlos 2."],
  "The answer does not depend on the numbers picked, only on the ratios.",
  "Comparing areas or speeds alone.",
  ["Andy", "Beth", "Carlos", "Andy and Carlos tie", "All three tie"])

q(A + "18", "A point P is chosen at random in the rectangle with corners (0, 0), (2, 0), (2, 1), (0, 1). What is the chance P is closer to (0, 0) than to (3, 1)?", "(C) 3/4",
  "The points equally far from both lie on the perpendicular bisector; find which part of the rectangle lies on the origin's side.",
  ["The bisector of (0, 0) and (3, 1) is 3x + y = 5.",
   "Inside the rectangle it runs from (5/3, 0) to (4/3, 1). The part with 3x + y < 5 is a trapezoid with parallel sides 5/3 and 4/3 and height 1.",
   "Its area is 3/2, out of 2: chance 3/4."],
  "The corner (2, 1) is closer to (3, 1), so the answer is below 1.",
  "Using the midpoint (1.5, 0.5) as a vertical cut at x = 1.5.",
  ["1/2", "2/3", "3/4", "4/5", "1"])

q(A + "19", "Positive a, b, c satisfy a(b + c) = 152, b(c + a) = 162, c(a + b) = 170. Find abc.", "(D) 720",
  "Each equation is a sum of two of the products ab, bc, ca. Add them to find all three products.",
  ["Adding: 2(ab + bc + ca) = 484, so ab + bc + ca = 242.",
   "So bc = 242 − 152 = 90, ca = 80, ab = 72.",
   "(abc)² = 72 · 80 · 90 = 518400, so abc = 720."],
  "a = 8, b = 9, c = 10 fit all three equations.",
  "Trying to solve for a, b, c one by one.",
  ["672", "688", "704", "720", "750"])

q(A + "20", "Triangle XOY has a right angle at O. M and N are the midpoints of OX and OY, XN = 19 and YM = 22. Find XY.", "(B) 26",
  "Pythagoras in two right triangles, then add the equations.",
  ["Let OX = x, OY = y. XN² = x² + y²/4 = 361 and YM² = y² + x²/4 = 484.",
   "Adding: (5/4)(x² + y²) = 845, so x² + y² = 676.",
   "XY = √676 = 26."],
  "x² = 4(4 · 361 − 484)/15 = 256 → x = 16; y² = 420 and 16² + 420 = 676.",
  "Solving for x and y separately when only their squares' sum is needed.",
  ["24", "26", "28", "30", "32"])

q(A + "21", "For n from 1 to 2001, aₙ is 11 if n is divisible by 13 and 14, 13 if divisible by 14 and 11, 14 if divisible by 11 and 13, and 0 otherwise. Find the sum of all aₙ.", "(A) 448",
  "Count multiples of 182, 154 and 143 below 2002. No n below 2002 is divisible by all three, since 11 · 13 · 14 = 2002.",
  ["Multiples of 182 below 2002: 10, giving 10 · 11 = 110.",
   "Multiples of 154: 12, giving 12 · 13 = 156.",
   "Multiples of 143: 13, giving 13 · 14 = 182.",
   "Total 448."],
  "2002/182 = 11, 2002/154 = 13 and 2002/143 = 14, minus one each because 2002 itself is excluded.",
  "Including n = 2002.",
  ["448", "486", "1560", "2001", "2002"])

q(A + "22", "For n > 1, aₙ = 1/log base n of 2002. Let b = a₂ + a₃ + a₄ + a₅ and c = a₁₀ + a₁₁ + a₁₂ + a₁₃ + a₁₄. Find b − c.", "(B) −1",
  "1/logₙ 2002 = log₂₀₀₂ n, so sums of aₙ are logs of products.",
  ["b = log₂₀₀₂ (2 · 3 · 4 · 5) = log₂₀₀₂ 120 and c = log₂₀₀₂ (10 · 11 · 12 · 13 · 14).",
   "b − c = log₂₀₀₂ (120/240240) = log₂₀₀₂ (1/2002) = −1."],
  "240240/120 = 2002.",
  "Not flipping the log base and trying to add the reciprocals directly.",
  ["−2", "−1", "1/2002", "1/1001", "1/2"])

q(A + "23", "Triangle ABC has AB = 1, AC = 2, and BC equals the median from A. Find BC.", "(C) √2",
  "The median length formula: m² = (2b² + 2c² − a²)/4.",
  ["With a = BC: a² = (2 · 4 + 2 · 1 − a²)/4.", "4a² = 10 − a², so a² = 2 and a = √2."],
  "Then the median is √2 too, and 1, 2, √2 do make a triangle.",
  "Mixing up which sides are b and c; here they are 1 and 2 in either order.",
  ["(1 + √2)/2", "(1 + √3)/2", "√2", "3/2", "√3"])

q(A + "24", "A convex quadrilateral ABCD of area 2002 has a point P inside with PA = 24, PB = 32, PC = 28, PD = 45. Find the perimeter.", "(E) 4(36 + √113)",
  "The area is at most half the product of the diagonals, and the diagonals are at most PA + PC and PB + PD.",
  ["Area ≤ (1/2)(24 + 28)(32 + 45) = (1/2)(52)(77) = 2002. Equality holds, so the diagonals pass through P and are perpendicular.",
   "Each side is the hypotenuse of a right triangle at P: AB = √(24² + 32²) = 40, BC = √(32² + 28²) = 4√113, CD = √(28² + 45²) = 53, DA = √(45² + 24²) = 51.",
   "Perimeter 144 + 4√113 = 4(36 + √113)."],
  "Each right triangle uses a familiar triple: 3-4-5 (×8), 28-45-53, 45-24-51.",
  "Assuming P is the intersection of the diagonals without the area argument that forces it.",
  ["4√2002", "2√8465", "2(48 + √2002)", "2√8633", "4(36 + √113)"])

q(A + "25", "Let f(x) = x² + 6x + 1. R is the set of points (x, y) with f(x) + f(y) ≤ 0 and f(x) − f(y) ≤ 0. Which whole number is the area of R closest to?", "(E) 25",
  "Complete the square: f(x) = (x + 3)² − 8. Both conditions become simple shapes centred at (−3, −3).",
  ["f(x) + f(y) ≤ 0 is (x + 3)² + (y + 3)² ≤ 16: a disc of radius 4.",
   "f(x) ≤ f(y) is |x + 3| ≤ |y + 3|: the region between the two diagonal lines through the centre, half of the plane in two opposite wedges.",
   "Those wedges cover exactly half the disc: 8π ≈ 25.1."],
  "The disc has area 16π ≈ 50.3; half is about 25.",
  "Treating f(x) − f(y) ≤ 0 as x ≤ y, which ignores the squares.",
  ["21", "22", "23", "24", "25"])
