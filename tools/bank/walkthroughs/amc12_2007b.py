"""AMC 12B 2007: our own restatements and student-friendly solutions.

All 25 problems. Problem 3 has an official picture; our restatement describes it.
Answers match the official key; 13, 16, 18, 20-25 were rechecked by code on 2026-12-16.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2007-Q"

q(A + "1", "Each of 3 bedrooms is 12 ft long, 10 ft wide and 8 ft high. Doors and windows take up 60 sq ft of wall per room and are not painted. How many square feet of wall get painted?", "(E) 876",
  "Find the wall area of one room (four walls, no floor or ceiling), take off the doors and windows, then multiply by 3.",
  ["Two walls are 12 × 8 = 96 and two are 10 × 8 = 80: total 2 × 96 + 2 × 80 = 352.", "Minus 60 gives 292 per room.", "3 × 292 = 876."],
  "Perimeter 44 ft × height 8 ft = 352 ✓.",
  "Adding the ceiling, or forgetting to multiply by 3 rooms.",
  ["678", "768", "786", "867", "876"])

q(A + "2", "A student drives 120 miles home at 30 miles per gallon and 120 miles back at 20 miles per gallon. What is the average mileage for the round trip?", "(B) 24",
  "Average mileage is total miles over total gallons, not the average of 30 and 20.",
  ["Going: 120 ÷ 30 = 4 gallons. Coming back: 120 ÷ 20 = 6 gallons.", "240 miles ÷ 10 gallons = 24 mpg."],
  "More gallons are used at 20 mpg, so the answer should be below 25 ✓.",
  "Averaging the two mileages to get 25.",
  ["22", "24", "25", "26", "28"])

q(A + "3", "O is the centre of the circle through A, B, C and lies inside the triangle. ∠BOC = 120° and ∠AOB = 140°. Find ∠ABC.", "(D) 50°",
  "An angle at the circle is half the central angle on the same arc. ∠ABC stands on arc AC.",
  ["The three central angles add to 360°, so ∠AOC = 360 − 120 − 140 = 100°.", "∠ABC = 100° ÷ 2 = 50°."],
  "Similarly ∠BAC = 60° and ∠ACB = 70°; 50 + 60 + 70 = 180 ✓.",
  "Halving the wrong central angle (120° or 140°).",
  ["35", "40", "45", "50", "60"])

q(A + "4", "3 bananas cost the same as 2 apples, and 6 apples cost the same as 4 oranges. How many oranges cost the same as 18 bananas?", "(B) 8",
  "Convert step by step: bananas to apples, then apples to oranges.",
  ["18 bananas = 6 × 3 bananas = 6 × 2 apples = 12 apples.", "12 apples = 2 × 6 apples = 2 × 4 oranges = 8 oranges."],
  "Price ratio check: banana : apple : orange = 2 : 3 : 4.5. 18 × 2 = 36 = 8 × 4.5 ✓.",
  "Multiplying the ratios the wrong way and getting 27.",
  ["6", "8", "9", "12", "18"])

q(A + "5", "A contest gives 6 points for a right answer, 0 for a wrong one and 1.5 for a blank. Sarah leaves 3 of 25 blank and tries the other 22. How many must she get right to score at least 100?", "(D) 16",
  "The blanks are worth a fixed 4.5 points; the rest must come from right answers.",
  ["She needs 100 − 4.5 = 95.5 more points.", "6k ≥ 95.5 means k ≥ 15.9…, so k = 16."],
  "16 right: 96 + 4.5 = 100.5 ✓. 15 right: 90 + 4.5 = 94.5, not enough.",
  "Forgetting the blank points and dividing 100 by 6.",
  ["13", "14", "15", "16", "17"])

q(A + "6", "Triangle ABC has AB = 5, BC = 6, AC = 7. Two bugs start at A at the same time and crawl round the edges in opposite directions at the same speed. They meet at D. Find BD.", "(D) 4",
  "Together they cover the whole perimeter, and they go equally far.",
  ["Perimeter = 18, so each bug crawls 9.", "The bug going A → B goes 5 to reach B, then 4 more along BC. So BD = 4."],
  "The other bug goes 7 along AC and 2 along CB; 4 + 2 = 6 = BC ✓.",
  "Measuring from C instead of B (giving 2).",
  ["1", "2", "3", "4", "5"])

q(A + "7", "Convex pentagon ABCDE has all sides equal and ∠A = ∠B = 90°. Find ∠E.", "(E) 150°",
  "Two right angles with equal sides make a square ABCE, which leaves an equilateral triangle on top.",
  ["AE and BC are both perpendicular to AB and have the same length, so ABCE is a square and CE equals the side.", "Then C, D, E form an equilateral triangle.", "∠E = 90° (from the square) + 60° (from the triangle) = 150°."],
  "Angles: 90 + 90 + 150 + 60 + 150 = 540, the angle sum of a pentagon ✓.",
  "Assuming the pentagon is regular and answering 108°.",
  ["90", "108", "120", "144", "150"])

q(A + "8", "Tom is T years old, which equals the sum of his three children's ages. N years ago his age was twice the sum of their ages then. Find T/N.", "(D) 5",
  "Going back N years takes N off Tom but 3N off the children's total.",
  ["N years ago: Tom was T − N; the children's total was T − 3N.", "T − N = 2(T − 3N) gives T = 5N.", "So T/N = 5."],
  "T = 40, N = 8: Tom was 32, children's total 40 − 24 = 16, and 32 = 2 × 16 ✓.",
  "Taking only N off the children's total and getting T/N = 1.",
  ["2", "3", "4", "5", "6"])

q(A + "9", "f(3x − 1) = x² + x + 1 for all x. Find f(5).", "(A) 7",
  "Find the x that makes 3x − 1 equal to 5.",
  ["3x − 1 = 5 gives x = 2.", "f(5) = 2² + 2 + 1 = 7."],
  "Plugging x = 2 back: 3(2) − 1 = 5 ✓.",
  "Putting x = 5 straight into x² + x + 1 and getting 31.",
  ["7", "13", "31", "111", "211"])

q(A + "10", "In a group, 40% are girls. Then 2 girls leave and 2 boys join, and now 30% are girls. How many girls were there at first?", "(C) 8",
  "The group size n does not change, so the 2 girls who left are 40% − 30% = 10% of n.",
  ["10% of n = 2, so n = 20.", "Girls at first: 40% of 20 = 8."],
  "After the swap: 6 girls out of 20 = 30% ✓.",
  "Thinking the group size changes.",
  ["4", "6", "8", "10", "12"])

q(A + "11", "The angles of quadrilateral ABCD satisfy ∠A = 2∠B = 3∠C = 4∠D. Find ∠A to the nearest degree.", "(D) 173",
  "Write every angle in terms of A and use the angle sum 360°.",
  ["A + A/2 + A/3 + A/4 = 360.", "A × 25/12 = 360, so A = 172.8°, which rounds to 173°."],
  "Angles 172.8, 86.4, 57.6, 43.2 add to 360 ✓.",
  "Using 180° as the angle sum (that is for triangles).",
  ["125", "144", "153", "173", "180"])

q(A + "12", "In a class, 10% are juniors and 90% seniors. The class average is 84, the seniors average 83, and every junior got the same score. What did each junior get?", "(C) 93",
  "The class average is a weighted average: 0.1 × junior + 0.9 × senior.",
  ["0.1J + 0.9 × 83 = 84.", "0.1J = 84 − 74.7 = 9.3, so J = 93."],
  "With 10 students: 1 junior scoring 93 plus 9 × 83 = 747 makes 840, average 84 ✓.",
  "Taking the plain average of 83 and the junior score as 84 (giving 85).",
  ["85", "88", "93", "94", "98"])

q(A + "13", "A traffic light repeats: green 30 s, yellow 3 s, red 30 s. Leah watches a random 3-second window. What is the chance she sees the colour change?", "(D) 1/7",
  "She sees a change if her window starts in the 3 seconds before one of the changes.",
  ["One cycle is 63 seconds with 3 changes.", "Each change gives 3 seconds of good start times: 9 seconds in total.", "9/63 = 1/7."],
  "A simulation by code of start times across the cycle gives 1/7 ✓.",
  "Counting only the changes into or out of yellow (2 changes, giving 2/21).",
  ["1/63", "1/21", "1/10", "1/7", "1/3"])

q(A + "14", "P is inside equilateral triangle ABC. Its distances to AB, BC, CA are 1, 2 and 3. Find AB.", "(D) 4√3",
  "Cut the triangle into three pieces from P. Their areas show that the three distances add up to the triangle's height.",
  ["Area = ½ s (1 + 2 + 3) = 3s, and also area = ½ s h. So h = 6.", "Height of an equilateral triangle is (√3/2)s, so s = 12/√3 = 4√3."],
  "h = (√3/2)(4√3) = 6 ✓.",
  "Taking the side to be the sum 6 instead of the height.",
  ["4", "3√3", "6", "4√3", "9"])

q(A + "15", "The geometric series a + ar + ar² + … has sum 7, and the terms with odd powers of r add up to 3. Find a + r.", "(E) 5/2",
  "Split into even-power and odd-power terms. Each odd term is r times the even term before it.",
  ["Even terms sum to 7 − 3 = 4, and odd terms = r × even terms, so 3 = 4r and r = 3/4.", "a/(1 − r) = 7 gives a = 7/4.", "a + r = 7/4 + 3/4 = 5/2."],
  "Odd terms: ar/(1 − r²) = (21/16)/(7/16) = 3 ✓.",
  "Using a/(1 − r) = 3 for the odd terms, forgetting they start at ar.",
  ["4/3", "12/7", "3/2", "7/3", "5/2"])

q(A + "16", "Each face of a regular tetrahedron is painted red, white or blue. Colourings that match after a rotation count as the same. How many different colourings are there?", "(A) 15",
  "Every face of a tetrahedron touches every other face, so a colouring is decided by how many faces get each colour.",
  ["With at most 3 colours on 4 faces, two faces always share a colour, and any two colourings with the same colour counts can be rotated to match.", "So count the ways to split 4 faces among 3 colours: C(6, 2) = 15."],
  "Checking all 81 colourings under the 12 rotations by code gives 15 classes ✓.",
  "Answering 81 (no rotations) or 81/12 rounded.",
  ["15", "18", "27", "54", "81"])

q(A + "17", "a is a nonzero integer and b > 0 with ab² = log₁₀ b. What is the median of {0, 1, a, b, 1/b}?", "(D) b",
  "Show that b < 1 and a < 0, then the order of the five numbers is clear.",
  ["If b ≥ 1, then log b < b², so a < 1; but a ≥ 1 is needed for ab² ≥ 0, a contradiction (and b = 1 would force a = 0).", "So 0 < b < 1, log b < 0, and therefore a < 0.", "Order: a < 0 < b < 1 < 1/b. The middle one is b."],
  "Such numbers exist: a = −1 has a solution b ≈ 0.4 of −b² = log b ✓.",
  "Assuming b > 1 without checking.",
  ["0", "1", "a", "b", "1/b"])

q(A + "18", "Digits a, b, c (a ≠ 0): the number abc is one third of the way from n² to (n + 1)², and acb is two thirds of the way. Find a + b + c.", "(C) 16",
  "The gap between the squares is 2n + 1, split into three equal steps k. Swapping the last two digits changes the number by a multiple of 9.",
  ["abc = n² + k and acb = n² + 2k with 3k = 2n + 1.", "acb − abc = 9(c − b) = k, so k is a multiple of 9 and 2n + 1 is a multiple of 27.", "Three-digit numbers need n = 13: k = 9, abc = 169 + 9 = 178 and acb = 187.", "a + b + c = 1 + 7 + 8 = 16."],
  "169 → 178 → 187 → 196 = 14², evenly spaced ✓.",
  "Missing the multiple-of-9 fact and trying every square by hand.",
  ["10", "13", "16", "18", "21"])

q(A + "19", "Rhombus ABCD with side 6 is rolled into a cylinder by taping AB to DC. The cylinder's volume is 6. Find sin ∠ABC.", "(A) π/9",
  "AB becomes the circle around the base; the distance between AB and DC becomes the cylinder's height.",
  ["Circumference 6, so the radius is 3/π.", "Volume π(3/π)² h = 9h/π = 6, so h = 2π/3.", "That height is 6 sin∠ABC, so sin∠ABC = (2π/3)/6 = π/9."],
  "π/9 ≈ 0.35, a sensible sine ✓.",
  "Using the side 6 as the height.",
  ["π/9", "1/2", "π/6", "π/4", "√3/2"])

q(A + "20", "Lines y = ax + c, y = ax + d, y = bx + c, y = bx + d bound a parallelogram of area 18. Lines y = ax + c, y = ax − d, y = bx + c, y = bx − d bound one of area 72. With a, b, c, d positive integers, find the smallest a + b + c + d.", "(D) 16",
  "Such a parallelogram has area (vertical gap)² ÷ |a − b|, so compare the two gaps.",
  ["The first has gaps d − c, the second c + d, both over the same |a − b|.", "72/18 = 4, so (c + d)² = 4(d − c)², giving d = 3c.", "First area: (2c)²/|a − b| = 18, so 2c² = 9|a − b|. c must be a multiple of 3.", "Smallest: c = 3, d = 9, |a − b| = 2 with a = 1, b = 3. Sum 16."],
  "A computer search over small a, b, c, d confirms 16 is the minimum ✓.",
  "Taking c = 1 (then |a − b| = 2/9 is not a whole number).",
  ["13", "14", "15", "16", "17"])

q(A + "21", "Write 1, 2, …, 2007 in base 3. How many are palindromes?", "(A) 100",
  "Count palindromes by length; only the 7-digit ones need care against 2007 = 2202100 in base 3.",
  ["A palindrome of length L is fixed by its first half: 2 × 3^(⌈L/2⌉ − 1) of them.", "Lengths 1 to 6: 2 + 2 + 6 + 6 + 18 + 18 = 52.", "Length 7 starting with 1: 27. Starting 20 or 21: 18. Starting 22: only 2200022, 2201022, 2202022 fit: 3.", "Total 52 + 27 + 18 + 3 = 100."],
  "A code check of every number up to 2007 counts 100 ✓.",
  "Counting all 54 seven-digit palindromes and getting 106.",
  ["100", "101", "102", "103", "104"])

q(A + "22", "Two particles move round equilateral triangle ABC in the direction A → B → C → A at the same speed, one starting at A and the other at the midpoint of BC. The midpoint of the segment joining them traces a closed path around a region R. Find area(R) / area(ABC).", "(A) 1/16",
  "Track where the midpoint is each time a particle reaches a corner; between those moments it moves in a straight line.",
  ["The midpoint path repeats after half a lap (the two particles swap roles), so it is traced twice.", "Corners of the path: when particle 1 is at A, B and halfway along AB…; these turn out to be the midpoints of the three medians.", "The triangle of median midpoints has sides 1/4 of ABC's, so its area is 1/16."],
  "Code tracing the path and using the shoelace formula gets 1/8 for two laps, so 1/16 for the region ✓.",
  "Counting the area twice because the path is traced twice.",
  ["1/16", "1/12", "1/9", "1/6", "1/4"])

q(A + "23", "How many different right triangles with whole-number legs have area equal to 3 times their perimeter?", "(A) 6",
  "Turn the condition into a factored equation in the legs.",
  ["ab/2 = 3(a + b + c), so c = ab/6 − a − b.", "Square and use c² = a² + b²: this simplifies to (a − 12)(b − 12) = 72.", "72 = 1·72 = 2·36 = 3·24 = 4·18 = 6·12 = 8·9: six pairs, giving six triangles."],
  "For example 18, 24, 30: area 216, perimeter 72, 3 × 72 = 216 ✓. A code search finds exactly 6.",
  "Counting (a, b) and (b, a) separately and getting 12.",
  ["6", "7", "8", "10", "12"])

q(A + "24", "How many pairs of positive integers (a, b) with gcd(a, b) = 1 make a/b + 14b/(9a) a whole number?", "(A) 4",
  "Combine into one fraction and use divisibility, remembering a and b share no factor.",
  ["The sum is (9a² + 14b²)/(9ab).", "a must divide 14b², and a has no factor in common with b, so a divides 14.", "9 must divide 14b², so 3 divides b; and b divides 9a², so b is 3 or 9. b = 9 fails (it needs 3 to divide a).", "b = 3 with a = 1, 2, 7, 14 all work: 4 pairs."],
  "a = 7, b = 3: 7/3 + 42/63 = 7/3 + 2/3 = 3 ✓. A code search finds exactly these four.",
  "Forgetting gcd(a, b) = 1 and expecting infinitely many.",
  ["4", "6", "9", "12", "infinitely many"])

q(A + "25", "In space, AB = BC = CD = DE = EA = 2 and ∠ABC = ∠CDE = ∠DEA = 90°. The plane of triangle ABC is parallel to DE. Find the area of triangle BDE.", "(C) 2",
  "Use coordinates with B at the origin. Because DE is perpendicular to CD and to EA, the whole climb from C to A along DE's direction is just DE itself.",
  ["Put B = (0,0,0), A = (2,0,0), C = (0,2,0). DE is horizontal; call its direction u.",
   "Projecting the path C → D → E → A onto u, only DE counts: (A − C)·u = 2. With A − C = (2, −2, 0), u = (1, 0, 0) (or its mirror case).",
   "So D = (0, y, z) and E = (2, y, z). CD = 2 and EA = 2 give (y − 2)² + z² = 4 and y² + z² = 4, so y = 1, z = √3.",
   "BD = |(0, 1, √3)| = 2, DE = 2, and BD ⊥ DE. Area = ½ × 2 × 2 = 2."],
  "All five lengths are 2 and the three right angles hold for D = (0, 1, √3), E = (2, 1, √3) (checked by code) ✓.",
  "Assuming all five points lie in one plane, which is impossible here.",
  ["√2", "√3", "2", "√5", "√6"])
