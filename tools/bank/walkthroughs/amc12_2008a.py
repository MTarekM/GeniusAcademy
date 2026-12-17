"""AMC 12A 2008: our own restatements and student-friendly solutions.

All 25 problems. Pictures (9, 11, 22) are described in words.
Answers match the official key; 11 and 15-25 were rechecked by code on 2026-12-17.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2008-Q"

q(A + "1", "A doughnut machine starts at 8:30 AM. By 11:10 AM it has done one third of the day's job. When does it finish?", "(D) 4:30 PM",
  "Time for one third × 3 = time for the whole job.",
  ["8:30 to 11:10 is 2 h 40 min.", "The whole job takes 3 × 2 h 40 min = 8 h.", "8:30 AM + 8 h = 4:30 PM."],
  "At 11:10 one third is done, at 1:50 two thirds, at 4:30 all of it ✓.",
  "Adding 2 × 2 h 40 min (the remaining two thirds) to 8:30 instead of to 11:10, which gives 1:50 PM.",
  ["1:50 PM", "3:00 PM", "3:30 PM", "4:30 PM", "5:50 PM"])

q(A + "2", "What is the reciprocal of 1/2 + 2/3?", "(A) 6/7",
  "Add the fractions first, then flip.",
  ["1/2 + 2/3 = 3/6 + 4/6 = 7/6.", "The reciprocal of 7/6 is 6/7."],
  "7/6 × 6/7 = 1 ✓.",
  "Flipping each fraction first: 2 + 3/2 = 7/2 is the sum of reciprocals, not the reciprocal of the sum.",
  ["6/7", "7/6", "5/3", "3", "7/2"])

q(A + "3", "Two thirds of 10 bananas are worth as much as 8 oranges. How many oranges are worth as much as half of 5 bananas?", "(C) 3",
  "Find what one banana is worth in oranges.",
  ["2/3 of 10 bananas is 20/3 bananas, worth 8 oranges, so 1 banana = 8 × 3/20 = 6/5 orange.", "Half of 5 bananas is 5/2 bananas, worth 5/2 × 6/5 = 3 oranges."],
  "20/3 bananas = 8 oranges and 5/2 bananas is 3/8 of 20/3, so 3/8 of 8 = 3 ✓.",
  "Working with 10 bananas instead of 2/3 of 10.",
  ["2", "5/2", "3", "7/2", "4"])

q(A + "4", "Find the product (8/4)·(12/8)·(16/12)·…·((4n + 4)/(4n))·…·(2008/2004).", "(B) 502",
  "Each top cancels the next bottom (a 'telescoping' product).",
  ["8 cancels 8, 12 cancels 12, and so on.", "Only the last top 2008 and the first bottom 4 remain: 2008/4 = 502."],
  "Short version: (8/4)(12/8) = 12/4 = 3, the pattern 'last top over 4' ✓.",
  "Counting the factors and multiplying, instead of noticing the cancelling.",
  ["251", "502", "1004", "2008", "4016"])

q(A + "5", "2x/3 − x/6 is a whole number. Which must be true about x?", "(B) x is even, but not necessarily a multiple of 3",
  "Simplify the expression first.",
  ["2x/3 − x/6 = 4x/6 − x/6 = 3x/6 = x/2.", "x/2 is a whole number exactly when x is even. x = 2 works and is not a multiple of 3."],
  "x = 2 gives 4/3 − 1/3 = 1, a whole number ✓.",
  "Seeing the 3 and 6 in the denominators and assuming x must be a multiple of 3 or 6.",
  ["It is negative", "It is even, but not necessarily a multiple of 3", "It is a multiple of 3, but not necessarily even", "It is a multiple of 6, but not necessarily a multiple of 12", "It is a multiple of 12"])

q(A + "6", "Store A gives 15% off the sticker price and then a $90 rebate. Store B gives 25% off. Buying at A saves $15 compared with B. What is the sticker price?", "(A) $750",
  "Write each store's price in terms of the sticker price p and compare.",
  ["A: 0.85p − 90. B: 0.75p.", "A is $15 cheaper: 0.75p − (0.85p − 90) = 15, so 90 − 0.1p = 15 and p = 750."],
  "A: 637.50 − 90 = 547.50; B: 562.50; difference 15 ✓.",
  "Writing the difference the wrong way round and getting p = 1050.",
  ["750", "900", "1000", "1050", "1500"])

q(A + "7", "A boat 1 mile from shore leaks 10 gallons per minute and sinks if it holds more than 30 gallons. It is rowed to shore at 4 miles per hour while water is bailed out. What is the slowest bailing rate that keeps it afloat?", "(D) 8 gallons per minute",
  "Find how long the trip takes, then how much net water the boat may gain per minute.",
  ["1 mile at 4 mph takes 15 minutes.", "At most 30 gallons may build up: net inflow ≤ 30/15 = 2 gallons per minute.", "So bailing ≥ 10 − 2 = 8 gallons per minute."],
  "At 8 gal/min the boat gains 2 gal/min × 15 min = 30 gallons, just enough ✓.",
  "Answering 2 (the net rate) instead of the bailing rate.",
  ["2", "4", "6", "8", "10"])

q(A + "8", "A cube's surface area is twice that of a cube of volume 1. What is its volume?", "(C) 2√2",
  "Area scales with the side squared, volume with the side cubed.",
  ["The unit cube has side 1 and area 6. The new cube has area 12, so 6s² = 12 and s = √2.", "Volume s³ = 2√2."],
  "Area ×2 means side ×√2 and volume ×(√2)³ = 2√2 ✓.",
  "Doubling the volume too (answer 2).",
  ["√2", "2", "2√2", "4", "8"])

q(A + "9", "An old TV screen has width : height = 4 : 3 and a 27-inch diagonal. A movie with width : height = 2 : 1 fills the full width, with equal dark strips at the top and bottom. How tall is each strip?", "(D) 2.7 inches",
  "Use the 3-4-5 triangle to get the screen's size, then the movie's height from its width.",
  ["Width : height : diagonal = 4 : 3 : 5, so 27 inches is 5 parts of 5.4: width 21.6, height 16.2.", "The movie is 21.6 wide and 21.6/2 = 10.8 tall.", "Dark space 16.2 − 10.8 = 5.4, split into two strips of 2.7."],
  "21.6² + 16.2² = 729 = 27² ✓.",
  "Forgetting to split the dark space between top and bottom (answer 5.4).",
  ["2", "2.25", "2.5", "2.7", "3"])

q(A + "10", "Doug paints a room in 5 hours and Dave in 7 hours. Working together, with a 1-hour lunch break, they take t hours in total. Which equation does t satisfy?", "(D) (1/5 + 1/7)(t − 1) = 1",
  "Add the rates; they work for t − 1 hours.",
  ["Together they paint 1/5 + 1/7 of the room per hour.", "They actually work t − 1 hours and paint one room: (1/5 + 1/7)(t − 1) = 1."],
  "This gives t − 1 = 35/12, so t ≈ 3.9 hours, sensible since alone the faster one needs 5 ✓.",
  "Using t + 1 (adding the lunch hour instead of removing it).",
  ["(1/5 + 1/7)(t + 1) = 1", "(1/5 + 1/7)t + 1 = 1", "(1/5 + 1/7)t = 1", "(1/5 + 1/7)(t − 1) = 1", "(5 + 7)t = 1"])

q(A + "11", "Each of three cubes has the numbers 1, 2, 4, 8, 16, 32 on its faces, with 1 opposite 32, 2 opposite 16 and 4 opposite 8. The cubes are stacked on a table in a tower so that the 13 faces that can be seen have the largest possible total. What is it?", "(C) 164",
  "For each cube decide which faces are hidden, and hide the smallest ones allowed.",
  ["The bottom and middle cubes each hide their top and bottom, which are opposite faces. Hide the pair with the smallest sum, 4 + 8 = 12: visible 63 − 12 = 51 each.", "The top cube hides only its bottom face: hide 1, visible 62.", "Total 51 + 51 + 62 = 164."],
  "Visible faces: 4 + 4 + 5 = 13 ✓.",
  "Hiding the 1 on the lower cubes; it is opposite 32, so hiding it also hides 32.",
  ["154", "159", "164", "167", "189"])

q(A + "12", "f has domain [0, 2] and range [0, 1]. Find the domain and range of g(x) = 1 − f(x + 1).", "(B) domain [−1, 1], range [0, 1]",
  "Shift the domain, then see what 1 − (something between 0 and 1) can be.",
  ["x + 1 must lie in [0, 2], so x is in [−1, 1].", "f(x + 1) takes every value in [0, 1], so 1 − f(x + 1) also takes every value in [0, 1]."],
  "Flipping [0, 1] with 1 − y gives [0, 1] back ✓.",
  "Shifting the domain the wrong way, to [1, 3].",
  ["[−1, 1], [−1, 0]", "[−1, 1], [0, 1]", "[0, 2], [−1, 0]", "[1, 3], [−1, 0]", "[1, 3], [0, 1]"])

q(A + "13", "A, B lie on a circle with centre O and ∠AOB = 60°. A smaller circle touches the big circle from inside and touches both radii OA and OB. What is the ratio of the small circle's area to the big circle's?", "(B) 1/9",
  "The small circle's centre lies on the bisector of the 60° angle, so it is at distance 2r from O (in a 30° right triangle).",
  ["Let the big radius be R and the small one r. The small centre is on the bisector, and the radius to OA makes a 30° triangle: distance from O = r/sin 30° = 2r.", "It touches the big circle: 2r + r = R, so r = R/3.", "Area ratio (1/3)² = 1/9."],
  "r = R/3 fits: the small circle reaches from distance r to 3r = R along the bisector ✓.",
  "Taking the distance from O to the centre as r instead of 2r.",
  ["1/16", "1/9", "1/8", "1/6", "1/4"])

q(A + "14", "Find the area of the region |3x − 18| + |2y + 7| ≤ 3.", "(A) 3",
  "|u| + |v| ≤ 3 is a diamond (a square on its corner) with diagonals 6 and 6, area 18. Then undo the stretching.",
  ["Put u = 3x − 18 and v = 2y + 7: the region |u| + |v| ≤ 3 has area ½ × 6 × 6 = 18 in the (u, v) plane.", "u = 3x − 18 squeezes widths by 3 and v = 2y + 7 squeezes heights by 2, so the area in the (x, y) plane is 18/(3 × 2) = 3."],
  "Directly: the diamond's diagonals are 2 long in x (from 5 to 7) and 3 long in y, area ½ × 2 × 3 = 3 ✓.",
  "Forgetting to divide by the stretch factors and answering 18.",
  ["3", "7/2", "4", "9/2", "5"])

q(A + "15", "Let k = 2008² + 2²⁰⁰⁸. What is the last digit of k² + 2ᵏ?", "(D) 6",
  "Last digits repeat in short cycles. Powers of 2 end in 2, 4, 8, 6, repeating every 4.",
  ["2008² ends in 4. 2²⁰⁰⁸: 2008 is a multiple of 4, so it ends in 6. So k ends in 4 + 6 = 10, i.e. 0, and k² ends in 0.",
   "For 2ᵏ we need k mod 4: 2008² is a multiple of 4 and so is 2²⁰⁰⁸, so k is a multiple of 4 and 2ᵏ ends in 6.", "Last digit of k² + 2ᵏ: 0 + 6 = 6."],
  "Computing the last digits directly by code gives 6 ✓.",
  "Using k's last digit (0) for the exponent; the cycle of 2's powers depends on k mod 4, not k mod 10.",
  ["0", "2", "4", "6", "8"])

q(A + "16", "log(a³b⁷), log(a⁵b¹²), log(a⁸b¹⁵) are the first three terms of an arithmetic sequence, and its 12th term is log(bⁿ). Find n.", "(D) 112",
  "Logs turn powers into sums: write each term as (power of a)·log a + (power of b)·log b, then make the steps equal.",
  ["Let A = log a, B = log b. Terms: 3A + 7B, 5A + 12B, 8A + 15B.", "Equal steps: (2A + 5B) = (3A + 3B), so A = 2B. The terms are 13B, 22B, 31B: step 9B.", "12th term = 13B + 11 × 9B = 112B = log b¹¹²."],
  "Check the steps: 22B − 13B = 31B − 22B = 9B ✓.",
  "Not using the condition A = 2B and trying to keep a in the answer.",
  ["40", "56", "76", "112", "143"])

q(A + "17", "Start with a1 and repeat: halve an even number, or take 3 times an odd number plus 1. For how many starting values a1 ≤ 2008 is a1 smaller than each of a2, a3 and a4?", "(D) 502",
  "Any even start halves at once, so it fails. Look at odd starts by their remainder mod 4.",
  ["Even a1: a2 = a1/2 < a1, fails.", "Odd a1: a2 = 3a1 + 1 (even), a3 = (3a1 + 1)/2, bigger than a1.",
   "If a1 = 4k + 1: a3 = 6k + 2 is even, a4 = 3k + 1 < a1, fails.", "If a1 = 4k + 3: a3 = 6k + 5 is odd, a4 = 18k + 16 > a1, works.", "Numbers ≤ 2008 of the form 4k + 3: 3, 7, …, 2007, that is 502 numbers."],
  "A computer check of all a1 from 1 to 2008 gives 502 ✓.",
  "Counting all odd numbers (1004) without checking a4.",
  ["250", "251", "501", "502", "1004"])

q(A + "18", "A triangle with sides 5, 6, 7 has one corner on each of the positive x, y and z axes. O is the origin. Find the volume of the pyramid OABC.", "(C) √95",
  "Let the corners be (a,0,0), (0,b,0), (0,0,c). The sides give three equations in a², b², c²; the volume is abc/6.",
  ["a² + b² = 25, b² + c² = 36, a² + c² = 49. Adding: a² + b² + c² = 55.", "So c² = 30, a² = 19, b² = 6.", "Volume = abc/6 = √(19 × 6 × 30)/6 = √3420/6 = √95."],
  "19 + 6 = 25, 6 + 30 = 36, 19 + 30 = 49 ✓.",
  "Using ½ × base × height of the triangle 5-6-7 instead of the pyramid with corner at O.",
  ["√85", "√90", "√95", "10", "√105"])

q(A + "19", "In (1 + x + … + x²⁷)(1 + x + … + x¹⁴)², what is the coefficient of x²⁸?", "(C) 224",
  "Count the ways to write 28 = a + b + c with 0 ≤ a ≤ 27, 0 ≤ b, c ≤ 14.",
  ["For each choice of b and c (15 × 15 = 225 choices), a = 28 − b − c is fixed and lies between 0 and 28.", "It fails only if a = 28, i.e. b = c = 0. So 225 − 1 = 224."],
  "Multiplying the polynomials by computer gives 224 ✓.",
  "Forgetting that a can be at most 27, and answering 225 (not even a choice, which signals the trap).",
  ["195", "196", "224", "378", "405"])

q(A + "20", "Triangle ABC has AC = 3, BC = 4, AB = 5. D is on AB and CD bisects the right angle at C. The incircles of ADC and BCD have radii ra and rb. Find ra/rb.", "(E) (3/28)(10 − √2)",
  "Use r = 2 × area/perimeter for each small triangle. The bisector splits AB as 3 : 4 and the area as 3 : 4.",
  ["AD = 15/7, DB = 20/7. The bisector's length: CD = 12√2/7 (the right angle splits into two 45° angles).",
   "Areas: total 6, so ADC has 18/7 and BCD has 24/7.", "Perimeters: ADC = 3 + 15/7 + 12√2/7 = (36 + 12√2)/7, BCD = 4 + 20/7 + 12√2/7 = (48 + 12√2)/7.",
   "ra/rb = (18/(36 + 12√2)) ÷ (24/(48 + 12√2)) = 3(4 + √2)/(4(3 + √2)) = (3/28)(10 − √2) after rationalising."],
  "Numerically 0.9199 both ways ✓; ra < rb, as the smaller triangle should give ✓.",
  "Forgetting that the areas differ and comparing perimeters only.",
  ["(1/28)(10 − √2)", "(3/56)(10 − √2)", "(1/14)(10 − √2)", "(5/56)(10 − √2)", "(3/28)(10 − √2)"])

q(A + "21", "An arrangement (a1, a2, a3, a4, a5) of 1, 2, 3, 4, 5 is 'heavy-tailed' if a1 + a2 < a4 + a5. How many are there?", "(D) 48",
  "Choose the middle number a3 and split the other four into a front pair and a back pair. By symmetry, back > front exactly half the time unless the sums can be equal.",
  ["Fix the middle number a3. The other four numbers split into a front pair and a back pair in 3 ways (ignoring which pair is in front).",
   "If the two pairs have different sums, exactly one placement puts the bigger pair at the back, and each pair can be ordered 2 ways: 4 heavy-tailed arrangements per split.",
   "Equal sums are possible only if the other four add to an even number: a3 = 1 ({2,5},{3,4}), a3 = 3 ({1,5},{2,4}), a3 = 5 ({1,4},{2,3}). Each of these has one equal split.",
   "Unequal splits: 2 + 3 + 2 + 3 + 2 = 12, so 12 × 4 = 48 arrangements."],
  "A full computer count of the 120 arrangements gives 48 ✓.",
  "Assuming exactly half of 120 (60) work; arrangements with equal sums must be removed first.",
  ["36", "40", "44", "48", "52"])

q(A + "22", "A round table has radius 4. Six rectangular mats, each 1 wide and x long, lie on it. Each mat has the two ends of one long side on the table's edge, and each mat's inner corners touch the inner corners of its neighbours, forming a regular hexagon in the middle. Find x.", "(C) (3√7 − √3)/2",
  "Put the centre at the origin. A mat's outer side is a chord of length x; its inner corners are 1 closer to the centre and lie on the lines at ±30° from the mat's middle.",
  ["The outer side is a chord of length x, at distance √(16 − x²/4) from the centre.", "The inner side is at distance d = √(16 − x²/4) − 1, and its corners are at (d, ±x/2).",
   "Neighbouring mats meet on the line at 30°, so (x/2)/d = tan 30° = 1/√3, i.e. d = (√3/2)x.", "So √(16 − x²/4) = (√3/2)x + 1. Squaring: 16 − x²/4 = 3x²/4 + √3x + 1, i.e. x² + √3x − 15 = 0, x = (−√3 + √63)/2 = (3√7 − √3)/2."],
  "x ≈ 3.10; then d ≈ 2.69 and (x/2)/d = tan 30° ✓.",
  "Placing the corners on the table's edge at 60° spacing, as if the mats were sides of a hexagon touching the rim.",
  ["2√5 − √3", "3", "(3√7 − √3)/2", "2√3", "(5 + 2√3)/2"])

q(A + "23", "The solutions of z⁴ + 4iz³ − 6z² − 4iz − i = 0 are the corners of a convex polygon. Find its area.", "(D) 2^(5/4)",
  "The first four terms look like a binomial expansion: (z + i)⁴ = z⁴ + 4iz³ − 6z² − 4iz + 1.",
  ["So the equation is (z + i)⁴ − 1 − i = 0, i.e. (z + i)⁴ = 1 + i.", "|1 + i| = √2, so each solution has |z + i| = 2^(1/8): four points equally spaced on a circle of radius 2^(1/8), a square.",
   "A square with circumradius ρ has area 2ρ² = 2 × 2^(1/4) = 2^(5/4)."],
  "Numerically the four roots form a square of side 1.68, area 2.38 = 2^(5/4) ✓.",
  "Missing the binomial pattern because the constant term is −i, not +1.",
  ["2^(5/8)", "2^(3/4)", "2", "2^(5/4)", "2^(3/2)"])

q(A + "24", "Triangle ABC has ∠C = 60° and BC = 4. D is the midpoint of BC. What is the largest possible value of tan ∠BAD?", "(D) √3/(4√2 − 3)",
  "As A moves along the ray from C at 60°, the angle BAD is largest when the circle through B and D just touches that ray at A.",
  ["Put C at the origin, B at (4, 0), D at (2, 0), and A = t(½, √3/2).", "By the tangent-circle fact (power of the point C): CA² = CD × CB = 2 × 4 = 8, so t = 2√2.",
   "Then compute tan ∠BAD from the vectors AB and AD: it equals √3/(4√2 − 3) ≈ 0.652."],
  "A computer search over all positions of A gives a maximum of 0.6519 ✓.",
  "Trying special triangles (equilateral or right-angled), which do not give the maximum.",
  ["√3/6", "√3/3", "√3/(2√2)", "√3/(4√2 − 3)", "1"])

q(A + "25", "Points follow the rule (a(n+1), b(n+1)) = (√3·an − bn, √3·bn + an). If (a100, b100) = (2, 4), find a1 + b1.", "(D) 1/2⁹⁸",
  "Treat each point as the complex number z = a + bi. The rule is multiplication by √3 + i = 2(cos 30° + i sin 30°).",
  ["(√3 + i)(a + bi) = (√3a − b) + (√3b + a)i, so z(n+1) = (√3 + i)zn.", "z100 = (√3 + i)⁹⁹ z1. (√3 + i)⁹⁹ = 2⁹⁹(cos 2970° + i sin 2970°) = 2⁹⁹(cos 90° + i sin 90°) = 2⁹⁹ i.",
   "z1 = (2 + 4i)/(2⁹⁹ i) = (4 − 2i)/2⁹⁹. So a1 + b1 = 2/2⁹⁹ = 1/2⁹⁸."],
  "2970 = 8 × 360 + 90 ✓; a computer check of the 99 steps gives the same ✓.",
  "Counting 100 steps instead of 99 from the 1st to the 100th point.",
  ["−1/2⁹⁷", "−1/2⁹⁹", "0", "1/2⁹⁸", "1/2⁹⁶"])
