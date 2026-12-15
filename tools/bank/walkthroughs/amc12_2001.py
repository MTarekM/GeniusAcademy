"""AMC 12 2001: our own restatements and student-friendly solutions.

24 of 25 problems (problem 10 needs the official tiling picture and stays as a link).
Answers match the official key; searches and coordinates were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12-2001-Q"

q(A + "1", "Two numbers add to S. Add 3 to each, then double each. What is the new sum?", "(E) 2S + 12",
  "Follow the total, not the two numbers: each operation changes the total in a simple way.",
  ["Adding 3 to both adds 6 to the total: S + 6.", "Doubling both doubles the total: 2S + 12."],
  "Numbers 1 and 2 (S = 3): become 8 and 10, total 18 = 2 · 3 + 12.",
  "Doubling only the S and not the added 6 gives 2S + 6.",
  ["2S + 3", "3S + 2", "3S + 6", "2S + 6", "2S + 12"])

q(A + "2", "For a whole number n, P(n) is the product of its digits and S(n) is their sum. A two-digit number N equals P(N) + S(N). What is its units digit?",
  "(E) 9",
  "Write N = 10a + b and compare both sides.",
  ["10a + b = ab + a + b.", "Cancel b and a: 9a = ab, and a ≠ 0, so b = 9."],
  "N = 29: 2 · 9 + 2 + 9 = 29.",
  "Trying numbers one by one; the algebra settles it for every N at once.",
  ["2", "3", "6", "8", "9"])

q(A + "3", "A state taxes p% of the first $28,000 of income and (p + 2)% of the part above $28,000. Kristin's tax came to (p + 0.25)% of her income. What was her income?",
  "(B) $32,000",
  "Everyone pays p% on everything; the extra is 2% on the part above 28,000. Match that extra to 0.25% of the whole.",
  ["Tax = p% of I + 2% of (I − 28000).", "Set equal to p% of I + 0.25% of I: 2(I − 28000) = 0.25I.",
   "1.75I = 56000, so I = 32000."],
  "2% of 4000 = 80 and 0.25% of 32000 = 80.",
  "Thinking p must be known; it cancels.",
  ["$28,000", "$32,000", "$35,000", "$42,000", "$56,000"])

q(A + "4", "The mean of three numbers is 10 more than the smallest and 15 less than the largest. The middle number is 5. What is their sum?",
  "(D) 30",
  "Write all three numbers in terms of the mean m.",
  ["Smallest = m − 10, largest = m + 15, middle = 5.", "Their sum is 3m: (m − 10) + 5 + (m + 15) = 3m, so 2m + 10 = 3m and m = 10.",
   "The sum is 30."],
  "The numbers 0, 5, 25 have mean 10.",
  "Answering the mean (10) instead of the sum.",
  ["5", "20", "25", "30", "36"])

q(A + "5", "Which expression equals the product of all positive odd numbers below 10000?", "(D) 10000!/(2⁵⁰⁰⁰ · 5000!)",
  "Divide 10000! by the even numbers, and write the evens as 2 times something.",
  ["The even numbers 2, 4, …, 10000 multiply to 2⁵⁰⁰⁰ · (1 · 2 · ⋯ · 5000) = 2⁵⁰⁰⁰ · 5000!.",
   "So the odd numbers multiply to 10000! divided by that."],
  "Small case: 1 · 3 = 3 and 4!/(2² · 2!) = 24/8 = 3.",
  "Dividing only by 2⁵⁰⁰⁰ forgets the 1 to 5000 that remain after taking out the 2s.",
  ["10000!/(5000!)²", "10000!/2⁵⁰⁰⁰", "9999!/2⁵⁰⁰⁰", "10000!/(2⁵⁰⁰⁰ · 5000!)", "5000!/2⁵⁰⁰⁰"])

q(A + "6", "A phone number ABC-DEF-GHIJ uses ten different digits. Within each part the digits decrease. D, E, F are consecutive even digits, G, H, I, J are consecutive odd digits, and A + B + C = 9. Find A.",
  "(E) 8",
  "There are only a few options for the even and odd blocks; try each and see what digits are left for A, B, C.",
  ["The odd block is 9753 or 7531. The even block is 864, 642 or 420.",
   "With 9753 and 642 the leftover digits are 8, 1, 0, which add to 9. Every other combination leaves digits that do not add to 9.",
   "So ABC = 810 and A = 8."],
  "The number 810-642-9753 uses every digit once.",
  "Forgetting that 0 counts as an even digit, which hides the 420 and 810 options.",
  ["4", "5", "6", "7", "8"])

q(A + "7", "A charity sells 140 tickets for $2001 in total. Some sell at a whole-dollar full price and the rest at half price. How much do the full-price tickets bring in?",
  "(A) $782",
  "Double everything to avoid halves: the price times (full tickets + 140) is 4002.",
  ["Let f tickets sell at price p. Then fp + (140 − f)p/2 = 2001, so p(f + 140) = 4002.",
   "4002 = 2 · 3 · 23 · 29, and f + 140 lies between 140 and 280. The only divisor there is 174.",
   "So f = 34, p = 23, and full price brings in 34 · 23 = 782."],
  "106 half-price tickets at 11.50 bring 1219, and 782 + 1219 = 2001.",
  "Assuming the half price is a whole number too; only the full price must be.",
  ["$782", "$986", "$1158", "$1219", "$1449"])

q(A + "8", "A 252° sector of a circle of radius 10 is rolled up by joining its two straight edges. Which cone results?",
  "(C) slant height 10 and radius 7",
  "The radius of the sector becomes the slant height, and the arc becomes the base circle.",
  ["Arc length: (252/360) · 2π · 10 = 14π.", "Base circumference 2πr = 14π, so r = 7. Slant height is 10."],
  "252/360 = 7/10, and a full circle would give radius 10, so 7/10 of it gives 7.",
  "Calling 10 the height; the height is √(100 − 49) = √51.",
  ["slant height 10, radius 6", "height 10, radius 6", "slant height 10, radius 7", "height 10, radius 7", "slant height 10, radius 8"])

q(A + "9", "A function satisfies f(xy) = f(x)/y for all positive x, y, and f(500) = 3. Find f(600).", "(C) 5/2",
  "Move from 500 to 600 by multiplying by 6/5.",
  ["600 = 500 · (6/5), so use the rule with x = 500 and y = 6/5.", "f(600) = f(500)/(6/5) = 3 · 5/6 = 5/2."],
  "In general f(x) = 1500/x, and 1500/600 = 2.5.",
  "Multiplying by 6/5 instead of dividing.",
  ["1", "2", "5/2", "3", "18/5"])

q(A + "11", "A box has 3 red and 2 white chips. Chips are drawn without replacement until all the reds or all the whites are out. What is the chance the last chip drawn is white?",
  "(D) 3/5",
  "Imagine drawing all five chips anyway. The process ends on a white exactly when the whites run out first, which means the very last of the five is red.",
  ["The last chip among all five is equally likely to be any of them.", "It is red with chance 3/5."],
  "Listing the 10 equally likely colour orders confirms 6 end in red.",
  "Answering 2/5 by thinking of the last chip of all five rather than the last chip actually drawn.",
  ["3/10", "2/5", "1/2", "3/5", "7/10"])

q(A + "12", "How many whole numbers from 1 to 2001 are multiples of 3 or 4 but not of 5?", "(B) 801",
  "First count multiples of 3 or 4, then remove those that are also multiples of 5.",
  ["Multiples of 3 or 4: 667 + 500 − 166 = 1001 (subtract multiples of 12, counted twice).",
   "Of those, multiples of 5 are multiples of 15 or 20: 133 + 100 − 33 = 200.",
   "1001 − 200 = 801."],
  "About 1/2 of numbers are multiples of 3 or 4, and 4/5 of those avoid 5: 2001 · 1/2 · 4/5 ≈ 800.",
  "Forgetting to add back the overlap (multiples of 12 or 60).",
  ["768", "801", "934", "1067", "1167"])

q(A + "13", "The parabola y = ax² + bx + c with vertex (h, k) is reflected in the line y = k, giving y = dx² + ex + f. Which equals a + b + c + d + e + f?",
  "(E) 2k",
  "a + b + c is the first parabola's value at x = 1, and d + e + f is the reflected one's value there.",
  ["Reflecting in y = k sends a height y to 2k − y.", "At x = 1 the two heights add to y + (2k − y) = 2k."],
  "y = x² (vertex (0, 0)) reflects to y = −x²: 1 + (−1) = 0 = 2k.",
  "Trying to find d, e, f one by one; the x = 1 trick avoids it.",
  ["2b", "2c", "2a + 2b", "2h", "2k"])

q(A + "14", "How many different equilateral triangles in the plane of a regular nine-sided polygon have at least two of its vertices as corners?",
  "(D) 66",
  "Each pair of vertices is the side of exactly two equilateral triangles. Then fix the triangles that were counted more than once.",
  ["There are C(9, 2) = 36 pairs, giving 72 triangles.",
   "The triangles with all three corners on the polygon (A₁A₄A₇, A₂A₅A₈, A₃A₆A₉) were counted three times each, once per side.",
   "Remove the extra 2 copies of each: 72 − 6 = 66."],
  "Each of the three big triangles should be counted once, and 66 does that.",
  "Answering 72 and forgetting the triangles counted from several sides.",
  ["30", "36", "63", "66", "72"])

q(A + "15", "An insect walks on the surface of a regular tetrahedron with edge 1, from the midpoint of one edge to the midpoint of the opposite edge. What is the shortest trip?",
  "(B) 1",
  "Unfold two neighbouring faces into a flat rhombus; the shortest path becomes a straight line.",
  ["The two midpoints lie on faces that share an edge. Laid flat, those faces form a rhombus of side 1.",
   "The midpoints sit on opposite sides of the rhombus, at the same distance along them, so the straight line between them is parallel to the other sides and has length 1."],
  "The path must cross from one edge to the opposite one, so it cannot be shorter than the distance between those parallel sides, which is about 0.87; the unfolding gives exactly 1.",
  "Using the straight line through the solid (length √2/2), which leaves the surface.",
  ["√3/2", "1", "√2", "3/2", "2"])

q(A + "16", "A spider has a sock and a shoe for each of its 8 legs. In how many orders can it put all 16 on, if on each leg the sock goes on before the shoe?",
  "(D) 16!/2⁸",
  "Count all orders of the 16 items, then keep only those where each sock beats its shoe.",
  ["There are 16! orders.", "For each leg, exactly half of the orders have the sock first, and the 8 legs are independent, so divide by 2⁸."],
  "With one leg: 2!/2 = 1 order. With two legs: 4!/4 = 6, which you can list.",
  "Choosing 8! · 2⁸, which mixes up 'choose the order of legs' with 'choose sock or shoe'.",
  ["8!", "2⁸ · 8!", "(8!)²", "16!/2⁸", "16!"])

q(A + "17", "A point P is chosen at random inside the pentagon with corners (0, 2), (4, 0), (2π + 1, 0), (2π + 1, 4), (0, 4). Call the first two A and B. What is the chance that angle APB is obtuse?",
  "(C) 5/16",
  "Angle APB is obtuse exactly when P lies inside the circle with diameter AB.",
  ["The circle has centre (2, 1) and radius √5. The half on the origin side of AB lies outside the pentagon; the other half fits inside.",
   "Half-disc area: (1/2)π · 5 = 5π/2.",
   "Pentagon area: the (2π + 1) × 4 rectangle minus the corner triangle of area 4: 8π.",
   "Chance: (5π/2)/(8π) = 5/16."],
  "The half-disc reaches up to y = 1 + √5 ≈ 3.24 < 4 and right to x ≈ 4.24 < 2π + 1, so it really fits.",
  "Using the full circle's area; half of it is outside the shape.",
  ["1/5", "1/4", "5/16", "3/8", "1/2"])

q(A + "18", "Circles of radius 1 and 4 touch each other and both touch a line from the same side. A third circle between them touches both circles and the line. Find its radius.",
  "(D) 4/9",
  "Two circles of radii r and s touching each other and a line touch the line 2√(rs) apart.",
  ["The big pair touches the line 2√(1 · 4) = 4 apart.",
   "The small circle of radius r sits between, at 2√r from the first and 2√(4r) = 4√r from the second.",
   "6√r = 4, so √r = 2/3 and r = 4/9."],
  "The formula comes from a right triangle with hypotenuse r + s and height difference |r − s|.",
  "Placing the small circle outside the pair instead of in the gap between them.",
  ["1/3", "2/5", "5/12", "4/9", "1/2"])

q(A + "19", "For P(x) = x³ + ax² + bx + c, the mean of the zeros, their product and the sum of the coefficients are equal. The graph meets the y-axis at 2. Find b.",
  "(A) −11",
  "Vieta's formulas turn each description into a coefficient.",
  ["c = P(0) = 2. The product of the zeros is −c = −2.", "The mean of the zeros is −a/3 = −2, so a = 6.",
   "The sum of coefficients 1 + 6 + b + 2 = −2 gives b = −11."],
  "P(1) = 1 + 6 − 11 + 2 = −2, matching.",
  "Taking the product of zeros as +c; for a cubic with leading coefficient 1 it is −c.",
  ["−11", "−10", "−9", "1", "5"])

q(A + "20", "A = (3, 9), B = (1, 1), C = (5, 3) and D = (a, b) in the first quadrant form quadrilateral ABCD. Joining the midpoints of its sides gives a square. Find a + b.",
  "(C) 10",
  "The midpoint figure has sides parallel to the diagonals AC and BD and half as long. It is a square when the diagonals are equal and perpendicular.",
  ["AC goes (2, −6). BD must be the same length and perpendicular: (6, 2) or (−6, −2).",
   "So D = (7, 3) or (−5, −1). Only (7, 3) is in the first quadrant.",
   "a + b = 10."],
  "Midpoints (2, 5), (3, 2), (6, 3), (5, 6): each side has length √10 and neighbouring sides are perpendicular.",
  "Making ABCD itself a square; only the diagonals matter.",
  ["7", "9", "10", "12", "16"])

q(A + "21", "Positive integers a, b, c, d multiply to 8! and satisfy ab + a + b = 524, bc + b + c = 146 and cd + c + d = 104. Find a − d.",
  "(D) 10",
  "Adding 1 factors each equation: xy + x + y + 1 = (x + 1)(y + 1).",
  ["(a + 1)(b + 1) = 525, (b + 1)(c + 1) = 147, (c + 1)(d + 1) = 105.",
   "b + 1 divides both 525 and 147, so it divides 21. c + 1 divides both 147 and 105, so it divides 21 too.",
   "Trying the options with abcd = 40320 leaves b + 1 = 21, c + 1 = 7: a = 24, b = 20, c = 6, d = 14.",
   "a − d = 10."],
  "24 · 20 · 6 · 14 = 40320 = 8!.",
  "Missing the add-1 trick and trying to solve the system directly.",
  ["4", "6", "8", "10", "12"])

q(A + "22", "Rectangle ABCD has area 70. F and G split AB into three equal parts, E is the midpoint of DC, and diagonal AC meets EF at H and EG at J. Find the area of triangle EHJ.",
  "(C) 3",
  "Coordinates make this routine; the answer cannot depend on the shape, so pick a convenient width and height.",
  ["Take A = (0, 0), B = (7, 0), C = (7, 10), D = (0, 10). Then F = (7/3, 0), G = (14/3, 0), E = (3.5, 10).",
   "AC is y = (10/7)x. It meets EF at H = (2.8, 4) and EG at J = (4, 40/7).",
   "The shoelace formula for E, H, J gives area 3."],
  "Any width w and height h with wh = 70 give the same 3, because the area scales with the rectangle.",
  "Using similar triangles with the wrong pair of corresponding sides.",
  ["5/2", "35/12", "3", "7/2", "35/8"])

q(A + "23", "A degree-4 polynomial with leading coefficient 1 and integer coefficients has exactly two real zeros, both integers. Which could also be a zero?",
  "(A) (1 + i√11)/2",
  "Dividing out the two integer zeros leaves a quadratic x² + px + q with integer p and q. A complex zero must be a root of such a quadratic.",
  ["The roots of x² + px + q are (−p ± √(p² − 4q))/2.",
   "(1 + i√11)/2 is a root of x² − x + 3, which has integer coefficients.",
   "For the others the matching quadratic has a fraction: for example (1 + i)/2 needs x² − x + 1/2."],
  "(1 + i√11)/2 times its conjugate is (1 + 11)/4 = 3, and their sum is 1.",
  "Choosing (1 + i√13)/2, whose quadratic would need constant 14/4, not an integer.",
  ["(1 + i√11)/2", "(1 + i)/2", "1/2 + i", "1 + i/2", "(1 + i√13)/2"])

q(A + "24", "In triangle ABC, angle B = 45°. D is on BC with CD = 2 · BD, and angle DAB = 15°. Find angle ACB.",
  "(D) 75°",
  "Angle ADC = 60° (outside angle of triangle ABD). Drop a perpendicular from C to AD and look for isosceles triangles.",
  ["Let BD = 1, CD = 2. Let E be the foot of the perpendicular from C to AD. In the 30-60-90 triangle CDE, DE = 1 and CE = √3.",
   "DE = DB, so triangle BDE is isosceles with apex angle 120°: angle DBE = 30°.",
   "Then angle EBA = 15° = angle EAB, so EA = EB. Also angle ECB = 30° = angle EBC, so EB = EC.",
   "EA = EC with a right angle at E, so angle ECA = 45°. Angle ACB = 30° + 45° = 75°."],
  "Angles of ABC: 45°, 75°, 60° add to 180°.",
  "Trying the law of sines at once; it works but the algebra is long and easy to slip on.",
  ["54°", "60°", "72°", "75°", "90°"])

q(A + "25", "Sequences of positive numbers start x, 2000, y, … and every term after the first is 1 less than the product of its two neighbours. For how many x does 2001 appear in the sequence?",
  "(D) 4",
  "Each term is (previous + 1)/(the one before). Compute a few terms and the sequence repeats every five.",
  ["Terms: x, 2000, 2001/x, (x + 2001)/(2000x), (x + 1)/2000, then x again.",
   "Set each of the five to 2001: x = 2001; 2001/x = 2001 gives x = 1; (x + 2001)/(2000x) = 2001 gives x = 2001/4001999; (x + 1)/2000 = 2001 gives x = 4001999.",
   "The term 2000 is never 2001, so there are 4 values."],
  "With x = 1 the sequence is 1, 2000, 2001, 1, 1, 1, 2000, …",
  "Missing that the sequence repeats, and searching forever.",
  ["1", "2", "3", "4", "more than 4"])
