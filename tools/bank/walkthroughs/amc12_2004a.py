"""AMC 12A 2004: our own restatements and student-friendly solutions.

24 of 25 problems (5 depends on the official graph and stays as a link).
Answers match the official key; the token game, line count, probability and product were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2004-Q"

q(A + "1", "Alicia is paid $20 an hour and 1.45% of it goes to local tax. How many cents an hour is that?", "(E) 29",
  "Change dollars to cents first, then take the percentage.",
  ["$20 = 2000 cents.", "1.45% of 2000 = 0.0145 × 2000 = 29 cents."],
  "1% of 2000 is 20 cents and 0.45% is 9 cents: 29 in all.",
  "Working in dollars and answering 0.29, which is dollars, not cents.",
  ["0.0029", "0.029", "0.29", "2.9", "29"])

q(A + "2", "A test has 25 questions: 6 points for a right answer, 0 for a wrong one and 2.5 for a blank. Charlyn leaves 8 blank. How many of the others must she get right to score at least 100?", "(C) 14",
  "Count the free points from the blanks, then see how many 6-point answers are still needed.",
  ["8 blanks give 8 × 2.5 = 20 points.", "She still needs 80 points, and 80 ÷ 6 ≈ 13.3.", "13 right gives only 78, so she needs 14."],
  "20 + 14 × 6 = 104 ≥ 100, while 20 + 13 × 6 = 98 < 100.",
  "Rounding 13.3 down to 13.",
  ["11", "13", "14", "16", "17"])

q(A + "3", "How many pairs of positive whole numbers (x, y) satisfy x + 2y = 100?", "(B) 49",
  "Choose y; then x = 100 − 2y is fixed, so just count the allowed y.",
  ["x = 100 − 2y must be at least 1, so 2y ≤ 99 and y ≤ 49.", "y can be 1, 2, …, 49, giving 49 pairs."],
  "y = 49 gives x = 2 and y = 50 would give x = 0, which is not positive.",
  "Counting y = 50 and answering 50.",
  ["33", "49", "50", "99", "100"])

q(A + "4", "Bertha has 6 daughters and no sons. Some of the daughters each have 6 daughters and the rest have none. Bertha has 30 daughters and granddaughters in all and no great-granddaughters. How many of them have no daughters?", "(E) 26",
  "Count the women who do have daughters; everyone else has none.",
  ["There are 30 − 6 = 24 granddaughters.", "They come in groups of 6, so 4 daughters have children.", "So 30 − 4 = 26 of the 30 have no daughters."],
  "2 childless daughters + 24 granddaughters = 26.",
  "Answering 24 and forgetting the daughters who have no children.",
  ["22", "23", "24", "25", "26"])

q(A + "6", "Let U = 2·2004²⁰⁰⁵, V = 2004²⁰⁰⁵, W = 2003·2004²⁰⁰⁴, X = 2·2004²⁰⁰⁴, Y = 2004²⁰⁰⁴ and Z = 2004²⁰⁰³. Which difference is largest?", "(A) U − V",
  "Write every difference as a number times the same power 2004²⁰⁰⁴ and compare the numbers.",
  ["U − V = 2004²⁰⁰⁵ = 2004 · 2004²⁰⁰⁴.", "V − W = (2004 − 2003)·2004²⁰⁰⁴ = 1 · 2004²⁰⁰⁴, and W − X = 2001 · 2004²⁰⁰⁴.",
   "X − Y = 1 · 2004²⁰⁰⁴ and Y − Z = 2003 · 2004²⁰⁰³, which is less than 1 · 2004²⁰⁰⁴.",
   "2004 is the biggest multiplier, so U − V wins."],
  "U − V beats W − X by 3 · 2004²⁰⁰⁴, so it is clearly the largest.",
  "Choosing W − X because 2001 looks big, without noticing U − V has 2004.",
  ["U − V", "V − W", "W − X", "X − Y", "Y − Z"])

q(A + "7", "Three players start with 15, 14 and 13 tokens. Each round, whoever has the most gives one token to each other player and throws one away. The game stops when someone has none. How many rounds are played?", "(B) 37",
  "Look at three rounds together: each player is the richest once.",
  ["In three rounds a player gives away 3 tokens once and receives 1 token twice: a net loss of 1.",
   "So after every 3 rounds the counts are back to the same pattern, each 1 lower.",
   "After 36 rounds (12 such cycles) they hold 3, 2 and 1.",
   "In round 37 the first player gives 1, 1 and discards 1, reaching 0."],
  "A simulation of the rules stops after exactly 37 rounds.",
  "Stopping at 36 rounds, when nobody has run out yet.",
  ["36", "37", "38", "39", "40"])

q(A + "8", "Triangles ABC and ABE share side AB = 4. The angles at A (in triangle ABE) and at B (in triangle ABC) are right angles, BC = 6 and AE = 8, with C and E on the same side of AB. AC and BE cross at D. What is the area of ADE minus the area of BDC?", "(B) 4",
  "Both small triangles are a big triangle with the same piece ABD removed, so the piece cancels.",
  ["Area ABE = ½ · 4 · 8 = 16 and area ABC = ½ · 4 · 6 = 12.",
   "ADE = ABE − ABD and BDC = ABC − ABD.", "So the difference is 16 − 12 = 4."],
  "With A = (0, 0), B = (4, 0), C = (4, 6), E = (0, 8), D = (16/7, 24/7): ADE = 64/7 and BDC = 36/7, difference 28/7 = 4.",
  "Trying to find D first; the shared piece makes it unnecessary.",
  ["2", "4", "5", "8", "9"])

q(A + "9", "A jar is a cylinder. Its diameter grows by 25% but the volume must stay the same. By what percent must the height go down?", "(C) 36%",
  "Volume is area of the base times height, and the base area grows with the square of the diameter.",
  ["New diameter = 5/4 of old, so the base area is (5/4)² = 25/16 of the old.",
   "To keep the volume, the height must be 16/25 = 0.64 of the old.", "That is a 36% decrease."],
  "25/16 × 16/25 = 1, so the volume is unchanged.",
  "Answering 25% by thinking the height just shrinks as much as the width grew.",
  ["10%", "25%", "36%", "50%", "60%"])

q(A + "10", "49 consecutive whole numbers add up to 7⁵. What is their median?", "(C) 7³",
  "For evenly spaced numbers the median equals the average.",
  ["Average = 7⁵ ÷ 49 = 7⁵ ÷ 7² = 7³.", "So the median is 7³ = 343."],
  "49 numbers centred on 343 add to 49 × 343 = 16807 = 7⁵.",
  "Dividing by 7 instead of 49.",
  ["7", "7²", "7³", "7⁴", "7⁵"])

q(A + "11", "The coins in Paula's purse (pennies, nickels, dimes, quarters) average 20 cents each. One more quarter would raise the average to 21 cents. How many dimes does she have?", "(A) 0",
  "Use the averages to find the number of coins and their total, then see which coins fit.",
  ["With n coins, the total is 20n. Adding a quarter: (20n + 25)/(n + 1) = 21.", "So 20n + 25 = 21n + 21 and n = 4, worth 80 cents.",
   "Four coins making 80 cents: with at most two quarters, the other two coins give at most 20, too few. So three quarters and a nickel.",
   "No dimes."],
  "3 × 25 + 5 = 80 and 80/4 = 20; with a fourth quarter 105/5 = 21.",
  "Guessing a mix with dimes without checking it adds to exactly 80 with 4 coins.",
  ["0", "1", "2", "3", "4"])

q(A + "12", "A = (0, 9), B = (0, 12). Points A′ and B′ lie on the line y = x, and lines AA′ and BB′ both pass through C = (2, 8). How long is A′B′?", "(B) 2√2",
  "Find each line from its two known points, then where it meets y = x.",
  ["Line through A and C: slope (8 − 9)/2 = −½, so y = 9 − x/2. With y = x: x = 6, so A′ = (6, 6).",
   "Line through B and C: slope (8 − 12)/2 = −2, so y = 12 − 2x. With y = x: x = 4, so B′ = (4, 4).",
   "A′B′ = √(2² + 2²) = 2√2."],
  "C = (2, 8) lies on both lines: 9 − 1 = 8 and 12 − 4 = 8.",
  "Forgetting the square root and answering 2.",
  ["2", "2√2", "3", "2 + √2", "3√2"])

q(A + "13", "S is the 3 × 3 grid of points (a, b) with a, b each −1, 0 or 1. How many different lines pass through at least two points of S?", "(B) 20",
  "Count pairs of points, then fix the lines that were counted more than once.",
  ["9 points give 9 × 8 / 2 = 36 pairs.", "Lines through 3 points: 3 rows, 3 columns and 2 diagonals, 8 in all. Each was counted 3 times (3 pairs).",
   "36 − 8 × 3 + 8 = 20."],
  "A direct computer count of lines through the grid gives 20.",
  "Answering 36 by forgetting that three points on one line make one line, not three.",
  ["8", "20", "24", "27", "36"])

q(A + "14", "Three numbers form an arithmetic sequence starting at 9. Adding 2 to the second and 20 to the third gives a geometric sequence. What is the smallest possible third term of the geometric sequence?", "(A) 1",
  "Name the common difference d and use the geometric rule: middle² = first × third.",
  ["The new numbers are 9, 11 + d, 29 + 2d.", "(11 + d)² = 9(29 + 2d) gives d² + 4d − 140 = 0, so d = 10 or d = −14.",
   "Third term 29 + 2d is 49 or 1. The smaller is 1."],
  "d = −14: 9, −3, 1 has ratio −⅓ each time.",
  "Keeping only the positive d and answering 49.",
  ["1", "4", "36", "49", "81"])

q(A + "15", "Brenda and Sally start at opposite points of a circular track and run in opposite directions at steady speeds. They first meet when Brenda has run 100 m. They meet again after Sally has run 150 m more. How long is the track?", "(C) 350 m",
  "Up to the first meeting they close a half lap together; between meetings they close a full lap, so each runs twice as far.",
  ["Between the meetings Brenda runs 2 × 100 = 200 m.", "Together they cover one lap: 200 + 150 = 350 m."],
  "First meeting: half lap 175 m, so Sally ran 75 m. Speeds 100 : 75 = 4 : 3 match 200 : 150.",
  "Treating the first meeting as a full lap apart.",
  ["250", "300", "350", "400", "500"])

q(A + "16", "For which x is log₂₀₀₄(log₂₀₀₃(log₂₀₀₂(log₂₀₀₁ x))) defined? The answer is all x > c. Find c.", "(B) 2001²⁰⁰²",
  "Work from the outside in: each logarithm needs a positive input.",
  ["The outer log needs log₂₀₀₃(…) > 0, so log₂₀₀₂(log₂₀₀₁ x) > 1.", "That means log₂₀₀₁ x > 2002.", "So x > 2001²⁰⁰²; this also makes the inner logs defined."],
  "At x just above 2001²⁰⁰², each inner value is just above 2002, then 1, then 0: all fine.",
  "Only asking each input to be positive and losing the ‘> 1’ step.",
  ["0", "2001²⁰⁰²", "2002²⁰⁰³", "2003²⁰⁰⁴", "2001^(2002^2003)"])

q(A + "17", "f(1) = 1 and f(2n) = n · f(n) for every positive whole n. Find f(2¹⁰⁰).", "(D) 2⁴⁹⁵⁰",
  "Halve repeatedly and collect the factors.",
  ["f(2ᵏ) = 2ᵏ⁻¹ · f(2ᵏ⁻¹).", "So f(2¹⁰⁰) = 2⁹⁹ · 2⁹⁸ · … · 2⁰ · f(1).", "The exponents add to 0 + 1 + … + 99 = 4950."],
  "Small case: f(4) = 2 · f(2) = 2 · 1 · f(1) = 2 = 2^(0+1).",
  "Adding 1 to 100 instead of 0 to 99, which gives 2⁵⁰⁵⁰.",
  ["1", "2⁹⁹", "2¹⁰⁰", "2⁴⁹⁵⁰", "2⁹⁹⁹⁹"])

q(A + "18", "Square ABCD has side 2. A semicircle on AB is drawn inside it. The tangent from C to the semicircle meets side AD at E. How long is CE?", "(D) 5/2",
  "Two tangents from the same point are equal, and CB and EA are already tangents.",
  ["CB is tangent (it is perpendicular to AB at B), so the tangent from C has length 2 to the touching point.",
   "Likewise EA is tangent, so if AE = x, the piece from E to the touching point is x. CE = 2 + x.",
   "In right triangle CDE: (2 + x)² = 2² + (2 − x)², so 8x = 4 and x = ½.", "CE = 5/2."],
  "Sides 2, 1.5, 2.5 form a 3-4-5 triangle scaled by ½.",
  "Not spotting that CB is itself a tangent.",
  ["(2 + √5)/2", "√5", "√6", "5/2", "5 − √5"])

q(A + "19", "Circles A, B, C touch each other from outside and all touch circle D from inside. B and C are equal. A has radius 1 and passes through the centre of D. What is the radius of B?", "(D) 8/9",
  "Put the picture on coordinates and write each touching as a distance between centres.",
  ["A passes through D's centre and touches D inside, so D has radius 2. Put D's centre at (0, 0) and A's at (−1, 0).",
   "By symmetry B's centre is (x, r), where r is its radius, because B touches its mirror image C across the x-axis.",
   "Touching D: x² + r² = (2 − r)², so x² = 4 − 4r. Touching A: (x + 1)² + r² = (1 + r)², so (x + 1)² = 1 + 2r.",
   "Solving gives x = 2/3 and r = 8/9."],
  "x = 2/3: x² = 4/9 = 4 − 32/9 and (5/3)² = 25/9 = 1 + 16/9.",
  "Taking D's radius as 1 instead of 2.",
  ["2/3", "√3/2", "7/8", "8/9", "(1 + √3)/3"])

q(A + "20", "a and b are picked independently and uniformly between 0 and 1, and c = a + b. Rounding a, b, c to the nearest whole number gives A, B, C. What is the probability that A + B = C?", "(E) 3/4",
  "Split by whether a and b are below or above ½, and look at the unit square.",
  ["Both below ½ (area ¼): A + B = 0, so we need c < ½. That is a triangle of area ⅛.",
   "Both above ½ (area ¼): A + B = 2, so we need c ≥ 1.5. Another triangle of area ⅛.",
   "One of each (area ½): A + B = 1 and c is between ½ and 1.5, so C = 1 always.", "Total ⅛ + ⅛ + ½ = ¾."],
  "A random simulation with a million pairs gives about 0.75.",
  "Thinking rounding always adds up correctly, and answering 1.",
  ["1/4", "1/3", "1/2", "2/3", "3/4"])

q(A + "21", "The sum 1 + cos²θ + cos⁴θ + … (forever) equals 5. Find cos 2θ.", "(D) 3/5",
  "It is a geometric series with ratio cos²θ.",
  ["Sum = 1/(1 − cos²θ) = 5, so cos²θ = 4/5.", "cos 2θ = 2cos²θ − 1 = 8/5 − 1 = 3/5."],
  "1/(1 − 0.8) = 5.",
  "Using cos 2θ = 2cos θ − 1 without the square.",
  ["1/5", "2/5", "√5/5", "3/5", "4/5"])

q(A + "22", "Three spheres of radius 1 lie on a table, each touching the other two. A sphere of radius 2 rests on top of them. How high is the top of the big sphere?", "(B) 3 + √69/3",
  "Work with centres: the small centres form a flat equilateral triangle, and the big centre sits above its middle.",
  ["Small centres are at height 1 and 2 apart. The triangle's middle is 2/√3 from each.",
   "The big centre is 1 + 2 = 3 from each small centre, so it is √(9 − 4/3) = √(23/3) = √69/3 above the plane of small centres.",
   "Top = 1 + √69/3 + 2 = 3 + √69/3."],
  "The rise between centres, about 2.77, is less than their distance 3, as it must be for a slanted line.",
  "Using the triangle's side 2 instead of the distance 2/√3 from the middle.",
  ["3 + √30/2", "3 + √69/3", "3 + √123/4", "52/9", "3 + 2√2"])

q(A + "23", "P has degree 2004, real coefficients c₂₀₀₄, …, c₀ and 2004 different complex roots zₖ = aₖ + bₖi with z₁ = 0. The sum of all aₖ equals the sum of all bₖ. Which of these can be non-zero: c₀; c₂₀₀₃; b₂b₃⋯b₂₀₀₄; the sum of the aₖ; c₁ + c₂ + ⋯ + c₂₀₀₄?", "(E) c₁ + ⋯ + c₂₀₀₄",
  "Real coefficients mean non-real roots come in conjugate pairs. Use that to show four options are 0.",
  ["0 is a root, so c₀ = P(0) = 0.", "Conjugate pairs cancel the imaginary parts, so Σbₖ = 0. Then Σaₖ = 0 too, and c₂₀₀₃ = −c₂₀₀₄ · Σzₖ = 0.",
   "Non-real roots are even in number, so the real roots are even in number. 0 is one, so another real root exists and some bₖ with k ≥ 2 is 0: the product is 0.",
   "c₁ + ⋯ + c₂₀₀₄ = P(1) − c₀ = P(1), which is non-zero for, say, roots 0, −1, −2, …"],
  "Each of the four ‘zero’ options was shown to be forced; the last depends on the polynomial.",
  "Forgetting that 0 counts as a real root when matching up the pairs.",
  ["c₀", "c₂₀₀₃", "b₂b₃⋯b₂₀₀₄", "Σaₖ", "Σ cₖ for k = 1 to 2004"])

q(A + "24", "Points A and B are 1 apart. S is the union of all disks of radius 1 that contain the whole segment AB. What is the area of S?", "(C) 3π − √3/2",
  "A unit disk contains AB exactly when its centre is within 1 of both A and B. So S is the lens of allowed centres, thickened by 1 all round.",
  ["Allowed centres form a lens: the overlap of the unit circles around A and B. Its edges are two 120° arcs.",
   "Lens area: each half is a 120° sector minus a triangle, π/3 − √3/4, so the lens is 2π/3 − √3/2. Its perimeter is 2 × 2π/3 = 4π/3.",
   "Thickening a rounded shape by 1 adds a band of perimeter × 1 plus a full unit circle at the corners: 4π/3 + π.",
   "Total = 2π/3 − √3/2 + 4π/3 + π = 3π − √3/2."],
  "About 8.56, between one unit disk (3.14) and a disk of radius 2 (12.57), as it should be.",
  "Taking S to be just the two disks around A and B.",
  ["2π + √3", "8π/3", "3π − √3/2", "10π/3 − √3", "4π − 2√3"])

q(A + "25", "For n ≥ 4, aₙ is the base-n number 0.133133133…. The product a₄a₅⋯a₉₉ equals m/n! with n as small as possible. Find m.", "(E) 962",
  "Write aₙ as a fraction and factor it; the product then telescopes.",
  ["The repeating block 133 in base n is n² + 3n + 3, so aₙ = (n² + 3n + 3)/(n³ − 1).",
   "With f(k) = k² + k + 1: n³ − 1 = (n − 1)f(n) and n² + 3n + 3 = f(n + 1). So aₙ = f(n + 1)/((n − 1)f(n)).",
   "Multiplying from 4 to 99 the f's cancel to f(100)/f(4) = 10101/21 = 481, and the (n − 1)'s give 3·4·⋯·98 = 98!/2.",
   "Product = 962/98!. 98 does not divide 962, so 98 is the smallest n and m = 962."],
  "Exact fractions in code give the product as 962/98!.",
  "Forgetting the factor 2 from 98!/2 and answering 481.",
  ["98", "101", "132", "798", "962"])
