"""AMC 12A 2007: our own restatements and student-friendly solutions.

All 25 problems (none needs the official pictures).
Answers match the official key; 8, 11-14, 16, 19, 20, 22-25 were rechecked by code on 2026-12-16.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2007-Q"

q(A + "1", "A ticket costs $20. Susan buys 4 tickets with 25% off; Pam buys 5 with 30% off. How many more dollars does Pam pay?", "(C) 10",
  "Work out each person's total, then subtract.",
  ["Susan: 4 × 20 × 0.75 = 60.", "Pam: 5 × 20 × 0.70 = 70.", "70 − 60 = 10."],
  "Pam has one extra ticket ($14 after discount) but saves $4 more on the others: 14 − 4 = 10 ✓.",
  "Comparing only the discounts (25% vs 30%) and ignoring the extra ticket.",
  ["2", "5", "10", "15", "20"])

q(A + "2", "A tank with a 100 cm by 40 cm base holds water 40 cm deep. A 40 × 20 × 10 cm brick is placed in it (fully under water). How far does the water rise?", "(D) 2 cm",
  "The water rises by the brick's volume spread over the tank's base.",
  ["Brick volume = 40 × 20 × 10 = 8000 cm³.", "Base area = 100 × 40 = 4000 cm².", "Rise = 8000 ÷ 4000 = 2 cm."],
  "The brick is 10 cm tall and the water is 40 cm deep, so the brick really is under water ✓.",
  "Dividing by the brick's base instead of the tank's base.",
  ["0.5", "1", "1.5", "2", "2.5"])

q(A + "3", "Two consecutive odd integers: the larger is three times the smaller. What is their sum?", "(A) 4",
  "Consecutive odd integers differ by 2.",
  ["Call them n and n + 2. Then n + 2 = 3n, so n = 1.", "The numbers are 1 and 3, and their sum is 4."],
  "3 = 3 × 1 ✓ and both are odd ✓.",
  "Using n and n + 1, which are not both odd.",
  ["4", "8", "12", "16", "20"])

q(A + "4", "Kate cycles 30 minutes at 16 mph, then walks 90 minutes at 4 mph. What is her average speed for the whole trip?", "(A) 7 mph",
  "Average speed is total distance over total time, not the average of the two speeds.",
  ["Distance: 16 × 0.5 = 8 miles, plus 4 × 1.5 = 6 miles, total 14 miles.", "Time: 2 hours.", "14 ÷ 2 = 7 mph."],
  "She walks for three times as long as she cycles, so the answer should be much nearer 4 than 16 ✓.",
  "Averaging 16 and 4 to get 10.",
  ["7", "9", "10", "12", "14"])

q(A + "5", "Mr Public paid 20% of an inheritance in federal tax, then 10% of what was left in state tax. Together the taxes came to $10,500. How big was the inheritance?", "(D) $37,500",
  "Write both taxes as fractions of the inheritance x.",
  ["Federal tax 0.2x leaves 0.8x.", "State tax is 10% of that: 0.08x.", "0.28x = 10,500, so x = 37,500."],
  "0.2 × 37,500 = 7,500 and 0.08 × 37,500 = 3,000; total 10,500 ✓.",
  "Taking 10% of the whole inheritance for the state tax (30% total, giving $35,000).",
  ["$30,000", "$32,500", "$35,000", "$37,500", "$40,000"])

q(A + "6", "Triangles ABC and ADC are isosceles with AB = BC and AD = DC. D is inside ABC, ∠ABC = 40° and ∠ADC = 140°. Find ∠BAD.", "(D) 50°",
  "Both triangles share base AC, so find each base angle at A and subtract.",
  ["In ABC, the base angles are (180 − 40)/2 = 70°, so ∠BAC = 70°.", "In ADC, the base angles are (180 − 140)/2 = 20°, so ∠DAC = 20°.", "D is inside ABC, so ∠BAD = 70° − 20° = 50°."],
  "By symmetry ∠BCD is also 50°, and the angles of quadrilateral ABCD (reflex at D) add up: 50 + 40 + 50 + 220 = 360 ✓.",
  "Adding the angles (90°) instead of subtracting.",
  ["20", "30", "40", "50", "60"])

q(A + "7", "a, b, c, d, e are five consecutive terms of an arithmetic sequence with sum 30. Which term can be found for sure?", "(C) c",
  "In an arithmetic sequence the middle term is the average.",
  ["Write the terms as c − 2d, c − d, c, c + d, c + 2d.", "Their sum is 5c = 30, so c = 6, whatever d is."],
  "2, 4, 6, 8, 10 and 6, 6, 6, 6, 6 both add to 30 with c = 6, while a changes ✓.",
  "Thinking a can be found because it comes first.",
  ["a", "b", "c", "d", "e"])

q(A + "8", "On a clock face, draw a chord from each number to the number five places clockwise (12 to 5, 5 to 10, 10 to 3, …) until you return to 12. What is the angle at each point of the star?", "(C) 30°",
  "Each point is an angle inscribed in the circle; it is half the arc it cuts off.",
  ["At 5, the chords go to 12 and to 10.", "The arc from 10 to 12 (not containing 5) is 2 hours = 60°.", "Inscribed angle = 60° ÷ 2 = 30°."],
  "A coordinate computation of the angle at 5 gives 30° ✓.",
  "Using the 150° arc that each chord spans.",
  ["20", "24", "30", "36", "60"])

q(A + "9", "Yan stands between home and the stadium. Walking straight to the stadium takes the same time as walking home and cycling to the stadium, and he cycles 7 times as fast as he walks. Find (distance to home) : (distance to stadium).", "(B) 3/4",
  "Set the two times equal, measuring time in 'walking units'.",
  ["Let h = distance to home, s = distance to stadium, walking speed 1.", "Direct: time s. Other way: h + (h + s)/7.", "s = h + (h + s)/7 gives 7s = 8h + s, so 6s = 8h and h/s = 3/4."],
  "h = 3, s = 4: direct 4; other way 3 + 7/7 = 4 ✓.",
  "Inverting the ratio and answering 4/3.",
  ["2/3", "3/4", "4/5", "5/6", "7/8"])

q(A + "10", "A triangle with sides in ratio 3 : 4 : 5 is inscribed in a circle of radius 3. What is its area?", "(A) 8.64",
  "3 : 4 : 5 is a right triangle, and a right triangle's hypotenuse is a diameter.",
  ["Hypotenuse = 6, so the sides are 3.6, 4.8 and 6.", "Area = 3.6 × 4.8 / 2 = 8.64."],
  "3.6² + 4.8² = 12.96 + 23.04 = 36 = 6² ✓.",
  "Taking the sides as 3, 4, 5 and answering 6, or using 3 as the hypotenuse.",
  ["8.64", "12", "5π", "17.28", "18"])

q(A + "11", "In a list of three-digit numbers, the last two digits of each number are the first two digits of the next, and this wraps around from the last number to the first (e.g. 247, 475, 756, …, 824). Let S be their sum. Which is the largest prime that always divides S?", "(D) 37",
  "Every digit in the cycle shows up once as a hundreds digit, once as a tens digit and once as a units digit.",
  ["Let T be the sum of the digits that start each number.", "Because of the wrap-around, the tens digits and the units digits are the same list, also summing to T.", "S = 100T + 10T + T = 111T = 3 × 37 × T. So 37 always divides S."],
  "Random cycles built by code all gave S divisible by 37 ✓; 43 fails for 247, 475, 752, 524 (sum 1998).",
  "Picking 3 because 111 is divisible by 3; 37 is the larger prime that always works.",
  ["3", "7", "13", "37", "43"])

q(A + "12", "a, b, c, d are chosen at random from 0 to 2007. What is the chance that ad − bc is even?", "(E) 5/8",
  "Only parity matters, and each number is even or odd with chance 1/2 (there are 1004 of each).",
  ["ad is odd only if both are odd: chance 1/4. Same for bc.", "ad − bc is even when ad and bc have the same parity.", "(1/4)(1/4) + (3/4)(3/4) = 1/16 + 9/16 = 5/8."],
  "Listing all 16 parity patterns by code: 10 give an even result ✓.",
  "Forgetting that 0 to 2007 has the same number of evens and odds and worrying about the ends.",
  ["3/8", "7/16", "1/2", "9/16", "5/8"])

q(A + "13", "Cheese is at (12, 10). A mouse at (4, −2) runs along y = −5x + 18 (towards smaller x). Where does it stop getting closer to the cheese? Give a + b for that point (a, b).", "(B) 10",
  "The closest point on a line is where the line from the cheese meets it at a right angle.",
  ["A point on the line is (x, −5x + 18).", "Distance² = (x − 12)² + (−5x + 8)². Its slope is zero when (x − 12) + 5(5x − 8) = 0, so 26x = 52 and x = 2.", "The point is (2, 8), and a + b = 10."],
  "The step from (2, 8) to the cheese is (10, 2), and the line's direction is (1, −5): 10 − 10 = 0, so they are perpendicular ✓.",
  "Finding where the line crosses y = 10 or x = 12 instead of the perpendicular foot.",
  ["6", "10", "14", "18", "22"])

q(A + "14", "a, b, c, d, e are different integers with (6 − a)(6 − b)(6 − c)(6 − d)(6 − e) = 45. Find a + b + c + d + e.", "(C) 25",
  "Write 45 as a product of five different integers. There is only one way.",
  ["The factors 6 − a, … are five different integers multiplying to 45 = 3² × 5.", "Using ±1 and ±3 to spread out the 3s: 1 × (−1) × 3 × (−3) × 5 = 45.", "Those add to 5, so 30 − (a + … + e) = 5 and the sum is 25."],
  "A computer search over all sets of five different integers with product 45 finds only {−3, −1, 1, 3, 5} ✓.",
  "Using factors like 1, 3, 3, 5, 1 that repeat; the numbers must be different.",
  ["5", "17", "25", "27", "30"])

q(A + "15", "Add a fifth number n (different from the others) to {3, 6, 9, 10} so that the median equals the mean. What is the sum of all possible n?", "(E) 26",
  "The median depends on where n falls, so split into cases.",
  ["The mean is (28 + n)/5.", "n < 6: median 6, so 28 + n = 30 and n = 2 ✓.", "6 < n < 9: median n, so 28 + n = 5n and n = 7 ✓.", "n > 9: median 9, so 28 + n = 45 and n = 17 ✓.", "Sum: 2 + 7 + 17 = 26."],
  "{2, 3, 6, 9, 10}: mean 6, median 6 ✓. {3, 6, 7, 9, 10}: mean 7 ✓. {3, 6, 9, 10, 17}: mean 9 ✓.",
  "Stopping after the first case you find.",
  ["7", "9", "19", "24", "26"])

q(A + "16", "How many three-digit numbers have three different digits, one of which is the average of the other two?", "(C) 112",
  "The three digits form an evenly spaced set {a, a + d, a + 2d}. Count the sets, then the orders, taking care with 0.",
  ["Gap d = 1, 2, 3, 4 gives 8, 6, 4, 2 sets: 20 sets.", "4 of them contain 0 (start at 0 with gaps 1–4).", "Sets without 0: 16 × 6 orders = 96.", "Sets with 0: 0 can't be first, so 6 − 2 = 4 orders each: 16.", "Total 96 + 16 = 112."],
  "A computer check of all three-digit numbers gives 112 ✓.",
  "Allowing 0 as the first digit and getting 120.",
  ["96", "104", "112", "120", "256"])

q(A + "17", "sin a + sin b = √(5/3) and cos a + cos b = 1. Find cos(a − b).", "(B) 1/3",
  "Square both equations and add: sin² + cos² turns into 1s, and the cross terms make cos(a − b).",
  ["Squares: sin²a + 2 sin a sin b + sin²b = 5/3 and cos²a + 2 cos a cos b + cos²b = 1.", "Adding: 2 + 2(cos a cos b + sin a sin b) = 8/3.", "So 2 cos(a − b) = 2/3 and cos(a − b) = 1/3."],
  "|cos(a − b)| ≤ 1 ✓, and the identity cos(a − b) = cos a cos b + sin a sin b is the one we used.",
  "Subtracting the squared equations, which gives cos(a + b) instead.",
  ["√(5/3) − 1", "1/3", "1/2", "2/3", "1"])

q(A + "18", "f(x) = x⁴ + ax³ + bx² + cx + d has real coefficients and f(2i) = f(2 + i) = 0. Find a + b + c + d.", "(D) 9",
  "Real coefficients mean the conjugates −2i and 2 − i are roots too, so you know all four roots.",
  ["Roots ±2i give x² + 4; roots 2 ± i give x² − 4x + 5.", "f(x) = (x² + 4)(x² − 4x + 5).", "a + b + c + d = f(1) − 1 = (5)(2) − 1 = 9."],
  "Expanding: x⁴ − 4x³ + 9x² − 16x + 20, and −4 + 9 − 16 + 20 = 9 ✓.",
  "Answering f(1) = 10 and forgetting to remove the leading 1.",
  ["0", "1", "4", "9", "16"])

q(A + "19", "Triangle ABC has area 2007 with B = (0, 0) and C = (223, 0). Triangle ADE has area 7002 with D = (680, 380) and E = (689, 389). Find the sum of all possible x-coordinates of A.", "(E) 1200",
  "Each area fixes A's distance from a line, so A lies on two pairs of parallel lines. Their four crossings are the options.",
  ["BC has length 223, so A's height is 2 × 2007/223 = 18: y = ±18.", "DE lies on y = x − 300 with length 9√2. A's distance from it is 2 × 7002/(9√2) = 1556/√2, so x − y − 300 = ±1556.", "y = 18 gives x = 318 ± 1556; y = −18 gives x = 282 ± 1556.", "The ±1556 cancel in the sum: 2 × 318 + 2 × 282 = 1200."],
  "The four x-values −1238, 1874, −1274, 1838 add to 1200 ✓ (checked by code).",
  "Taking only y = +18 and answering 636.",
  ["282", "300", "600", "900", "1200"])

q(A + "20", "Cut the corners off a unit cube so that every face becomes a regular octagon. What is the total volume cut off?", "(B) (10 − 7√2)/3",
  "Each corner piece is a small tetrahedron with three equal legs x. The octagon's slanted sides x√2 must equal its straight sides 1 − 2x.",
  ["Regular octagon: x√2 = 1 − 2x, so x = 1/(2 + √2) = (2 − √2)/2.", "One corner has volume x³/6; eight corners give 4x³/3.", "x³ = (2 − √2)³/8 = (20 − 14√2)/8.", "Total = (4/3)(20 − 14√2)/8 = (10 − 7√2)/3."],
  "Numerically about 0.0335, a small part of the cube as expected, and code agrees ✓.",
  "Setting x√2 = 1 − x (forgetting a cut at both ends of each edge).",
  ["(5√2 − 7)/3", "(10 − 7√2)/3", "(3 − 2√2)/3", "(8√2 − 11)/3", "(6 − 4√2)/3"])

q(A + "21", "For f(x) = ax² + bx + c, the sum of the zeros, the product of the zeros and the sum of the coefficients are all equal. That common value must also be which of these?", "(A) the coefficient of x²",
  "Write the three quantities in terms of a, b, c and see what the equalities force.",
  ["Sum of zeros −b/a; product c/a; sum of coefficients a + b + c.", "−b/a = c/a gives c = −b.", "Then a + b + c = a. So the common value is a, the coefficient of x²."],
  "Example a = 1, b = −1, c = 1: zeros sum 1, product 1, coefficients sum 1, all equal to a ✓.",
  "Picking the y-intercept c, which equals −b, not the common value.",
  ["the coefficient of x²", "the coefficient of x", "the y-intercept of y = f(x)", "one of the x-intercepts of y = f(x)", "the mean of the x-intercepts of y = f(x)"])

q(A + "22", "S(n) is the digit sum of n. For how many n is n + S(n) + S(S(n)) = 2007?", "(D) 4",
  "S(n) and S(S(n)) are small, so n is close to 2007. Then use remainders mod 9 to skip most cases.",
  ["S(n) ≤ 28 and S(S(n)) ≤ 10 here, so n ≥ 1969.", "n, S(n), S(S(n)) all leave the same remainder mod 9, so the left side ≡ 3n (mod 9). 2007 ≡ 0, so n is a multiple of 3.", "Checking the multiples of 3 from 1971 to 2007, exactly four work: 1977, 1980, 1983, 2001."],
  "1977 + 24 + 6 = 2007 ✓; a full search by code from 1 to 2007 finds the same four.",
  "Missing the solutions in the 1970s by only checking numbers from 2000 up.",
  ["1", "2", "3", "4", "5"])

q(A + "23", "Square ABCD has area 36 and AB is horizontal. A, B, C lie on y = logₐx, y = 2 logₐx, y = 3 logₐx respectively. Find a.", "(A) ⁶√3",
  "AB horizontal means A and B have the same height; BC vertical means B and C share an x-value. Turn both into equations.",
  ["Same height: logₐ x_A = 2 logₐ x_B, so x_A = x_B².", "BC = 6 with the same x: 3 logₐ x_B − 2 logₐ x_B = logₐ x_B = 6.", "AB = 6: x_B² − x_B = 6, so x_B = 3.", "logₐ 3 = 6 gives a = 3^(1/6)."],
  "With a = ⁶√3: A = (9, 12), B = (3, 12), C = (3, 18). AB = 6, BC = 6 ✓.",
  "Writing x_B = x_A² (the squares the wrong way round).",
  ["⁶√3", "√3", "∛6", "√6", "6"])

q(A + "24", "F(n) is the number of solutions of sin x = sin(nx) on [0, π]. Find F(2) + F(3) + … + F(2007).", "(D) 2016532",
  "sin u = sin v means u = v + 2πk or u = π − v + 2πk. That gives two families of x; count both, then remove any overlap.",
  ["Family 1: nx = x + 2πk, so x = 2πk/(n − 1). In [0, π] there are ⌊(n − 1)/2⌋ + 1 of them.",
   "Family 2: nx = π − x + 2πk, so x = (2k + 1)π/(n + 1): ⌊n/2⌋ + 1 of them.",
   "Together that is n + 1. The families share a point only at x = π/2, which happens when n ≡ 1 (mod 4).",
   "Sum of (n + 1) for n = 2 … 2007 is 2017033. There are 501 values n ≡ 1 (mod 4) from 5 to 2005.",
   "2017033 − 501 = 2016532."],
  "Counting the solutions exactly for every n by code gives the same total ✓.",
  "Forgetting the overlap at π/2 and answering 2017033.",
  ["2014524", "2015028", "2015033", "2016532", "2017033"])

q(A + "25", "A set of integers is 'spacy' if it has at most one of any three consecutive integers. How many subsets of {1, …, 12} (including the empty set) are spacy?", "(E) 129",
  "Look at the largest number n: either it is left out, or it is in and n − 1, n − 2 are out. That gives a recursion.",
  ["Let s(n) count spacy subsets of {1, …, n}. Then s(n) = s(n − 1) + s(n − 3).", "Start: s(1) = 2, s(2) = 3, s(3) = 4.", "Then 6, 9, 13, 19, 28, 41, 60, 88, 129."],
  "Checking all 4096 subsets by code gives 129 ✓.",
  "Using s(n − 2) (that is the rule for 'no two neighbours') and getting a Fibonacci number.",
  ["121", "123", "125", "127", "129"])
