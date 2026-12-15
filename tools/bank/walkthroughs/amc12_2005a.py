"""AMC 12A 2005: our own restatements and student-friendly solutions.

24 of 25 problems (17 depends on the official cube pictures and stays as a link).
Answers match the official key; the counts in 13, 14, 18, 19, 20 and 25 were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2005-Q"

q(A + "1", "2 is 10% of x and 20% of y. Find x − y.", "(D) 10",
  "Turn each percentage statement into a number.",
  ["10% of x is 2, so x = 20.", "20% of y is 2, so y = 10.", "x − y = 10."],
  "0.1 × 20 = 2 and 0.2 × 10 = 2.",
  "Mixing up which percentage goes with which letter.",
  ["1", "2", "5", "10", "20"])

q(A + "2", "2x + 7 = 3 and bx − 10 = −2 have the same solution x. Find b.", "(B) −4",
  "Solve the first equation, then put that x into the second.",
  ["2x = −4, so x = −2.", "−2b − 10 = −2 gives −2b = 8, so b = −4."],
  "(−4)(−2) − 10 = −2 ✓.",
  "Dropping the minus sign on x.",
  ["−8", "−4", "−2", "4", "8"])

q(A + "3", "A rectangle is twice as long as it is wide and its diagonal is x. What is its area?", "(B) 2x²/5",
  "Use Pythagoras to link the width to the diagonal.",
  ["Width w, length 2w: x² = w² + 4w² = 5w².", "Area = 2w² = 2x²/5."],
  "With w = 1: diagonal √5, area 2, and 2 · 5 / 5 = 2 ✓.",
  "Writing area = x²/2, as if the rectangle were a square.",
  ["x²/4", "2x²/5", "x²/2", "x²", "3x²/2"])

q(A + "4", "Windows cost $100, and this week you get one free for every four you buy. Dave needs 7 and Doug needs 8. How much do they save by buying together?", "(A) $100",
  "Work out how many each must pay for, alone and together.",
  ["Dave: pay for 6 (4 + 1 free, then 2 more) = $600.", "Doug: pay for 7 (4 + 1 free, then 3 more) = $700. Separately $1300.",
   "Together they need 15: pay for 12 and get 3 free = $1200.", "Saving $100."],
  "12 paid + 3 free = 15 windows.",
  "Thinking a free window comes with every 5 windows needed rather than every 4 bought.",
  ["100", "200", "300", "400", "500"])

q(A + "5", "20 numbers average 30 and 30 other numbers average 20. What is the average of all 50?", "(B) 24",
  "Find the totals, not the averages, then divide.",
  ["Totals: 20 × 30 = 600 and 30 × 20 = 600.", "1200 ÷ 50 = 24."],
  "The answer sits between 20 and 30, nearer 20 because there are more of those numbers.",
  "Averaging the two averages to get 25.",
  ["23", "24", "25", "26", "27"])

q(A + "6", "Josh and Mike live 13 miles apart and cycle towards each other. When they meet, Josh has ridden twice as long as Mike, at four-fifths of Mike's speed. How far did Mike ride?", "(B) 5 miles",
  "Compare the distances: Josh rides 2 × 4/5 = 8/5 as far as Mike.",
  ["If Mike rides m miles, Josh rides 8m/5.", "m + 8m/5 = 13, so 13m/5 = 13 and m = 5."],
  "Mike 5, Josh 8: 5 + 8 = 13.",
  "Using only the speed ratio and forgetting Josh rode twice as long.",
  ["4", "5", "6", "7", "8"])

q(A + "7", "Square EFGH lies inside square ABCD, which has side √50. Each side of EFGH, extended, passes through a corner of ABCD, so the gap between them is four equal right triangles. E lies on segment BH and BE = 1. What is the area of EFGH?", "(C) 36",
  "Each corner triangle has short leg 1 and long leg 1 + s, where s is the side of the small square, and hypotenuse √50.",
  ["The corner triangle on side AB has short leg 1 (the same as BE) and long leg BH = BE + EH = 1 + s.", "1² + (1 + s)² = 50, so (1 + s)² = 49 and s = 6.", "Area 36."],
  "Area check: big square 50 = small square 36 + four triangles of ½ · 1 · 7 = 3.5 each, 36 + 14 = 50.",
  "Taking the long leg as s instead of 1 + s.",
  ["25", "32", "36", "40", "42"])

q(A + "8", "A, M, C are digits and (the three-digit number AMC) × (A + M + C) = 2005. Find A.", "(D) 4",
  "Factor 2005 and see which factor can be a three-digit number with the other as its digit sum.",
  ["2005 = 5 × 401, and 401 is prime.", "The digit sum is at most 27, so it must be 5 and the number 401.", "4 + 0 + 1 = 5 ✓, so A = 4."],
  "401 × 5 = 2005.",
  "Trying 2005 = 1 × 2005, but 2005 is not a three-digit number.",
  ["1", "2", "3", "4", "5"])

q(A + "9", "For two values of a, 4x² + ax + 8x + 9 = 0 has only one solution. What is the sum of those a?", "(A) −16",
  "One solution means the discriminant is zero.",
  ["The equation is 4x² + (a + 8)x + 9 = 0.", "(a + 8)² − 144 = 0, so a + 8 = ±12.", "a = 4 or a = −20, sum −16."],
  "a = 4: 4x² + 12x + 9 = (2x + 3)² ✓.",
  "Forgetting the 8x and using a alone as the middle coefficient.",
  ["−16", "−8", "0", "8", "20"])

q(A + "10", "A cube of side n is painted on all faces and cut into n³ unit cubes. Exactly a quarter of all the small faces are red. Find n.", "(B) 4",
  "Count red faces and all faces.",
  ["Red faces: the big cube's surface, 6n².", "All faces: 6 per small cube, 6n³.", "6n²/6n³ = 1/n = 1/4, so n = 4."],
  "n = 4: 96 red out of 384, a quarter.",
  "Counting red small cubes instead of red faces.",
  ["3", "4", "5", "6", "7"])

q(A + "11", "How many three-digit numbers have the middle digit equal to the average of the first and last digits?", "(E) 45",
  "The middle digit is fixed once the first and last are chosen, as long as they add to an even number.",
  ["First digit 1–9, last 0–9, and they must have the same parity.", "Both odd: 5 × 5 = 25. Both even: 4 × 5 = 20 (first digit can't be 0).", "25 + 20 = 45."],
  "The average of two digits is always a digit, so every such pair works.",
  "Letting the first digit be 0.",
  ["41", "42", "43", "44", "45"])

q(A + "12", "A line passes through (1, 1) and (100, 1000). How many other points with whole-number coordinates lie on it strictly between them?", "(D) 8",
  "The step from one lattice point to the next is the full step divided by the gcd.",
  ["The full step is (99, 999), and gcd(99, 999) = 9.", "So the smallest step is (11, 111), and there are 9 equal steps.", "9 steps make 10 points, 8 of them strictly between."],
  "(12, 112), (23, 223), …, (89, 889): 8 points.",
  "Answering 9 by counting steps, or including the end points.",
  ["0", "2", "3", "8", "9"])

q(A + "13", "The five points of a star are labelled A, B, C, D, E and filled with 3, 5, 6, 7, 9 in some order. The sums at the ends of the five lines AB, BC, CD, DE, EA form an arithmetic sequence in some order. What is its middle term?", "(D) 12",
  "Every point is on exactly two of the lines, so the five sums together are twice 3 + 5 + 6 + 7 + 9.",
  ["Sum of the five sums = 2 × 30 = 60.", "In an arithmetic sequence of 5 terms, the middle term is the average: 60 ÷ 5 = 12."],
  "One arrangement gives sums 10, 11, 12, 13, 14.",
  "Trying every arrangement by hand; the total gives the answer at once.",
  ["9", "10", "11", "12", "13"])

q(A + "14", "One dot is removed at random from a standard die (all 21 dots equally likely), then the die is rolled. What is the probability that the top face shows an odd number?", "(D) 11/21",
  "Removing a dot from a face flips its parity. Go face by face.",
  ["A face with k dots loses a dot with probability k/21.",
   "Odd faces 1, 3, 5 stay odd unless they lose a dot: 20/21, 18/21, 16/21.",
   "Even faces 2, 4, 6 turn odd only if they lose a dot: 2/21, 4/21, 6/21.",
   "Average over the 6 faces: (20 + 18 + 16 + 2 + 4 + 6)/(21 · 6) = 66/126 = 11/21."],
  "Exact fractions in code give 11/21.",
  "Assuming the answer stays ½ because there are three odd and three even faces.",
  ["5/11", "10/21", "1/2", "11/21", "6/11"])

q(A + "15", "AB is a diameter of a circle and C is on AB with BC = 2 · AC. D is on the circle with DC perpendicular to AB, and DE is another diameter. Find area(DCE) ÷ area(ABD).", "(C) 1/3",
  "Pick numbers: AB = 6. Then use the centre O as the midpoint of DE.",
  ["AB = 6, radius 3, AC = 2, so C is 1 from the centre O.", "DC = √(3² − 1²) = 2√2, so area ABD = ½ · 6 · 2√2 = 6√2.",
   "O is the midpoint of DE, so area DCE = 2 · area DCO = 2 · ½ · 1 · 2√2 = 2√2.", "Ratio 2√2 / 6√2 = 1/3."],
  "Both triangles have the same height DC, so the ratio is also (2 · OC)/AB = 2/6.",
  "Using C's distance from A instead of from the centre.",
  ["1/6", "1/4", "1/3", "1/2", "2/3"])

q(A + "16", "Three circles of radius s sit in the first quadrant: one touches both axes, one touches it and the x-axis, one touches it and the y-axis. A bigger circle of radius r touches both axes and the second and third small circles. Find r/s.", "(D) 9",
  "Use centres: a circle touching both axes has its centre at (radius, radius).",
  ["Small centres: (s, s), (3s, s) and (s, 3s). Big centre: (r, r).",
   "Big touches the circle at (3s, s): (r − 3s)² + (r − s)² = (r + s)².", "This gives r² − 10rs + 9s² = 0, so r = 9s (r = s is the small one)."],
  "s = 1, r = 9: distance from (9, 9) to (3, 1) is √(36 + 64) = 10 = 9 + 1 ✓.",
  "Placing the second circle at (2s, s) instead of (3s, s).",
  ["5", "6", "8", "9", "10"])

q(A + "18", "Call a number ‘prime-looking’ if it is composite but has no factor 2, 3 or 5 (the first are 49, 77, 91). There are 168 primes below 1000. How many prime-looking numbers are below 1000?", "(A) 100",
  "Count numbers below 1000 with no factor 2, 3, 5; then remove 1 and the primes.",
  ["By inclusion and exclusion, from 1 to 999: 999 − (499 + 333 + 199) + (166 + 99 + 66) − 33 = 266 have no factor 2, 3, 5.",
   "Among them are 1 and the primes other than 2, 3, 5: 168 − 3 = 165.", "266 − 1 − 165 = 100."],
  "A direct count by computer gives 100.",
  "Forgetting to remove 1, which is neither prime nor composite.",
  ["100", "102", "104", "106", "108"])

q(A + "19", "A broken odometer skips the digit 4 in every place (39 is followed by 50). It now reads 002005. How many miles has the car really gone?", "(B) 1462",
  "Without 4 the odometer uses 9 digits, so it is counting in base 9 with relabelled digits.",
  ["Digits 0, 1, 2, 3, 5, 6, 7, 8, 9 stand for 0 to 8; 5 stands for 4.", "002005 means 2004 in base 9.", "2 · 729 + 4 = 1462."],
  "Counting numbers from 1 to 2005 that contain no 4 gives 1462.",
  "Just subtracting the readings that have a 4 in the units place.",
  ["1404", "1462", "1604", "1605", "1804"])

q(A + "20", "On [0, 1], f(x) = 2x for x ≤ ½ and 2 − 2x for x > ½. Apply f 2005 times. For how many x is the result ½?", "(E) 2²⁰⁰⁵",
  "Every number strictly between 0 and 1 has exactly two numbers that f sends to it, both also strictly between 0 and 1.",
  ["f(x) = y with 0 < y < 1 has the two solutions y/2 and 1 − y/2.",
   "So each step backwards from ½ doubles the count, and the new values are never 0 or 1.", "After 2005 steps: 2²⁰⁰⁵ values."],
  "For 1, 2, 3 steps the computer finds 2, 4, 8 values.",
  "Thinking one value of x per step, and answering 2005.",
  ["0", "2005", "4010", "2005²", "2²⁰⁰⁵"])

q(A + "21", "How many whole-number triples (a, b, c) with a ≥ 2, b ≥ 1, c ≥ 0 satisfy log_a b = c²⁰⁰⁵ and a + b + c = 2005?", "(C) 2",
  "c²⁰⁰⁵ explodes unless c is 0 or 1. Try those.",
  ["c = 0: log_a b = 0, so b = 1 and a = 2004.", "c = 1: log_a b = 1, so b = a and 2a + 1 = 2005, a = 1002.",
   "c ≥ 2: b = a^(c²⁰⁰⁵) ≥ 2^(2²⁰⁰⁵), far more than 2005."],
  "(2004, 1, 0) and (1002, 1002, 1) both work.",
  "Forgetting that 0²⁰⁰⁵ = 0 is allowed.",
  ["0", "1", "2", "3", "4"])

q(A + "22", "A box fits inside a sphere of radius r (all corners on the sphere). Its surface area is 384 and its 12 edges total 112. Find r.", "(B) 10",
  "The space diagonal is the sphere's diameter, and (a + b + c)² gives it from the data.",
  ["a + b + c = 112/4 = 28 and ab + bc + ca = 384/2 = 192.", "a² + b² + c² = 28² − 2 · 192 = 784 − 384 = 400.", "Diagonal = 20, so r = 10."],
  "The answer does not need the separate sides, only these two sums.",
  "Using the diagonal 20 as the radius.",
  ["8", "10", "12", "14", "16"])

q(A + "23", "Two different numbers a, b are picked from 2, 2², …, 2²⁵. What is the probability that log_a b is a whole number?", "(B) 31/300",
  "With a = 2ˣ and b = 2ʸ, log_a b = y/x, so we need x to divide y.",
  ["Count ordered pairs x ≠ y from 1 to 25 with x | y: for each x there are ⌊25/x⌋ − 1.",
   "Σ⌊25/x⌋ for x = 1 to 25 is 87, so there are 87 − 25 = 62 good pairs.", "Out of 25 × 24 = 600 ordered pairs: 62/600 = 31/300."],
  "x = 1 alone gives 24 pairs and x = 2 gives 11; the rest add 27.",
  "Counting unordered pairs for the good cases but ordered pairs for the total.",
  ["2/25", "31/300", "13/100", "7/50", "1/2"])

q(A + "24", "P(x) = (x − 1)(x − 2)(x − 3). For how many polynomials Q is there a degree-3 polynomial R with P(Q(x)) = P(x) · R(x)?", "(B) 22",
  "Degrees force Q to be quadratic, and P(Q(k)) = 0 for k = 1, 2, 3 means Q(1), Q(2), Q(3) are each 1, 2 or 3.",
  ["Degrees: 3 · deg Q = 3 + 3, so deg Q = 2.", "Each choice of (Q(1), Q(2), Q(3)) from {1, 2, 3}³ gives one polynomial of degree at most 2: 27 choices.",
   "Remove the ones that are not truly quadratic, i.e. evenly spaced values: (1,1,1), (2,2,2), (3,3,3), (1,2,3), (3,2,1).", "27 − 5 = 22."],
  "Each of the 22 remaining has a non-zero second difference, so it is a real quadratic.",
  "Keeping all 27 and forgetting that R must have degree exactly 3.",
  ["19", "22", "24", "27", "32"])

q(A + "25", "S is the 27 points (x, y, z) with each coordinate 0, 1 or 2. How many equilateral triangles have all three corners in S?", "(C) 80",
  "Sort by side length. Equilateral triangles in a cube grid come from face diagonals of cubes.",
  ["Side √2: in each of the 8 small unit cubes, each corner has a triangle on its three neighbours along face diagonals: 8 × 8 = 64.",
   "Side 2√2: the same pattern in the whole 2 × 2 × 2 cube: 8.",
   "Side √6: triangles through points like (0,1,2), (1,2,0), (2,0,1) and their reflections: 8.", "64 + 8 + 8 = 80."],
  "A computer check of all triples of points finds 64, 8 and 8 triangles of the three sizes.",
  "Counting only triangles that lie in a flat face of the cube.",
  ["72", "76", "80", "84", "88"])
