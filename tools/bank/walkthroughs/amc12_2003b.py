"""AMC 12B 2003: our own restatements and student-friendly solutions.

22 of 25 problems (3, 10 and 20 depend on the official pictures and stay as links).
Answers match the official key; counts and a probability were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2003-Q"

q(A + "1", "Simplify (2 − 4 + 6 − 8 + 10 − 12 + 14)/(3 − 6 + 9 − 12 + 15 − 18 + 21).", "(C) 2/3",
  "The bottom is the top multiplied by 3/2, term by term.",
  ["Top: pairs give −2 three times, plus 14: 8.", "Bottom: pairs give −3 three times, plus 21: 12.", "8/12 = 2/3."],
  "Each bottom term is 1.5 times the top term, so the ratio must be 2/3.",
  "Adding all terms as positive.",
  ["−1", "−2/3", "2/3", "1", "14/3"])

q(A + "2", "Al takes one green and one pink pill a day for two weeks. A green pill costs $1 more than a pink one, and all the pills cost $546. What does a green pill cost?", "(D) $20",
  "Find the cost per day first.",
  ["546 ÷ 14 = 39 per day for one green and one pink.", "g + (g − 1) = 39, so g = 20."],
  "20 + 19 = 39 and 39 × 14 = 546.",
  "Answering the daily cost 39.",
  ["7", "14", "19", "20", "39"])

q(A + "4", "Moe mows a 90 × 150 ft lawn. His mower cuts a 28-inch strip but he overlaps each strip by 4 inches. He walks at 5000 ft per hour. About how many hours does it take?", "(C) 1.35",
  "Each pass really clears 24 inches = 2 ft. Count passes and total walking.",
  ["Walking along the 150 ft side, he needs 90 ÷ 2 = 45 passes.", "Total walking 45 × 150 = 6750 ft.", "6750 ÷ 5000 = 1.35 hours."],
  "Area 13500 ft² ÷ 2 ft per pass length = 6750 ft, same as before.",
  "Using the full 28-inch width and forgetting the overlap.",
  ["0.75", "0.8", "1.35", "1.5", "3"])

q(A + "5", "A TV screen has width to height 4 : 3 and a 27-inch diagonal. Which is closest to its width?", "(D) 21.5",
  "4 : 3 with diagonal 5 is the 3-4-5 right triangle.",
  ["The diagonal is 5 parts, so one part is 27/5 = 5.4 inches.", "Width = 4 parts = 21.6 inches, closest to 21.5."],
  "21.6² + 16.2² = 729 = 27².",
  "Taking 4/7 of 27 (splitting the diagonal by 4 + 3).",
  ["20", "20.5", "21", "21.5", "22"])

q(A + "6", "In a geometric sequence the 2nd term is 2 and the 4th is 6. Which could be the first term?", "(B) −2√3/3",
  "Going from term 2 to term 4 multiplies by r², so r² = 3.",
  ["r = √3 or −√3.", "First term = 2/r = ±2/√3 = ±2√3/3. Only the negative one is offered."],
  "With r = −√3: −2√3/3, 2, −2√3, 6.",
  "Forgetting the negative ratio and choosing an answer that is not 2√3/3.",
  ["−√3", "−2√3/3", "−√3/3", "√3", "3"])

q(A + "7", "A bank holds 100 coins, all nickels, dimes and quarters, worth $8.35. What is the difference between the most and fewest dimes possible?", "(D) 64",
  "Two equations, three unknowns: eliminate nickels and see what is left.",
  ["n + d + q = 100 and 5n + 10d + 25q = 835, so n + 2d + 5q = 167.",
   "Subtracting: d + 4q = 67, so d = 67 − 4q, with q from 0 to 16 (n = 33 + 3q is fine).",
   "Most dimes 67 (q = 0), fewest 3 (q = 16): difference 64."],
  "q = 16: 3 dimes, 81 nickels: 4.00 + 0.30 + 4.05 = 8.35.",
  "Forgetting the bank may contain no quarters.",
  ["0", "13", "37", "64", "83"])

q(A + "8", "Let ♣(x) be the sum of digits of x. For how many two-digit x is ♣(♣(x)) = 3?", "(E) 10",
  "♣(x) is between 1 and 18 for two-digit x. Which of those have digit sum 3?",
  ["♣(x) must be 3 or 12.", "Digit sum 3: 12, 21, 30. Digit sum 12: 39, 48, 57, 66, 75, 84, 93.", "Total 10."],
  "♣(♣(57)) = ♣(12) = 3.",
  "Forgetting the second case ♣(x) = 12.",
  ["3", "4", "6", "9", "10"])

q(A + "9", "f is linear and f(6) − f(2) = 12. Find f(12) − f(2).", "(D) 30",
  "A linear function changes by the same amount per unit step.",
  ["From 2 to 6 is 4 units and adds 12, so 3 per unit.", "From 2 to 12 is 10 units: 30."],
  "f(x) = 3x works: 36 − 6 = 30.",
  "Doubling 12 because 12 is twice 6.",
  ["12", "18", "24", "30", "36"])

q(A + "11", "Cassandra sets her watch at noon. At the true time 1:00 PM it shows 12:57:36. It loses time steadily. What is the true time when it first shows 10:00 PM?", "(C) 10:25 PM",
  "The watch counts 57.6 minutes for every real 60, so it runs at 0.96 of the right speed.",
  ["Showing 10:00 PM means the watch has counted 10 hours.", "Real time = 10 ÷ 0.96 hours = 10 hours 25 minutes.", "So 10:25 PM."],
  "In 10 h 25 min the watch counts 625 × 0.96 = 600 minutes.",
  "Adding 2.4 minutes per hour to the watch time (10 × 2.4 = 24) instead of scaling the real time.",
  ["10:22:24 PM", "10:24 PM", "10:25 PM", "10:27 PM", "10:30 PM"])

q(A + "12", "What is the largest whole number that always divides (n + 1)(n + 3)(n + 5)(n + 7)(n + 9) for every positive even n?", "(D) 15",
  "These are five consecutive odd numbers. Check which small primes always appear.",
  ["Among five consecutive odd numbers one is a multiple of 3 and one is a multiple of 5.",
   "n = 10 gives 11 · 13 · 15 · 17 · 19, which has only one 3 and one 5. n = 12 gives 13 · 15 · 17 · 19 · 21, which has no 11, and n = 10 has no 7.",
   "So 15 always divides, and nothing bigger always does."],
  "n = 2: 3 · 5 · 7 · 9 · 11 is a multiple of 15.",
  "Picking 165 from one example (n = 2) that happens to contain 11.",
  ["3", "5", "11", "15", "165"])

q(A + "13", "A scoop of ice cream is a sphere with the same diameter as a cone. Melted, it takes 75% of its frozen volume and exactly fills the cone. Find the cone's height to radius.", "(B) 3 : 1",
  "Set the melted volume equal to the cone's volume.",
  ["Melted: 0.75 · (4/3)πr³ = πr³.", "Cone: (1/3)πr²h. Equal when h = 3r."],
  "With r = 1: π = π · 3/3.",
  "Forgetting the 75% and getting 4 : 1.",
  ["2 : 1", "3 : 1", "4 : 1", "16 : 3", "6 : 1"])

q(A + "14", "Rectangle ABCD has AB = 5 and BC = 3. F and G are on CD with DF = 1 and GC = 2. Lines AF and BG meet at E. Find the area of triangle AEB.", "(D) 25/2",
  "E lies beyond CD. Triangles EFG and EAB are similar, which gives E's height above AB.",
  ["FG = 5 − 1 − 2 = 2, so the ratio EFG : EAB is 2 : 5.",
   "If E is h above AB, it is h − 3 above FG: (h − 3)/h = 2/5, so h = 5.",
   "Area = (1/2) · 5 · 5 = 25/2."],
  "Coordinates: AF is y = 3x, BG is y = −3(x − 5)/2, meeting at (5/3, 5).",
  "Assuming E is inside the rectangle.",
  ["10", "21/2", "12", "25/2", "15"])

q(A + "15", "A regular octagon ABCDEFGH has area 1. Find the area of rectangle ABEF.", "(D) 1/2",
  "Compare the rectangle with the octagon using the side s.",
  ["The octagon's area is 2(1 + √2)s².", "The rectangle is s by the distance BE, which is s(1 + √2). Area s²(1 + √2).", "That is exactly half of the octagon: 1/2."],
  "Octagon area check: a square of side s(1 + √2) minus four corner triangles of area s²/4 gives s²(3 + 2√2) − s² = 2(1 + √2)s².",
  "Taking BE as s√2, the length of a short diagonal, instead of s(1 + √2).",
  ["1 − √2/2", "√2/4", "√2 − 1", "1/2", "(1 + √2)/4"])

q(A + "16", "A semicircle of radius 2 stands on diameter AB. Three semicircles of radius 1 stand on AB too, with centres splitting AB into four equal parts. Find the area inside the big semicircle but outside the small ones.", "(E) 7π/6 − √3/2",
  "Big area minus the union of the small ones. Only the middle small semicircle overlaps the others.",
  ["The small centres are 1 apart. Two unit circles 1 apart share a lens of area 2π/3 − √3/2; the upper half is π/3 − √3/4.",
   "Union of the three: the two outer semicircles (π) plus the middle one minus its two overlaps: π/2 − 2(π/3 − √3/4).",
   "Union = 5π/6 + √3/2. Shaded = 2π − (5π/6 + √3/2) = 7π/6 − √3/2."],
  "7π/6 − √3/2 ≈ 2.80, less than the big semicircle's 6.28, as expected.",
  "Subtracting three full semicircles without adding back the overlaps.",
  ["π − √3", "π − √2", "(π + √2)/2", "(π + √3)/2", "7π/6 − √3/2"])

q(A + "17", "log(xy³) = 1 and log(x²y) = 1. Find log(xy).", "(D) 3/5",
  "Use a = log x, b = log y to turn this into two linear equations.",
  ["a + 3b = 1 and 2a + b = 1.", "Solving: a = 2/5, b = 1/5.", "log(xy) = a + b = 3/5."],
  "Check: 2/5 + 3/5 = 1 and 4/5 + 1/5 = 1.",
  "Adding the two equations (3a + 4b = 2) and stopping.",
  ["−1/2", "0", "1/2", "3/5", "1"])

q(A + "18", "Positive integers x, y satisfy 7x⁵ = 11y¹³. The smallest x is a^c · b^d with primes a, b. Find a + b + c + d.", "(B) 31",
  "Only 7 and 11 can appear. Match the exponent of each prime on both sides.",
  ["Let x = 7^p · 11^q. Power of 7 on the left: 5p + 1, which must be a multiple of 13. Smallest p = 5.",
   "Power of 11 on the left: 5q, which must be 1 more than a multiple of 13. Smallest q = 8.",
   "x = 7⁵ · 11⁸, so 7 + 11 + 5 + 8 = 31."],
  "5 · 5 + 1 = 26 = 2 · 13 and 5 · 8 = 40 = 3 · 13 + 1.",
  "Mixing up which side gets the extra 7 and the extra 11.",
  ["30", "31", "32", "33", "34"])

q(A + "19", "Among orderings of 1, 2, 3, 4, 5 whose first term is not 1, one is chosen at random. The chance the second term is 2 is a/b in lowest terms. Find a + b.", "(E) 19",
  "Count the allowed orderings and the favourable ones directly.",
  ["All orderings: 120. Those starting with 1: 24. Allowed: 96.",
   "Second term 2 and first not 1: first term is 3, 4 or 5, then 3! for the rest: 18.",
   "18/96 = 3/16, so a + b = 19."],
  "A computer count of all 120 orderings finds 18 favourable out of 96 allowed.",
  "Allowing 2 as the first term too.",
  ["5", "6", "11", "16", "19"])

q(A + "21", "An object moves 8 cm from A to B, turns by a random angle α between 0 and π, and moves 5 cm to C. What is the chance that AC < 7?", "(D) 1/3",
  "Use the law of cosines with the angle at B, which is π − α.",
  ["AC² = 64 + 25 − 80 cos(π − α) = 89 + 80 cos α.",
   "AC < 7 means 89 + 80 cos α < 49, so cos α < −1/2, that is α > 2π/3.",
   "α is uniform on (0, π), so the chance is 1/3."],
  "At α = 2π/3: AC² = 89 − 40 = 49, exactly the boundary.",
  "Using α itself as the angle in the triangle instead of π − α.",
  ["1/6", "1/5", "1/4", "1/3", "1/2"])

q(A + "22", "Rhombus ABCD has diagonals AC = 16 and BD = 30. N is on AB, and P, Q are the feet of the perpendiculars from N to AC and BD. Which is closest to the smallest possible PQ?", "(C) 7",
  "With the diagonals as axes, O, P, N, Q form a rectangle, so PQ equals ON.",
  ["The smallest ON is the distance from the centre O to side AB.",
   "Triangle AOB has legs 8 and 15 and hypotenuse 17, so that distance is 8 · 15/17 = 120/17 ≈ 7.06."],
  "120/17 ≈ 7.06 is nearest 7.",
  "Trying to minimise PQ with calculus instead of seeing the rectangle.",
  ["6.5", "6.75", "7", "7.25", "7.5"])

q(A + "23", "About how many times does y = sin(1/x) cross the x-axis for x between 0.0001 and 0.001?", "(A) 2900",
  "sin(1/x) = 0 when 1/x = kπ. Count the k with 1/x in the right range.",
  ["x in (0.0001, 0.001) means 1/x in (1000, 10000).",
   "kπ in that range: k from 319 to 3183, which is 2865 values.",
   "Closest to 2900."],
  "(10000 − 1000)/π ≈ 2865.",
  "Counting k up to 10000 without dividing by π.",
  ["2900", "3000", "3100", "3200", "3300"])

q(A + "24", "Positive integers a < b < c are chosen so that the line 2x + y = 2003 meets y = |x − a| + |x − b| + |x − c| exactly once. Find the smallest c.", "(C) 1002",
  "The graph is a V-like shape with slopes −3, −1, 1, 3. A line of slope −2 meets it once only if it passes through the corner at x = a.",
  ["At x = a the graph's height is (b − a) + (c − a).",
   "The line passes through it: 2a + b + c − 2a = 2003, so b + c = 2003.",
   "With b < c the smallest c is 1002 (b = 1001)."],
  "Elsewhere the line either cuts the −1 slope part as well or misses, giving 0 or 2 meetings.",
  "Forcing the line through x = b or x = c.",
  ["668", "669", "1002", "2003", "2004"])

q(A + "25", "Three points are chosen at random on a circle. What is the chance all three distances between them are less than the radius?", "(D) 1/12",
  "A chord is shorter than the radius when its arc is under 60°. So all three points must fit in a 60° arc, one sixth of the circle.",
  ["Chance that three random points lie in some arc of fraction f (with f ≤ 1/2) is 3f².",
   "With f = 1/6: 3/36 = 1/12."],
  "A computer simulation with 400,000 trials gave 0.084, matching 1/12 ≈ 0.083.",
  "Squaring 1/6 and forgetting that any of the three points can be the one at the start of the arc.",
  ["1/36", "1/24", "1/18", "1/12", "1/9"])
