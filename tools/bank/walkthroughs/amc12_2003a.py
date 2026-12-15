"""AMC 12A 2003: our own restatements and student-friendly solutions.

23 of 25 problems (13 and 14 depend on the official pictures and stay as links).
Answers match the official key; searches were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2003-Q"

q(A + "1", "How much bigger is the sum of the first 2003 even counting numbers than the sum of the first 2003 odd ones?", "(D) 2003",
  "Pair them up: 2 with 1, 4 with 3, and so on. Each even number is 1 more than its partner.",
  ["There are 2003 pairs.", "Each pair contributes a difference of 1, so the total difference is 2003."],
  "First 2 of each: (2 + 4) − (1 + 3) = 2.",
  "Using the formulas n(n + 1) and n² and slipping on the arithmetic; the pairing avoids that.",
  ["0", "1", "2", "2003", "4006"])

q(A + "2", "Socks cost $4 a pair and a T-shirt costs $5 more. Each player needs socks and a shirt for home games and the same again for away games. The league spends $2366. How many players?", "(B) 91",
  "Work out the cost for one player, then divide.",
  ["A shirt costs $9, so one set is $13 and two sets are $26.", "2366 ÷ 26 = 91."],
  "91 × 26 = 2366.",
  "Buying only one set per player and getting 182.",
  ["77", "91", "143", "182", "286"])

q(A + "3", "A 15 × 10 × 8 cm box has a 3 cm cube cut from each of its 8 corners. What percent of the volume is removed?", "(D) 18",
  "Compare the removed volume with the whole.",
  ["Removed: 8 × 27 = 216 cm³.", "Whole: 15 × 10 × 8 = 1200 cm³.", "216/1200 = 0.18 = 18%."],
  "18% of 1200 is 216.",
  "Counting 6 corners (one per face) instead of 8.",
  ["4.5", "9", "12", "18", "24"])

q(A + "4", "Mary walks 1 km uphill to school in 30 minutes and back home the same way in 10 minutes. What is her average speed for the round trip in km/h?", "(A) 3",
  "Average speed is total distance over total time, not the average of the two speeds.",
  ["Distance 2 km, time 40 minutes = 2/3 hour.", "2 ÷ (2/3) = 3 km/h."],
  "Her two speeds are 2 and 6 km/h; the round-trip average is closer to the slow one because she spends longer at it.",
  "Averaging 2 and 6 to get 4.",
  ["3", "3.125", "3.5", "4", "4.5"])

q(A + "5", "The five-digit numbers AMC10 and AMC12 (A, M, C are digits) add to 123422. Find A + M + C.", "(E) 14",
  "Both numbers are AMC × 100 plus a small number.",
  ["AMC10 + AMC12 = 200 · AMC + 22 = 123422.", "So AMC = 617, and 6 + 1 + 7 = 14."],
  "61710 + 61712 = 123422.",
  "Adding digit by digit and losing a carry.",
  ["10", "11", "12", "13", "14"])

q(A + "6", "Define x ♥ y = |x − y|. Which statement is not always true?", "(C) x ♥ 0 = x",
  "Test each statement with a negative number, where absolute values change things.",
  ["x ♥ 0 = |x|, which is not x when x is negative (for example −1 ♥ 0 = 1).", "The other four statements hold for all x and y."],
  "2|x − y| = |2x − 2y| and |x − x| = 0, as claimed in B and D.",
  "Only testing positive numbers.",
  ["x ♥ y = y ♥ x", "2(x ♥ y) = (2x) ♥ (2y)", "x ♥ 0 = x", "x ♥ x = 0", "x ♥ y > 0 if x ≠ y"])

q(A + "7", "How many different triangles with whole-number sides have perimeter 7?", "(B) 2",
  "List sides a ≤ b ≤ c adding to 7 and keep those where a + b > c.",
  ["The longest side is less than half of 7, so c ≤ 3.", "Options: (1, 3, 3) and (2, 2, 3). (1, 2, 4) and (1, 1, 5) fail."],
  "1 + 3 > 3 and 2 + 2 > 3.",
  "Forgetting the triangle inequality and counting (1, 2, 4).",
  ["1", "2", "3", "4", "5"])

q(A + "8", "A positive divisor of 60 is chosen at random. What is the chance it is less than 7?", "(E) 1/2",
  "List the divisors; there are not many.",
  ["60 = 2² · 3 · 5 has 3 · 2 · 2 = 12 divisors.", "Those below 7 are 1, 2, 3, 4, 5, 6: six of them.", "6/12 = 1/2."],
  "The divisors pair up as d and 60/d, and √60 ≈ 7.7, so exactly half are below 7.7, and none is 7.",
  "Missing a divisor when listing.",
  ["1/10", "1/6", "1/4", "1/3", "1/2"])

q(A + "9", "A set of points is symmetric about the origin, both axes and the line y = x. It contains (2, 3). What is the fewest points it can have?", "(D) 8",
  "Apply the symmetries over and over until no new points appear.",
  ["Reflecting in the axes gives (±2, ±3).", "Reflecting in y = x swaps coordinates, adding (±3, ±2).", "These 8 points are closed under all the symmetries."],
  "Reflecting any of the 8 in any of the lines lands on another of the 8.",
  "Forgetting the swapped points and answering 4.",
  ["1", "2", "4", "8", "16"])

q(A + "10", "Three friends should split candy 3 : 2 : 1. Each arrives alone, thinks he is first, and takes his share of what he sees. What fraction is left?", "(D) 5/18",
  "Each person leaves behind a fixed fraction of what he found, so the order does not matter.",
  ["The shares are 1/2, 1/3 and 1/6, so the friends leave 1/2, 2/3 and 5/6 of what they see.",
   "Left at the end: (1/2)(2/3)(5/6) = 10/36 = 5/18."],
  "Try 36 pieces: 18 taken, then 6 of 18, then 2 of 12, leaving 10 = 5/18 of 36.",
  "Thinking nothing is left because the shares add to 1.",
  ["1/18", "1/6", "2/9", "5/18", "5/12"])

q(A + "11", "A square and an equilateral triangle have the same perimeter. Let A be the area of the circle through the square's corners and B that of the circle through the triangle's corners. Find A/B.", "(C) 27/32",
  "Pick a convenient perimeter, say 12, and find each circle's radius.",
  ["Square side 3: its circle has radius half the diagonal, 3√2/2, area 9π/2.",
   "Triangle side 4: its circle has radius 4/√3, area 16π/3.",
   "Ratio (9/2)/(16/3) = 27/32."],
  "A/B < 1 makes sense: the triangle spreads further from its centre.",
  "Using the triangle's inradius (side/(2√3)) instead of its circumradius (side/√3).",
  ["9/16", "3/4", "27/32", "3√6/8", "1"])

q(A + "12", "Red cards 1 to 5 and blue cards 3 to 6 are stacked alternately (red, blue, …, red), and each red number divides the blue numbers next to it. Find the sum of the middle three cards.", "(E) 12",
  "Start with the hardest cards: red 5 only divides blue 5, so it must be at an end next to blue 5.",
  ["Red 5 sits at an end beside blue 5. Red 4 only divides blue 4, so it sits at the other end beside blue 4.",
   "Blue 5's other neighbour must be red 1. Blue 4's other neighbour must be red 2 (red 1 is used and red 4 is at the end).",
   "The middle is filled by red 2, blue 6, red 3, blue 3, red 1: stack 5, 5, 1, 3, 3, 6, 2, 4, 4.",
   "The middle three are 3, 3, 6, adding to 12."],
  "Each red divides its neighbours: 5|5, 1|5, 1|3, 3|3, 3|6, 2|6, 2|4, 4|4.",
  "Placing red 5 in the middle, where it would need two blue 5s.",
  ["8", "9", "10", "11", "12"])

q(A + "15", "A semicircle of diameter 1 sits on top of a semicircle of diameter 2, its diameter lying along a chord of the larger semicircle's arc. The region inside the small semicircle but outside the large one is a lune. Find its area.", "(C) √3/4 − π/24",
  "Lune = small semicircle minus the part of it inside the big circle, and that part is a circular segment of the big circle.",
  ["The chord has length 1 in a circle of radius 1, so it spans 60° at the big centre.",
   "Segment of the big circle above the chord: sector π/6 minus equilateral triangle √3/4.",
   "Lune = π/8 − (π/6 − √3/4) = √3/4 − π/24."],
  "√3/4 ≈ 0.433 and π/24 ≈ 0.131, so the lune is about 0.30, a bit less than the small semicircle's 0.39.",
  "Subtracting the whole sector instead of only the segment.",
  ["π/6 − √3/4", "√3/4 − π/12", "√3/4 − π/24", "√3/4 + π/24", "√3/4 + π/12"])

q(A + "16", "A point P is chosen at random inside equilateral triangle ABC. What is the chance triangle ABP has more area than both ACP and BCP?", "(C) 1/3",
  "Area with a side as base is proportional to P's distance from that side. The sides are equal, so compare distances.",
  ["ABP is largest exactly when P is farther from AB than from the other two sides.",
   "By symmetry the three sides are equally likely to be the farthest, so the chance is 1/3."],
  "The lines from the centre to the corners split the triangle into three equal regions, one for each case.",
  "Trying to compute areas with coordinates when symmetry gives it at once.",
  ["1/6", "1/4", "1/3", "1/2", "2/3"])

q(A + "17", "Square ABCD has side 4 and M is the midpoint of CD. A circle of radius 2 about M and a circle of radius 4 about A meet at D and at P. How far is P from line AD?", "(B) 16/5",
  "Coordinates: subtracting the two circle equations gives the line through both meeting points.",
  ["Put D = (0, 0), C = (4, 0), A = (0, 4), M = (2, 0). Line AD is x = 0.",
   "Circle about M: x² − 4x + y² = 0. Circle about A: x² + y² − 8y = 0.",
   "Subtracting: x = 2y. Substituting: 5y² − 8y = 0, so y = 8/5 and x = 16/5.",
   "The distance from P to AD is its x-coordinate, 16/5."],
  "P = (16/5, 8/5) is 2 from M: (6/5)² + (8/5)² = 4.",
  "Giving the distance to DC (8/5) instead of to AD.",
  ["3", "16/5", "13/4", "2√3", "7/2"])

q(A + "18", "A five-digit number n is divided by 100, giving quotient q and remainder r. For how many n is q + r divisible by 11?", "(B) 8181",
  "100 leaves remainder 1 when divided by 11, so n = 100q + r behaves like q + r mod 11.",
  ["n − (q + r) = 99q, a multiple of 11.", "So q + r is divisible by 11 exactly when n is.",
   "Five-digit multiples of 11 run from 10010 to 99990: (99990 − 10010)/11 + 1 = 8181."],
  "n = 10010: q = 100, r = 10, sum 110 = 11 · 10.",
  "Counting all five-digit numbers divided by 11 (about 8182) without checking the ends.",
  ["8180", "8181", "8182", "9000", "9090"])

q(A + "19", "A parabola y = ax² + bx + c is reflected in the x-axis. The parabola and its reflection are shifted 5 units left and right in opposite directions, giving y = f(x) and y = g(x). What is the graph of f + g?", "(D) a non-horizontal line",
  "The reflection is the negative, so in f + g the x² terms cancel. Check what survives.",
  ["f(x) = a(x − 5)² + b(x − 5) + c and g(x) = −a(x + 5)² − b(x + 5) − c.",
   "Adding: a[(x − 5)² − (x + 5)²] − 10b = −20ax − 10b.",
   "a ≠ 0, so this is a line with non-zero slope."],
  "Try y = x²: f + g = (x − 5)² − (x + 5)² = −20x.",
  "Assuming the sum is zero because a curve and its reflection cancel; the shifts stop that.",
  ["a parabola tangent to the x-axis", "a parabola not tangent to the x-axis", "a horizontal line", "a non-horizontal line", "the graph of a cubic"])

q(A + "20", "How many 15-letter words use five A's, five B's and five C's, with no A in the first five letters, no B in the middle five and no C in the last five?", "(A) the sum over k from 0 to 5 of C(5, k)³",
  "Once you know how many B's sit in the first block, every other count is forced.",
  ["Say the first block has k B's and 5 − k C's.",
   "The other 5 − k B's must be in the last block, which then has k A's. The middle block gets 5 − k A's and k C's.",
   "Each block can arrange its letters in C(5, k) ways, so there are C(5, k)³ words for this k. Add over k."],
  "The total is 2252, much less than 15!/(5!)³ = 756756, as it should be with the restrictions.",
  "Multiplying choices for each block independently, which ignores that the counts must match.",
  ["Σ C(5, k)³", "3⁵ · 2⁵", "2¹⁵", "15!/(5!)³", "3¹⁵"])

q(A + "21", "P(x) = x⁵ + ax⁴ + bx³ + cx² + dx + e has five different real zeros, one of them 0. Which coefficient cannot be zero?", "(D) d",
  "A zero at 0 means e = 0, and P(x) = x · Q(x) with Q having four other zeros.",
  ["Q(x) = x⁴ + ax³ + bx² + cx + d has four different non-zero zeros.", "d is the product of those zeros, so d ≠ 0."],
  "x(x² − 1)(x² − 4) has a = c = e = 0 and b = −5, d = 4, showing the others can be 0.",
  "Choosing e, which must be zero, not non-zero.",
  ["a", "b", "c", "d", "e"])

q(A + "22", "A starts at (0, 0) and moves one step right or up at random each turn. B starts at (5, 7) and moves left or down at random. They move at the same time. Which is closest to the chance they meet?", "(C) 0.20",
  "They are 12 steps apart, so they can only meet after 6 steps each, on the line x + y = 6.",
  ["A reaches (i, 6 − i) with chance C(6, i)/2⁶.",
   "B reaches the same point with 5 − i left steps among 6: chance C(6, 5 − i)/2⁶.",
   "Summing over i: Σ C(6, i)C(6, 5 − i) = C(12, 5) = 792, so the chance is 792/4096 ≈ 0.19."],
  "792/4096 = 0.193..., nearest to 0.20.",
  "Letting them meet at different times; they move together.",
  ["0.10", "0.15", "0.20", "0.25", "0.30"])

q(A + "23", "How many perfect squares divide 1! · 2! · 3! · ⋯ · 9!?", "(B) 672",
  "Find the prime factorisation, then count square divisors: each exponent can be any even number up to the available power.",
  ["Counting the factors: the product is 2³⁰ · 3¹³ · 5⁵ · 7³.",
   "A square divisor uses even exponents: 0 to 30 gives 16 choices for 2, 0 to 12 gives 7 for 3, 0 to 4 gives 3 for 5, 0 to 2 gives 2 for 7.",
   "16 · 7 · 3 · 2 = 672."],
  "A computer factorisation of the product gives the same exponents.",
  "Counting 15 instead of 16 choices for the exponent of 2 (forgetting 0).",
  ["504", "672", "864", "936", "1008"])

q(A + "24", "If a ≥ b > 1, what is the largest value of log_a(a/b) + log_b(b/a)?", "(B) 0",
  "Split each log and set t = log_a b, so log_b a = 1/t.",
  ["The sum is (1 − t) + (1 − 1/t) = 2 − (t + 1/t).",
   "t > 0, and t + 1/t ≥ 2, so the sum is at most 0, reached when a = b."],
  "a = b = 3: both logs are log 1 = 0.",
  "Missing that t + 1/t is at least 2 for positive t.",
  ["−2", "0", "2", "3", "4"])

q(A + "25", "Let f(x) = √(ax² + bx). For how many real a is there a positive b making the domain of f equal to its range?", "(C) 2",
  "The range is always inside [0, ∞), so the domain must be too. Check a = 0, a > 0 and a < 0.",
  ["a = 0: f = √(bx) has domain and range [0, ∞). Works.",
   "a > 0: the domain includes negative numbers, so it cannot match the range. Fails.",
   "a < 0: domain [0, −b/a], range [0, b/(2√(−a))]. Equal when 2√(−a) = −a, that is a = −4.",
   "Two values: 0 and −4."],
  "a = −4, b = 4: f = √(4x − 4x²) has domain [0, 1] and largest value 1 at x = 1/2.",
  "Forgetting the linear case a = 0.",
  ["0", "1", "2", "3", "infinitely many"])
