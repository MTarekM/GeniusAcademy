"""AMC 12B 2023: our own restatements and step-by-step solutions (answers checked by code). Problems 5, 15, 18, 21, 24 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2023-Q"

q(A + "1", "Juice fills three identical glasses and a fourth glass only 1/3 full. How much must be poured from each of the first three into the fourth so all four are equal?",
  "(C) 1/6",
  "Find the fair share first.",
  ["Total juice: 3 + 1/3 = 10/3 glasses, so each should hold 5/6.", "Each full glass gives away 1 - 5/6 = 1/6."],
  "The fourth gets 3 x 1/6 = 1/2: 1/3 + 1/2 = 5/6.",
  "Splitting the shortfall 2/3 three ways as 2/9; that leaves the full glasses at 7/9 and the fourth at 1, not equal.",
  ["1/12", "1/4", "1/6", "1/8", "2/9"])

q(A + "2", "Shoes are 20% off, and 7.5% tax is added to the sale price. With $43, what is the highest original price affordable?",
  "(B) 50",
  "Undo the tax, then undo the discount.",
  ["Price after discount and tax: 0.8 x 1.075 = 0.86 of the original.", "0.86 x original <= 43 gives original <= 50."],
  "$50 becomes $40 on sale, then $43 with tax.",
  "Taking 20% and 7.5% as a net 12.5% discount.",
  ["46", "50", "48", "47", "49"])

q(A + "3", "A 3-4-5 right triangle is inscribed in circle A and a 5-12-13 right triangle in circle B. What is area(A)/area(B)?",
  "(D) 25/169",
  "The hypotenuse of a right triangle in a circle is a diameter.",
  ["Radii are 5/2 and 13/2.", "Area ratio = (5/13)^2 = 25/169."],
  "Areas grow with the square of the radius.",
  "Using the ratio of radii, 5/13.",
  ["9/25", "1/9", "1/5", "25/169", "4/25"])

q(A + "4", "A brush paints a strip 6.5 mm wide, and there is paint for 25 m. How many square centimetres can be painted?",
  "(C) 1,625",
  "Change both lengths to centimetres.",
  ["6.5 mm = 0.65 cm and 25 m = 2500 cm.", "Area = 0.65 x 2500 = 1625 square cm."],
  "In square mm: 6.5 x 25000 = 162,500, which is 1625 square cm.",
  "Leaving millimetres in and getting 162,500.",
  ["162,500", "162.5", "1,625", "1,625,000", "16,250"])

q(A + "6", "Remove the roots of P(x) = (x - 1)^1 (x - 2)^2 ... (x - 10)^10 from the number line. On how many of the 11 open intervals left is P positive?",
  "(C) 6",
  "The sign flips only at roots with odd powers: 1, 3, 5, 7, 9.",
  ["Left of 1, five factors with odd powers are negative, so P < 0.", "Signs going right: -, +, +, -, -, +, +, -, -, +, +.", "Positive on 6 intervals."],
  "Large x makes every factor positive, matching the last +.",
  "Flipping the sign at every root, even powers included.",
  ["3", "7", "6", "4", "5"])

q(A + "7", "For how many integers n is sqrt((log(n^2) - (log n)^2)/(log n - 3)) real (base 10 logs)?",
  "(E) 901",
  "The top is log n (2 - log n); the fraction must be at least 0.",
  ["The top is 0 or less when n = 1 or n >= 100, and positive for 1 < n < 100. The bottom is negative for n < 1000 and positive for n > 1000 (n = 1000 is undefined).", "Fraction >= 0: n = 1, or 100 <= n <= 999. For n > 1000 the top is negative and the bottom positive.", "1 + 900 = 901."],
  "n = 100: top 0, fraction 0, square root 0: real.",
  "Forgetting n = 1, which gives 900.",
  ["900", "3", "902", "2", "901"])

q(A + "8", "How many nonempty subsets of {0, 1, ..., 12} have as many elements as their smallest element?",
  "(D) 144",
  "If the smallest is k, choose the other k - 1 elements from k + 1 to 12.",
  ["That gives C(12 - k, k - 1) sets; k = 0 is impossible for a nonempty set.", "k = 1 to 6: 1 + 10 + 36 + 56 + 35 + 6.", "Total 144."],
  "These are Fibonacci-type numbers: 144 is a Fibonacci number, as the pattern predicts.",
  "Choosing k elements above k instead of k - 1.",
  ["256", "136", "108", "144", "156"])

q(A + "9", "What is the area of the region ||x| - 1| + ||y| - 1| <= 1?",
  "(B) 8",
  "By symmetry, look only at the first quadrant.",
  ["There it is |x - 1| + |y - 1| <= 1: a diamond centred at (1, 1) with diagonals 2.", "Its area is 2 x 2/2 = 2, and it stays inside the quadrant.", "Four quadrants: 8."],
  "A fine grid count gives about 8.",
  "Treating the region as one diamond of area 2.",
  ["2", "8", "4", "15", "12"])

q(A + "10", "A circle of radius 4 is centred on the positive x-axis and touches the y-axis at the origin; a circle of radius 10 is centred on the positive y-axis and touches the x-axis at the origin. What is the slope of the line through their two intersection points?",
  "(E) 2/5",
  "Subtract the two circle equations to get the line through both intersections.",
  ["(x - 4)^2 + y^2 = 16 becomes x^2 + y^2 = 8x.", "x^2 + (y - 10)^2 = 100 becomes x^2 + y^2 = 20y.", "8x = 20y, so y = 2x/5: slope 2/5."],
  "The line passes through the origin, which is on both circles.",
  "Finding the slope between the centres (-10/4) instead.",
  ["2/7", "3/7", "2/sqrt 29", "1/sqrt 29", "2/5"])

q(A + "11", "What is the largest area of an isosceles trapezoid with legs 1 and one base twice the other?",
  "(D) 3/2",
  "With short base b and long base 2b, each overhang is b/2.",
  ["Height h = sqrt(1 - b^2/4); area = (3b/2) h.", "Area^2 = (9/4) b^2 (1 - b^2/4) is largest when b^2 = 2.", "b = sqrt 2, h = 1/sqrt 2: area = (3 sqrt 2/2)(1/sqrt 2) = 3/2."],
  "A numerical scan over b gives a top value of 1.5.",
  "Making the overhang b instead of b/2.",
  ["5/4", "8/7", "5 sqrt 2/4", "3/2", "3 sqrt 3/4"])

q(A + "12", "Define (a + bi) * (c + di) = ac + bdi. If z * z = z^2 + 40, what is |z|?",
  "(E) 5 sqrt 2",
  "Write z = a + bi and compare real and imaginary parts.",
  ["z * z = a^2 + b^2 i and z^2 + 40 = (a^2 - b^2 + 40) + 2ab i.", "Real parts: b^2 = 40. Imaginary parts: b^2 = 2ab, so b = 2a and a^2 = 10.", "|z|^2 = 10 + 40 = 50, so |z| = 5 sqrt 2."],
  "a = sqrt 10, b = 2 sqrt 10 satisfies both equations.",
  "Treating the new operation as ordinary multiplication.",
  ["2", "5", "sqrt 5", "sqrt 10", "5 sqrt 2"])

q(A + "13", "A box with distinct edges a, b, c has total edge length 13, total face area 11/2 and volume 1/2. How long is its space diagonal?",
  "(D) 9/4",
  "The diagonal squared is a^2 + b^2 + c^2 = (a + b + c)^2 - 2(ab + bc + ca).",
  ["4(a + b + c) = 13 gives a + b + c = 13/4. 2(ab + bc + ca) = 11/2.", "a^2 + b^2 + c^2 = 169/16 - 88/16 = 81/16.", "Diagonal = 9/4."],
  "The edges are 2, 1 and 1/4: 4 + 1 + 1/16 = 81/16.",
  "Using 13 as the sum of three edges instead of twelve.",
  ["2", "3/8", "9/8", "9/4", "3/2"])

q(A + "14", "For how many integer pairs (a, b) does x^3 + ax^2 + bx + 6 have 3 distinct integer roots?",
  "(A) 5",
  "The roots are distinct integers whose product is -6.",
  ["Sets: {1, 2, -3}, {1, -2, 3}, {-1, 2, 3}, {-1, -2, -3}, {1, -1, 6}.", "Each set gives one (a, b) from Vieta's formulas, and different sets give different pairs.", "So 5 pairs."],
  "{-1, -2, -3}: (x + 1)(x + 2)(x + 3) has constant 6.",
  "Missing the all-negative set.",
  ["5", "6", "8", "7", "4"])

q(A + "16", "Coins are worth 6, 10 and 15. What is the digit sum of the largest amount that cannot be made?",
  "(D) 11",
  "Check which numbers just below 30 fail, then show six in a row work.",
  ["30 = 15 + 15, 31 = 6 + 10 + 15, 32 = 6 + 6 + 10 + 10, 33 = 6 + 6 + 6 + 15, 34 = 6 x 4 + 10, 35 = 10 + 10 + 15. Adding 6s covers everything above.", "29 is odd, so it needs exactly one 15, leaving 14, which 6s and 10s cannot make.", "Largest impossible amount 29, digit sum 11."],
  "A computer search confirms 29 is the largest gap.",
  "Using the two-coin formula with only 6 and 10.",
  ["8", "10", "7", "11", "9"])

q(A + "17", "A triangle has sides in arithmetic progression, smallest side 6, and a 120 degree angle. What is its area?",
  "(E) 15 sqrt 3",
  "The 120 degree angle is opposite the longest side.",
  ["Sides 6, 6 + d, 6 + 2d: (6 + 2d)^2 = 36 + (6 + d)^2 + 6(6 + d).", "This simplifies to d^2 + 2d - 24 = 0, so d = 4: sides 6, 10, 14.", "Area = (1/2)(6)(10) sin 120 = 15 sqrt 3."],
  "196 = 36 + 100 + 60.",
  "Using cos 120 = +1/2.",
  ["12 sqrt 3", "8 sqrt 6", "14 sqrt 2", "20 sqrt 2", "15 sqrt 3"])

q(A + "19", "Each of 2023 balls is placed in one of 3 bins at random. Which is closest to the probability that every bin gets an odd number?",
  "(E) 1/4",
  "Use the plus-or-minus-one trick to count.",
  ["The number of ways is (1/8) times the sum over signs (s1, s2, s3) of s1 s2 s3 (s1 + s2 + s3)^2023.", "With 2023 odd this sum is 2 x 3^2023 - 6, so the count is (3^2023 - 3)/4.", "Probability (3^2023 - 3)/(4 x 3^2023), almost exactly 1/4."],
  "For 3 balls: (27 - 3)/4 = 6, the 3! ways to put one ball in each bin.",
  "Guessing 1/8 because each bin is odd with chance 1/2.",
  ["2/3", "3/10", "1/2", "1/3", "1/4"])

q(A + "20", "A frog jumps 2 units in a random direction, then 2 more in another random direction. What is the probability it ends less than 1 unit from the start?",
  "(E) 2 arcsin(1/4)/pi",
  "Only the angle between the jumps matters.",
  ["With angle t between them, the distance is |2 + 2e^(it)| = 4|cos(t/2)|.", "Less than 1 means |cos(t/2)| < 1/4, i.e. t/2 is within arcsin(1/4) of 90 degrees.", "That is 2 arcsin(1/4) out of pi for t/2: probability 2 arcsin(1/4)/pi."],
  "Simulation over a fine grid of angles gives 0.1609.",
  "Using arccos instead of arcsin near the right angle.",
  ["1/6", "1/5", "sqrt 3/8", "arctan(1/2)/pi", "2 arcsin(1/4)/pi"])

q(A + "22", "f(a + b) + f(a - b) = 2 f(a) f(b) for all real a, b. Which cannot be f(1)?",
  "(E) -2",
  "Plug in a = b = 1/2.",
  ["f(1) + f(0) = 2 f(1/2)^2 >= 0, so f(1) >= -f(0).", "a = b = 0 gives f(0) = 0 or 1, so f(1) >= -1.", "The others occur: f = 0, f = 1, f(x) = cos(pi x) gives -1, f(x) = cosh(kx) with cosh k = 2 gives 2."],
  "So -2 is the only impossible value.",
  "Thinking negative values are impossible, ruling out -1 too.",
  ["0", "1", "-1", "2", "-2"])

q(A + "23", "When n dice are rolled, the product can take 936 different values. What is n?",
  "(A) 11",
  "The product is 2^a 3^b 5^c; count the possible (a, b, c).",
  ["With m dice showing only 1, 2, 3, 4, 6: for each b from 0 to m, a can be anything from 0 to 2m - b. That is (m + 1)(3m + 2)/2 pairs.", "If c dice show 5, the rest give the pairs for m = n - c, and smaller m are included in larger. So the total is the sum of (m + 1)(3m + 2)/2 for m = 0 to n.", "The sums are 1, 6, 18, 40, 75, ..., reaching 936 at n = 11."],
  "Listing all products for each n by computer gives 936 at n = 11.",
  "Counting products of 2s and 3s only, forgetting the 5s.",
  ["11", "6", "8", "10", "9"])

q(A + "25", "A regular pentagon of area sqrt 5 + 1 has its five corners folded to its centre, forming a smaller pentagon. What is the new area?",
  "(B) sqrt 5 - 1",
  "Each fold line is halfway between a corner and the centre.",
  ["The new pentagon's apothem is R/2, while the old apothem is R cos 36.", "Area ratio = (1/(2 cos 36))^2. cos 36 = (1 + sqrt 5)/4, so the ratio is (3 - sqrt 5)/2.", "New area = (sqrt 5 + 1)(3 - sqrt 5)/2 = sqrt 5 - 1."],
  "The ratio is about 0.38, a sensible shrink.",
  "Taking the new pentagon as half the size in each direction (ratio 1/4).",
  ["4 - sqrt 5", "sqrt 5 - 1", "8 - 3 sqrt 5", "(sqrt 5 + 1)/2", "(2 + sqrt 5)/3"])
