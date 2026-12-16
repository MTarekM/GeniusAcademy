"""AMC 12A 2006: our own restatements and student-friendly solutions.

23 of 25 problems (6 and 17 depend on the official pictures and stay as links).
Answers match the official key; 20, 22 and 25 were rechecked by code on 2026-12-16.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2006-Q"

q(A + "1", "Sandwiches cost $3 and sodas $2. What do 5 sandwiches and 8 sodas cost?", "(A) $31",
  "Multiply each price by its count and add.",
  ["5 × 3 = 15 and 8 × 2 = 16.", "15 + 16 = 31."],
  "Round check: 13 items at about $2.40 each is about $31.",
  "Swapping the counts (5 sodas, 8 sandwiches) and getting 34.",
  ["31", "32", "33", "34", "35"])

q(A + "2", "x ⊗ y means x³ − y. What is h ⊗ (h ⊗ h)?", "(C) h",
  "Work from the inside out.",
  ["h ⊗ h = h³ − h.", "h ⊗ (h³ − h) = h³ − (h³ − h) = h."],
  "With h = 2: 2 ⊗ 2 = 6 and 2 ⊗ 6 = 8 − 6 = 2 ✓.",
  "Dropping the brackets and getting h³ − h³ − h = −h.",
  ["−h", "0", "h", "2h", "h³"])

q(A + "3", "Mary's age to Alice's age is 3 : 5, and Alice is 30. How old is Mary?", "(B) 18",
  "Alice's 5 parts are 30 years, so one part is 6.",
  ["One part = 30 ÷ 5 = 6.", "Mary = 3 parts = 18."],
  "18 : 30 = 3 : 5 ✓.",
  "Scaling the wrong way and answering 50.",
  ["15", "18", "20", "24", "50"])

q(A + "4", "A 12-hour digital watch shows hours and minutes. What is the largest possible sum of the digits shown?", "(E) 23",
  "Choose the hour and the minutes separately to make each digit sum as big as possible.",
  ["Hours go from 1 to 12; the largest digit sum is 9 (at 9 o'clock).", "Minutes go from 00 to 59; the largest digit sum is 5 + 9 = 14.", "9 + 14 = 23 at 9:59."],
  "12 gives only 3 and 11 gives 2, so 9 really is the best hour.",
  "Using a 24-hour clock (19:59 gives 24), which this watch does not show.",
  ["17", "19", "21", "22", "23"])

q(A + "5", "A pizza has 8 slices and costs $8 plain, plus $2 for anchovies on half of it. Dave eats all the anchovy slices and one plain slice; Doug eats the rest. Each pays for what he ate. How much more does Dave pay?", "(D) $4",
  "Price each kind of slice.",
  ["Plain slice: $1. Anchovy slice: $1 + $2 ÷ 4 = $1.50.", "Dave: 4 × 1.50 + 1 = $7. Doug: 3 plain slices = $3.", "Difference $4."],
  "7 + 3 = 10, the whole bill.",
  "Splitting the $2 extra between both of them.",
  ["1", "2", "3", "4", "5"])

q(A + "7", "Mary is 20% older than Sally, Sally is 40% younger than Danielle, and their ages add to 23.2 years. How old will Mary be at her next birthday?", "(B) 8",
  "Write every age in terms of Danielle's.",
  ["Danielle d, Sally 0.6d, Mary 1.2 × 0.6d = 0.72d.", "2.32d = 23.2, so d = 10 and Mary is 7.2.", "Her next birthday is her 8th."],
  "10 + 6 + 7.2 = 23.2.",
  "Answering 7, her age now.",
  ["7", "8", "9", "10", "11"])

q(A + "8", "How many sets of two or more consecutive positive whole numbers add up to 15?", "(C) 3",
  "Try lengths 2, 3, 4, 5: the middle of the run is 15 divided by the length.",
  ["Length 2: 7 + 8. Length 3: 4 + 5 + 6.", "Length 4: a + (a + 1) + (a + 2) + (a + 3) = 4a + 6 = 15 has no whole-number a.", "Length 5: 1 + 2 + 3 + 4 + 5. Length 6 or more is too big."],
  "Three sets: {7, 8}, {4, 5, 6}, {1, 2, 3, 4, 5}.",
  "Counting 15 by itself, which is not two or more numbers.",
  ["1", "2", "3", "4", "5"])

q(A + "9", "Oscar buys 13 pencils and 3 erasers for $1.00. Each price is a whole number of cents, and a pencil costs more than an eraser. What do one pencil and one eraser cost together?", "(A) 10 cents",
  "13p + 3e = 100 with whole numbers; try the few possible p.",
  ["100 − 13p must be a positive multiple of 3, so p is 1, 4 or 7.", "p = 1 or 4 makes the eraser dearer (e = 29 or 16).", "p = 7 gives e = 3. Together 10 cents."],
  "13 × 7 + 3 × 3 = 91 + 9 = 100.",
  "Ignoring the condition that a pencil costs more.",
  ["10", "12", "15", "18", "20"])

q(A + "10", "For how many real x is √(120 − √x) a whole number?", "(E) 11",
  "Call the whole number k and see which k are possible.",
  ["√(120 − √x) = k means √x = 120 − k², which must be at least 0.", "So k² ≤ 120, giving k = 0, 1, …, 10.", "Each k gives one x = (120 − k²)². That is 11 values."],
  "k = 10: x = 400, and √(120 − 20) = 10 ✓.",
  "Forgetting k = 0 (x = 14400).",
  ["3", "6", "9", "10", "11"])

q(A + "11", "What does the graph of (x + y)² = x² + y² look like?", "(C) two lines",
  "Expand and cancel.",
  ["x² + 2xy + y² = x² + y² gives 2xy = 0.", "So x = 0 or y = 0: the two axes."],
  "(3, 0) and (0, 5) both satisfy it; (1, 1) does not.",
  "Thinking (x + y)² always equals x² + y², and answering the whole plane.",
  ["the empty set", "one point", "two lines", "a circle", "the entire plane"])

q(A + "12", "Rings 1 cm thick hang in a chain from a peg. The top ring is 20 cm across on the outside, each ring below is 1 cm less across, and the bottom one is 3 cm. How far is it from the top of the top ring to the bottom of the bottom ring?", "(B) 173 cm",
  "Each ring sits inside the one above, so the chain's length is the inside heights added up, plus the top and bottom thickness.",
  ["Inside diameters run 18, 17, …, 1 (each outside diameter minus 2).", "They add to 18 · 19 / 2 = 171.", "Add 1 cm for the top of the top ring and 1 cm for the bottom of the bottom ring: 173."],
  "With just two rings (20 and 19), the length is 18 + 17 + 2 = 37 = 20 + 19 − 2 ✓.",
  "Adding the outside diameters, which counts each overlap twice.",
  ["171", "173", "182", "188", "210"])

q(A + "13", "The corners of a 3-4-5 right triangle are the centres of three circles that touch each other from outside. What is the total area of the circles?", "(E) 14π",
  "Each side is the sum of the two radii at its ends.",
  ["r₁ + r₂ = 3, r₁ + r₃ = 4, r₂ + r₃ = 5. Adding: r₁ + r₂ + r₃ = 6.", "So r₃ = 3, r₂ = 2, r₁ = 1.", "Area = π(1 + 4 + 9) = 14π."],
  "1 + 2 = 3, 1 + 3 = 4, 2 + 3 = 5 ✓.",
  "Using the sides as radii.",
  ["12π", "25π/2", "13π", "27π/2", "14π"])

q(A + "14", "Pigs are worth $300 and goats $210. Debts are paid in pigs or goats, with change given in pigs or goats. What is the smallest positive debt that can be settled?", "(C) $30",
  "Any debt that can be settled is 300a + 210b for whole numbers a, b (positive or negative). The smallest positive such number is the gcd.",
  ["gcd(300, 210) = 30.", "30 = 300 · (−2) + 210 · 3: pay 3 goats and get 2 pigs back."],
  "630 − 600 = 30 ✓.",
  "Picking $10 or $5 without checking that 300a + 210b can reach them; every such sum is a multiple of 30.",
  ["$5", "$10", "$30", "$90", "$210"])

q(A + "15", "cos x = 0 and cos(x + z) = ½. What is the smallest positive value of z?", "(A) π/6",
  "List the angles: x is π/2 or 3π/2 (plus full turns), and x + z is ±π/3 plus full turns. Find the smallest positive gap.",
  ["Take x = 3π/2 (the same as −π/2).", "x + z = π/3 gives z = π/3 + π/2 = 5π/6; x + z = −π/3 gives z = π/2 − π/3 = π/6.", "From x = π/2 the gaps are bigger, so the smallest is π/6."],
  "cos(−π/2 + π/6) = cos(−π/3) = ½ ✓.",
  "Only trying x = π/2 and answering 7π/6.",
  ["π/6", "π/3", "π/2", "5π/6", "7π/6"])

q(A + "16", "Circles with centres A and B have radii 3 and 8. A tangent that crosses between them (an internal tangent) touches them at C and D. AB and CD meet at E, and AE = 5. Find CD.", "(B) 44/3",
  "Triangles ACE and BDE are both right-angled (at C and D) with equal angles at E, so they are similar with ratio 3 : 8.",
  ["In triangle ACE: AC = 3, AE = 5, so CE = 4.", "Scale by 8/3: DE = 4 · 8/3 = 32/3.", "CD = CE + DE = 4 + 32/3 = 44/3."],
  "BE = 5 · 8/3 = 40/3, and 8² + (32/3)² = (40/3)² ✓.",
  "Using the wrong scale factor 3/8.",
  ["13", "44/3", "√221", "√255", "55/3"])

q(A + "18", "f satisfies f(x) + f(1/x) = x for every x in its domain, and 1/x is in the domain whenever x is. What is the largest possible domain?", "(E) {−1, 1}",
  "Swap x and 1/x in the rule and compare.",
  ["The rule at 1/x says f(1/x) + f(x) = 1/x.", "The left sides are equal, so x = 1/x, which means x = 1 or x = −1.", "These work with f(1) = ½ and f(−1) = −½."],
  "f(1) + f(1) = 1 ✓ and f(−1) + f(−1) = −1 ✓.",
  "Answering ‘all x ≠ 0’ because 1/x only needs x ≠ 0.",
  ["{x | x ≠ 0}", "{x | x < 0}", "{x | x > 0}", "{x | x ≠ −1, 0, 1}", "{−1, 1}"])

q(A + "19", "Circles with centres (2, 4) and (14, 9) have radii 4 and 9. A common outer tangent has the form y = mx + b with m > 0. Find b.", "(E) 912/119",
  "Both circles touch the x-axis, so the x-axis is one outer tangent. The other is its mirror image in the line through the centres.",
  ["The outer tangents meet where the centres line crosses the x-axis. The centres line has slope 5/12 and meets y = 0 at x = −38/5.",
   "If the centres line makes angle θ with the x-axis (tan θ = 5/12), the mirror tangent makes angle 2θ: tan 2θ = (10/12)/(1 − 25/144) = 120/119.",
   "y = (120/119)(x + 38/5), so b = (120/119)(38/5) = 912/119."],
  "The distance from (2, 4) to this line works out to 4, the radius ✓.",
  "Using the slope 5/12 of the centres line itself.",
  ["908/119", "909/119", "130/17", "911/119", "912/119"])

q(A + "20", "A bug starts at a corner of a cube and moves along edges, choosing one of the 3 edges at random each time. What is the probability that after 7 moves it has visited every corner exactly once?", "(C) 2/243",
  "Count the paths of 7 moves that visit all 8 corners once, and divide by 3⁷.",
  ["Each first move is the same up to turning the cube, so count paths after a fixed first move and multiply by 3.",
   "Listing them carefully (or by computer) gives 18 such paths in total.", "18/3⁷ = 18/2187 = 2/243."],
  "A computer search of all 2187 move sequences finds exactly 18 that work.",
  "Forgetting that the bug can never revisit a corner, so many early choices are forced.",
  ["1/2187", "1/729", "2/243", "1/81", "5/243"])

q(A + "21", "S₁ is the set of points with log(1 + x² + y²) ≤ 1 + log(x + y), and S₂ those with log(2 + x² + y²) ≤ 2 + log(x + y) (base 10). What is area(S₂) ÷ area(S₁)?", "(E) 102",
  "Remove the logs; each set becomes a disk.",
  ["S₁: 1 + x² + y² ≤ 10(x + y), i.e. (x − 5)² + (y − 5)² ≤ 49.", "S₂: 2 + x² + y² ≤ 100(x + y), i.e. (x − 50)² + (y − 50)² ≤ 4998.",
   "Both disks lie where x + y > 0, so the logs are defined. Ratio of areas 4998/49 = 102."],
  "The ratio of the squared radii is the ratio of the areas.",
  "Forgetting the 1 and 2 inside the logs and answering 100.",
  ["98", "99", "100", "101", "102"])

q(A + "22", "A circle of radius r has the same centre as a regular hexagon of side 2 and lies outside it. From a random point of the circle, the probability of seeing three whole sides of the hexagon is ½. Find r.", "(D) 3√2 + √6",
  "You see a whole side exactly when you are beyond the line that side lies on. Three sides are seen near the direction of a side's middle, out to where you cross the lines of its two neighbours.",
  ["Each side's line is √3 from the centre. A point at angle δ from a side's middle direction is beyond the neighbouring sides' lines when r cos(60° + |δ|) > √3.",
   "Probability ½ means this holds for half of each 60° slice: |δ| < 15°.", "So r cos 75° = √3, and r = √3/cos 75° = 4√3/(√6 − √2) = 3√2 + √6."],
  "A numerical sweep round the circle at this r gives a fraction of 0.5000.",
  "Thinking you can see three sides from anywhere outside the hexagon.",
  ["2√2 + 2√3", "3√3 + √2", "2√6 + √3", "3√2 + √6", "6√2 − √3"])

q(A + "23", "A(S) replaces a sequence by the averages of neighbouring pairs. Starting from S = (1, x, x², …, x¹⁰⁰) with x > 0, doing A 100 times leaves one number, 1/2⁵⁰. Find x.", "(B) √2 − 1",
  "Repeated averaging builds Pascal's triangle: after 100 steps the number is Σ C(100, k) xᵏ / 2¹⁰⁰.",
  ["Each averaging adds neighbours and halves, like one row of Pascal's triangle.", "So the result is (1 + x)¹⁰⁰ / 2¹⁰⁰.", "(1 + x)¹⁰⁰ = 2⁵⁰ gives 1 + x = √2 and x = √2 − 1."],
  "With 2 terms (1, x) one step gives (1 + x)/2, matching the pattern.",
  "Forgetting the 2¹⁰⁰ from the 100 halvings.",
  ["1 − √2/2", "√2 − 1", "1/2", "2 − √2", "√2/2"])

q(A + "24", "(x + y + z)²⁰⁰⁶ + (x − y − z)²⁰⁰⁶ is expanded and like terms are combined. How many terms are left?", "(D) 1,008,016",
  "A term xᵃyᵇzᶜ appears in both expansions with signs that cancel when b + c is odd and add when b + c is even, i.e. when a is even.",
  ["Terms survive exactly when a is even.", "For each such a, b + c = 2006 − a gives 2007 − a choices.", "Sum for a = 0, 2, …, 2006: 2007 + 2005 + ⋯ + 1 = 1004² = 1,008,016."],
  "The sum of the first 1004 odd numbers is 1004².",
  "Counting all terms of one expansion without the cancellations.",
  ["6018", "671,676", "1,007,514", "1,008,016", "2,015,028"])

q(A + "25", "How many non-empty subsets S of {1, …, 15} have no two consecutive numbers and, if S has k elements, contain no number below k?", "(E) 405",
  "For a fixed size k, choose k non-neighbouring numbers from k to 15. That count has a standard formula.",
  ["Choosing k numbers with no two consecutive from m numbers can be done in C(m − k + 1, k) ways.",
   "Here m = 16 − k, so the count is C(17 − 2k, k).", "k = 1 to 5: 15 + 78 + 165 + 126 + 21 = 405 (k = 6 gives 0)."],
  "A computer check of all 2¹⁵ subsets gives 405.",
  "Forgetting the second condition and counting all subsets without neighbours (that gives 1596).",
  ["277", "311", "376", "377", "405"])
