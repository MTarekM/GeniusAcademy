"""AMC 12B 2005: our own restatements and student-friendly solutions.

All 25 problems (the tile picture in 5 is described in words).
Answers match the official key; 10, 19, 20, 24 and 25 were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2005-Q"

q(A + "1", "A scout troop buys 1000 candy bars at 5 for $2 and sells them all at 2 for $1. What is the profit?", "(A) $100",
  "Find the price of one bar each way.",
  ["Cost per bar 2/5 = $0.40, so cost $400.", "Selling price per bar $0.50, so income $500.", "Profit $100."],
  "Each bar earns 10 cents, and 1000 × 10 cents = $100.",
  "Comparing ‘5 for 2’ with ‘2 for 1’ without making them per bar.",
  ["100", "200", "300", "400", "500"])

q(A + "2", "A positive number x has x% of x equal to 4. Find x.", "(D) 20",
  "‘x% of x’ means x/100 × x.",
  ["x²/100 = 4, so x² = 400.", "x = 20."],
  "20% of 20 is 4.",
  "Reading x% as x and solving x² = 4.",
  ["2", "4", "10", "20", "40"])

q(A + "3", "Brianna spends a fifth of her money on a third of the CDs she wants, all the same price. What fraction of her money is left after buying all of them?", "(C) 2/5",
  "If a third of the CDs cost a fifth, all of them cost three fifths.",
  ["All the CDs cost 3 × 1/5 = 3/5 of her money.", "1 − 3/5 = 2/5 is left."],
  "With $30, a fifth ($6) buys a third of the CDs, so all of them cost $18 and $12 is left, which is 2/5 of $30.",
  "Answering 4/5, what is left after only the first purchase.",
  ["1/5", "1/3", "2/5", "2/3", "4/5"])

q(A + "4", "Lisa wants an A on at least 80% of her 50 quizzes. She has 22 A's in the first 30. At most how many of the remaining quizzes can she score below an A?", "(B) 2",
  "Count how many A's she needs in total, then how many are still needed.",
  ["80% of 50 = 40 A's.", "She needs 40 − 22 = 18 more out of the last 20.", "So at most 2 can be below an A."],
  "22 + 18 = 40 out of 50 = 80%.",
  "Using 80% of the remaining 20 quizzes instead of the whole year.",
  ["1", "2", "3", "4", "5"])

q(A + "5", "An 8 ft by 10 ft floor is covered with 1 ft square tiles. Each tile has a white quarter circle of radius ½ ft at each corner and is shaded elsewhere. How much of the floor is shaded?", "(A) 80 − 20π square feet",
  "The four quarter circles on one tile make one whole circle of radius ½.",
  ["White area per tile = π(½)² = π/4.", "Shaded per tile = 1 − π/4.", "80 tiles: 80 − 20π."],
  "80 − 20π ≈ 17.2, a little over a fifth of the floor, which fits the picture of mostly white corners.",
  "Treating each quarter circle as a full circle.",
  ["80 − 20π", "60 − 10π", "80 − 10π", "60 + 10π", "80 + 10π"])

q(A + "6", "In triangle ABC, AC = BC = 7 and AB = 2. D is on line AB beyond B with CD = 8. Find BD.", "(A) 3",
  "Drop the height from C to the middle M of AB and use Pythagoras twice.",
  ["AM = MB = 1, so CM² = 49 − 1 = 48.", "MD² = 64 − 48 = 16, so MD = 4.", "BD = MD − MB = 3."],
  "CD² = 48 + 16 = 64 ✓.",
  "Forgetting to subtract MB and answering 4.",
  ["3", "2√3", "4", "5", "4√2"])

q(A + "7", "What area is enclosed by |3x| + |4y| = 12?", "(D) 24",
  "The shape is a diamond with corners where x or y is 0.",
  ["y = 0 gives x = ±4; x = 0 gives y = ±3.", "The diamond's diagonals are 8 and 6.", "Area = ½ · 8 · 6 = 24."],
  "In the first quadrant 3x + 4y = 12 cuts off a triangle of area 6, and there are four.",
  "Multiplying the diagonals without the half, getting 48.",
  ["6", "12", "16", "24", "25"])

q(A + "8", "For how many values of a does the line y = x + a pass through the lowest point of y = x² + a²?", "(C) 2",
  "The parabola's lowest point is (0, a²).",
  ["The line passes there if a² = 0 + a.", "a² − a = 0 gives a = 0 or a = 1."],
  "a = 1: the point (0, 1) is on y = x + 1 ✓.",
  "Dividing by a and losing a = 0.",
  ["0", "1", "2", "10", "infinitely many"])

q(A + "9", "On a test, 10% scored 70, 25% scored 80, 20% scored 85, 15% scored 90 and the rest 95. What is the difference between the mean and the median?", "(B) 1",
  "Find the median by running totals of percentages, and the mean as a weighted average.",
  ["Running totals: 10%, 35%, 55%, so the middle student scored 85.",
   "Mean = 0.1·70 + 0.25·80 + 0.2·85 + 0.15·90 + 0.3·95 = 7 + 20 + 17 + 13.5 + 28.5 = 86.", "86 − 85 = 1."],
  "The last group is 30%, since 10 + 25 + 20 + 15 = 70.",
  "Taking the median to be the middle of the score list (85) for the wrong reason, or forgetting that the last group is 30%.",
  ["0", "1", "2", "4", "5"])

q(A + "10", "A sequence starts at 2005, and each next term is the sum of the cubes of the digits of the one before. What is the 2005th term?", "(E) 250",
  "Compute a few terms; it falls into a loop.",
  ["2005 → 8 + 125 = 133 → 1 + 27 + 27 = 55 → 125 + 125 = 250 → 8 + 125 = 133 → …",
   "From the 2nd term it repeats 133, 55, 250 every 3 terms.", "Term 2005 is 2003 places after term 2, and 2003 leaves remainder 2 on division by 3, so it is 250."],
  "Running the rule in code gives 250 for the 2005th term.",
  "Counting from term 1 instead of term 2 when using the cycle.",
  ["29", "55", "85", "133", "250"])

q(A + "11", "An envelope holds two each of $1, $5, $10 and $20 bills. Two are drawn at random. What is the probability they total at least $20?", "(D) 1/2",
  "Count the pairs out of C(8, 2) = 28.",
  ["Any pair with a $20 works: 28 − C(6, 2) = 28 − 15 = 13 pairs.", "Without a $20, only the two $10s reach 20: 1 pair.", "14/28 = 1/2."],
  "Listing pairs without a 20: their best sums are 20 (10 + 10), 15, 11 … only one works.",
  "Forgetting the 10 + 10 pair.",
  ["1/4", "2/7", "3/7", "1/2", "2/3"])

q(A + "12", "The roots of x² + mx + n are twice the roots of x² + px + m, and m, n, p are not zero. Find n/p.", "(D) 8",
  "Use sums and products of roots for both equations.",
  ["Let the second have roots r, s: r + s = −p and rs = m.", "The first has roots 2r, 2s: −m = 2(r + s) = −2p, so m = 2p; and n = 4rs = 4m.", "n = 8p, so n/p = 8."],
  "p = 1: m = 2, n = 8; x² + x + 2 has roots twice smaller than x² + 2x + 8 ✓ (sums −1 and −2, products 2 and 8).",
  "Mixing up which equation's product is m.",
  ["1", "2", "4", "8", "16"])

q(A + "13", "4^(x₁) = 5, 5^(x₂) = 6, …, 127^(x₁₂₄) = 128. Find x₁x₂⋯x₁₂₄.", "(D) 7/2",
  "Chain the powers: 4 raised to x₁, then to x₂, … reaches 128.",
  ["4^(x₁x₂) = 5^(x₂) = 6, and so on.", "So 4^(x₁x₂⋯x₁₂₄) = 128.", "2^(2·product) = 2⁷, so the product is 7/2."],
  "Each xₖ = log(k + 4)/log(k + 3), and the product telescopes to log 128 / log 4 = 7/2.",
  "Answering 7, the power of 2, without dividing by the 2 from 4 = 2².",
  ["2", "5/2", "3", "7/2", "4"])

q(A + "14", "A circle with centre (0, k), k > 6, touches the lines y = x, y = −x and y = 6. Find its radius.", "(E) 6 + 6√2",
  "Write the radius as the distance to y = 6 and as the distance to y = x.",
  ["Distance to y = 6 is k − 6 = r.", "Distance from (0, k) to y = x is k/√2 = r, so k = r√2.", "r√2 − 6 = r gives r = 6/(√2 − 1) = 6 + 6√2."],
  "r ≈ 14.5 and k ≈ 20.5: k − 6 ≈ 14.5 ✓.",
  "Using k as the distance to y = x without the √2.",
  ["6√2 − 6", "6", "6√2", "12", "6 + 6√2"])

q(A + "15", "Four two-digit numbers add to 221. Their eight digits are all different and none is 0. Which digit is missing: 1, 2, 3, 4 or 5?", "(D) 4",
  "Split the total into tens digits and units digits.",
  ["If the tens digits add to T and units to U, then 10T + U = 221, so U ends in 1: 11, 21 or 31.",
   "Eight different digits from 1–9 add to 45 minus the missing one, so T + U is between 36 and 44.",
   "U = 21, T = 20 gives 41: the missing digit is 45 − 41 = 4. (U = 11 gives 32, too small; U = 31 gives 50, too big.)"],
  "Example: 97 + 86 + 25 + 13 = 221 uses 9, 7, 8, 6, 2, 5, 1, 3 with no 4.",
  "Trying random examples instead of using the digit sum 45.",
  ["1", "2", "3", "4", "5"])

q(A + "16", "Eight balls of radius 1, one in each octant, each touch the three coordinate planes. What is the smallest ball centred at the origin that contains them all?", "(D) 1 + √3",
  "Each small centre is at (±1, ±1, ±1); the far side of a ball is one radius further.",
  ["A small centre is √3 from the origin.", "Its farthest point is √3 + 1 away."],
  "All eight are the same distance away, by symmetry.",
  "Stopping at the centres and answering √3.",
  ["√2", "√3", "1 + √2", "1 + √3", "3"])

q(A + "17", "How many quadruples of rational numbers (a, b, c, d) satisfy a·log 2 + b·log 3 + c·log 5 + d·log 7 = 2005 (logs base 10)?", "(B) 1",
  "Turn it into 2ᵃ 3ᵇ 5ᶜ 7ᵈ = 10²⁰⁰⁵ and use unique prime factorisation.",
  ["The equation says 2ᵃ 3ᵇ 5ᶜ 7ᵈ = 10²⁰⁰⁵ = 2²⁰⁰⁵ 5²⁰⁰⁵.", "Raising both sides to a common denominator makes all exponents whole numbers, and prime factorisations are unique.",
   "So a = c = 2005 and b = d = 0: one quadruple."],
  "2005(log 2 + log 5) = 2005 log 10 = 2005 ✓.",
  "Thinking that with four unknowns there must be infinitely many solutions.",
  ["0", "1", "17", "2004", "infinitely many"])

q(A + "18", "A = (2, 2), B = (7, 7). R is the set of points C in the first quadrant for which triangle ABC is acute. Which whole number is closest to the area of R?", "(C) 51",
  "Angles at A and B are acute when C is between the lines through A and B perpendicular to AB. The angle at C is acute when C is outside the circle with diameter AB.",
  ["The perpendicular lines are x + y = 4 and x + y = 14. In the first quadrant the band between them has area 98 − 8 = 90.",
   "The circle on AB has radius 5√2/2, area 12.5π ≈ 39.3, and lies inside the band.", "90 − 39.3 ≈ 50.7, closest to 51."],
  "The circle's centre (4.5, 4.5) is 4.5 from each axis, more than its radius 3.54, so it lies in the first quadrant; it touches the two lines only at A and B.",
  "Forgetting that the angle at C can be obtuse, and answering 90.",
  ["25", "39", "51", "60", "80"])

q(A + "19", "x and y are two-digit numbers, y is x with digits reversed, and x² − y² = m² for a positive whole number m. Find x + y + m.", "(E) 154",
  "Factor: x² − y² = (x − y)(x + y) = 9(a − b) · 11(a + b).",
  ["With x = 10a + b, m² = 99(a − b)(a + b).", "For a square, 11 must divide a + b, so a + b = 11, and then a − b must be a square.",
   "a − b is odd (same parity as 11), so 1 or 9; 9 is impossible. a = 6, b = 5: x = 65, y = 56, m = 33.", "65 + 56 + 33 = 154."],
  "65² − 56² = 4225 − 3136 = 1089 = 33².",
  "Forgetting the factor 99 and looking only at a² − b².",
  ["88", "112", "116", "144", "154"])

q(A + "20", "a, …, h are the eight numbers −7, −5, −3, −2, 2, 4, 6, 13 in some order. What is the smallest value of (a + b + c + d)² + (e + f + g + h)²?", "(C) 34",
  "All eight add to 8. The expression is smallest when the two groups are as close to 4 and 4 as possible.",
  ["If one group sums to S, the value is S² + (8 − S)², smallest at S = 4.",
   "The group with 13 would need three others summing to −9, and no three of the rest do.",
   "S = 3 works, e.g. {13, −7, −5, 2} and {−3, −2, 4, 6}, giving 9 + 25 = 34."],
  "A computer check of all splits gives 34.",
  "Answering 32 without checking that a sum of 4 is possible.",
  ["30", "32", "34", "40", "50"])

q(A + "21", "n has 60 divisors and 7n has 80. What is the largest k with 7ᵏ dividing n?", "(C) 2",
  "Multiplying by 7 only changes the exponent of 7 in the divisor count.",
  ["Write n = 7ᵏ · m with 7 not dividing m. Divisors: (k + 1) · d(m) = 60.", "7n: (k + 2) · d(m) = 80.", "(k + 2)/(k + 1) = 4/3 gives k = 2."],
  "k = 2: d(m) = 20, and 3 · 20 = 60, 4 · 20 = 80 ✓.",
  "Assuming 7 does not divide n at all, which would give 80 = 2 × 60.",
  ["0", "1", "2", "3", "4"])

q(A + "22", "Complex numbers satisfy z₍ₙ₊₁₎ = i zₙ / z̄ₙ, with |z₀| = 1 and z₂₀₀₅ = 1. How many values can z₀ take?", "(E) 2²⁰⁰⁵",
  "On the unit circle z̄ = 1/z, so each step squares and turns a quarter.",
  ["zₙ₊₁ = i zₙ². In angles: θ → 2θ + 90°.", "Each angle has exactly two angles that map to it, so going back 2005 steps from angle 0 gives 2²⁰⁰⁵ different starting angles."],
  "One step back from z₁ = 1: z₀² = −i has two solutions ✓.",
  "Thinking the map can be undone uniquely.",
  ["1", "2", "4", "2005", "2²⁰⁰⁵"])

q(A + "23", "For all real (x, y, z) with log(x + y) = z and log(x² + y²) = z + 1 (base 10), x³ + y³ = a·10³ᶻ + b·10²ᶻ. Find a + b.", "(B) 29/2",
  "Let s = x + y = 10ᶻ. Then everything is in terms of s.",
  ["x² + y² = 10s, so xy = (s² − 10s)/2.", "x³ + y³ = s³ − 3xy·s = s³ − (3/2)(s³ − 10s²) = −½s³ + 15s².", "a = −½, b = 15, a + b = 29/2."],
  "x = y = 10 is in S (s = 20, x² + y² = 200). Then x³ + y³ = 2000, and −½ · 8000 + 15 · 400 = 2000 ✓.",
  "Writing x³ + y³ = s³ − xy·s (missing the 3).",
  ["15/2", "29/2", "15", "39/2", "24"])

q(A + "24", "An equilateral triangle has all corners on y = x², and one side has slope 2. The corners' x-values add to m/n in lowest terms. Find m + n.", "(A) 14",
  "On y = x², the slope between points with x-values p and q is p + q. The other two sides are the slope-2 direction turned by ±60°.",
  ["Corners a, b, c: a + b = 2, and b + c, c + a are tan(θ ± 60°) with tan θ = 2.",
   "tan(θ + 60°) = (2 + √3)/(1 − 2√3) = −(8 + 5√3)/11 and tan(θ − 60°) = −(8 − 5√3)/11, which add to −16/11.",
   "2(a + b + c) = 2 − 16/11 = 6/11, so a + b + c = 3/11 and m + n = 14."],
  "A numerical check gives a + b + c ≈ 0.2727 = 3/11.",
  "Forgetting that each x-value is counted twice when the three slopes are added.",
  ["14", "15", "16", "17", "18"])

q(A + "25", "Six ants stand on the six corners of a regular octahedron. Each moves at random to one of its 4 neighbouring corners. What is the probability that no two ants land on the same corner?", "(A) 5/256",
  "Count the ways the ants can end up on six different corners with each ant moving to a neighbour, and divide by 4⁶ = 4096. A neighbour means ‘not itself and not its opposite corner’.",
  ["We count rearrangements where no ant stays or jumps to its opposite. Inclusion–exclusion over forbidden moves: the forbidden spots come in 3 opposite pairs, each a 2 × 2 block.",
   "In one block you can pick 1 forbidden move in 4 ways or 2 non-clashing ones in 2 ways, so the counts multiply out as (1 + 4t + 2t²)³ = 1 + 12t + 54t² + 112t³ + 108t⁴ + 48t⁵ + 8t⁶.",
   "Good rearrangements = 720 − 12·120 + 54·24 − 112·6 + 108·2 − 48·1 + 8·1 = 80.", "80/4096 = 5/256."],
  "Listing all 720 rearrangements by computer finds exactly 80 that work.",
  "Dividing by 6! instead of 4⁶; each ant has 4 choices, so there are 4⁶ equally likely outcomes.",
  ["5/256", "21/1024", "11/512", "23/1024", "3/128"])
