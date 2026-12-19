"""AMC 12B 2018: our own restatements and step-by-step solutions (answers checked by code). Problems 11, 20, 21, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2018-Q"

q(A + "1", "A 20 by 18 inch pan of cornbread is cut into 2 by 2 inch pieces. How many pieces?",
  "(A) 90",
  "Count pieces along each side.",
  ["10 pieces along 20 inches and 9 along 18 inches.", "10 x 9 = 90."],
  "Area check: 360 / 4 = 90.",
  "Dividing the area by 2 instead of 4 gives 180.",
  ["90", "100", "180", "200", "360"])

q(A + "2", "A driver covers 96 miles in 90 minutes, averaging 60 mph for the first 30 minutes and 65 mph for the next 30. What was the average speed for the last 30 minutes?",
  "(D) 67",
  "Find the miles in each half hour.",
  ["First half hour: 30 miles. Second: 32.5 miles.", "Last half hour: 96 - 62.5 = 33.5 miles, i.e. 67 mph."],
  "(60 + 65 + 67)/3 = 64 = 96/1.5.",
  "Forgetting to double the half-hour distance.",
  ["64", "65", "66", "67", "68"])

q(A + "3", "Lines of slope 2 and slope 6 meet at (40, 30). How far apart are their x-intercepts?",
  "(B) 10",
  "From (40, 30), go down 30 units along each line.",
  ["Slope 2: x drops by 15, intercept at 25.", "Slope 6: x drops by 5, intercept at 35.", "Distance 10."],
  "Both intercepts are left of 40, as expected for positive slopes.",
  "Multiplying instead of dividing by the slopes.",
  ["5", "10", "20", "25", "50"])

q(A + "4", "A chord of length 10 is 5 from a circle's centre. Find the circle's area.",
  "(B) 50 pi",
  "Half the chord, the distance and the radius form a right triangle.",
  ["r^2 = 5^2 + 5^2 = 50.", "Area 50 pi."],
  "The chord subtends a right angle at the centre.",
  "Using the whole chord (10) as a leg gives 125 pi.",
  ["25 pi", "50 pi", "75 pi", "100 pi", "125 pi"])

q(A + "5", "How many subsets of {2, 3, 4, 5, 6, 7, 8, 9} contain at least one prime?",
  "(D) 240",
  "Count all subsets minus those with no primes.",
  ["All subsets: 2^8 = 256.", "Non-primes 4, 6, 8, 9 make 2^4 = 16 prime-free subsets.", "256 - 16 = 240."],
  "The empty set is among the 16 removed.",
  "Counting only the subsets of the primes.",
  ["128", "192", "224", "240", "256"])

q(A + "6", "S cans cost Q quarters. How many cans can D dollars buy (1 dollar = 4 quarters)?",
  "(B) 4DS/Q",
  "D dollars is 4D quarters; each quarter buys S/Q cans.",
  ["Cans = 4D x S/Q.", "= 4DS/Q."],
  "S = 1, Q = 4, D = 1: one dollar buys one can, and the formula gives 1.",
  "Dividing by S instead of Q.",
  ["4DQ/S", "4DS/Q", "4Q/(DS)", "DQ/(4S)", "DS/(4Q)"])

q(A + "7", "Compute log_3 7 x log_5 9 x log_7 11 x log_9 13 x ... x log_21 25 x log_23 27.",
  "(C) 6",
  "Write each as ln(k + 4)/ln k; almost everything cancels.",
  ["The product is ln 7/ln 3 x ln 9/ln 5 x ... x ln 27/ln 23.", "What remains: (ln 25 x ln 27)/(ln 3 x ln 5) = log_5 25 x log_3 27.", "= 2 x 3 = 6."],
  "Numerically the product is 6.000.",
  "Cancelling the wrong pairs leaves something like 3 log_7 23.",
  ["3", "3 log_7 23", "6", "9", "10"])

q(A + "8", "AB = 24 is a diameter of a circle and C moves round the circle. The centroid of ABC traces a curve. To the nearest whole number, what area does it enclose?",
  "(C) 50",
  "The centroid is a third of the way from the centre O to C.",
  ["Centroid = (A + B + C)/3 = O + (C - O)/3.", "So it traces a circle of radius 12/3 = 4 about O.", "Area 16 pi, about 50."],
  "Two points (C at A or B) are missing, which doesn't change the area.",
  "Using radius 12/2.",
  ["25", "38", "50", "63", "75"])

q(A + "9", "Compute the double sum of (i + j) over i and j from 1 to 100.",
  "(E) 1,010,000",
  "Each i appears with 100 values of j and vice versa.",
  ["Sum of i over all pairs: 100 x 5050. Same for j.", "Total 2 x 505,000 = 1,010,000."],
  "Average value of i + j is 101 over 10,000 pairs: 1,010,000.",
  "Counting only one of the two sums gives 505,000.",
  ["100,100", "500,500", "505,000", "1,001,000", "1,010,000"])

q(A + "10", "A list of 2018 positive whole numbers has a unique mode appearing exactly 10 times. What is the least number of different values?",
  "(D) 225",
  "Every other value can appear at most 9 times.",
  ["With k values: 10 + 9(k - 1) >= 2018.", "9(k - 1) >= 2008 gives k - 1 >= 224 (223 x 9 = 2007 is short).", "k = 225."],
  "10 + 224 x 9 = 2026, enough room.",
  "Allowing other values 10 times breaks the unique mode.",
  ["202", "223", "224", "225", "234"])

q(A + "12", "In triangle ABC, AB = 10, the bisector of angle A meets BC at D, and CD = 3. The possible AC form an interval (m, n). Find m + n.",
  "(C) 18",
  "Bisector theorem: BD = 30/AC. Then apply the triangle inequality.",
  ["Let AC = x, so BC = 3 + 30/x.", "x + 10 > 3 + 30/x gives (x + 10)(x - 3) > 0, so x > 3.", "10 + 3 + 30/x > x gives (x - 15)(x + 2) < 0, so x < 15. The third inequality always holds.", "m + n = 3 + 15 = 18."],
  "x = 10 gives an isosceles triangle with BC = 6, which is fine.",
  "Using CD/BD = AB/AC (flipped).",
  ["16", "17", "18", "19", "20"])

q(A + "13", "Square ABCD has side 30, P inside it with AP = 12 and BP = 26. The centroids of ABP, BCP, CDP and DAP form a quadrilateral. Find its area.",
  "(C) 200",
  "The centroids are the side midpoints of ABCD pulled two thirds of the way towards P, so the shape is a scaled copy of the midpoint square.",
  ["Centroid of ABP = (A + B + P)/3 = (2/3)(midpoint of AB) + (1/3)P.", "So the four centroids form the midpoint square of ABCD scaled by 2/3.", "Midpoint square area 450; times 4/9: 200. (AP and BP don't matter.)"],
  "Any point P gives the same area.",
  "Using the full square's area 900 times 4/9.",
  ["100 sqrt(2)", "100 sqrt(3)", "200", "200 sqrt(2)", "200 sqrt(3)"])

q(A + "14", "Two parents and their 1-year-old share a birthday; the father is 1 year older than the mother. Today is the first of 9 birthdays on which the mother's age is a multiple of the child's. On the father's next birthday with his age a multiple of the child's, what is the digit sum of his age?",
  "(E) 11",
  "Mother's age c + t is a multiple of 1 + t exactly when 1 + t divides c - 1.",
  ["Nine such birthdays means c - 1 has 9 divisors; for a reasonable age, c - 1 = 36, so the mother is 37 and the father 38.", "Father: 38 + t is a multiple of 1 + t when 1 + t divides 37, so t = 36.", "He will be 74, digit sum 11."],
  "At that point the child is 37 and 74 = 2 x 37.",
  "Forgetting that t = 0 (today) counts as one of the nine.",
  ["7", "8", "9", "10", "11"])

q(A + "15", "How many odd 3-digit numbers are divisible by 3 and contain no digit 3?",
  "(A) 96",
  "Count the allowed digits, then take a third.",
  ["Hundreds: 8 choices; tens: 9; units (odd, not 3): 1, 5, 7, 9.", "That's 288 numbers.", "The tens digit's choices cover each remainder mod 3 equally (three each), so exactly a third are multiples of 3: 96."],
  "A code count gives 96.",
  "Dividing 288 by 3 needs the balance argument; without it the count could be off.",
  ["96", "97", "98", "102", "120"])

q(A + "16", "The solutions of (z + 6)^8 = 81 form a regular octagon. What is the smallest area of a triangle made from three of its vertices?",
  "(B) (3/2) sqrt(2) - 3/2",
  "The octagon has radius 81^(1/8) = sqrt(3); the smallest triangle uses three neighbouring vertices.",
  ["Neighbouring vertices are 45 degrees apart at radius sqrt 3.", "Area = (1/2) r^2 (sin 45 + sin 45 - sin 90) = (3/2)(sqrt 2 - 1)."],
  "Coordinates give about 0.621.",
  "Using radius 3.",
  ["(1/6) sqrt(6)", "(3/2) sqrt(2) - 3/2", "2 sqrt(3) - 3 sqrt(2)", "(1/2) sqrt(2)", "sqrt(3) - 1"])

q(A + "17", "Positive whole numbers p, q satisfy 5/9 < p/q < 4/7 with q as small as possible. Find q - p.",
  "(A) 7",
  "Try the mediant (5 + 4)/(9 + 7) = 9/16.",
  ["Check denominators below 16: none gives a fraction strictly between 5/9 and 4/7.", "9/16 lies between them.", "q - p = 7."],
  "5/9 = 0.5556, 9/16 = 0.5625, 4/7 = 0.5714.",
  "Taking the average of the two fractions gives a bigger denominator.",
  ["7", "11", "13", "17", "19"])

q(A + "18", "f(1) = f(2) = 1 and f(n) = f(n - 1) - f(n - 2) + n for n >= 3. Find f(2018).",
  "(B) 2017",
  "Apply the rule repeatedly to find that f(n + 6) = f(n) + 6.",
  ["Combining two steps: f(n + 1) = -f(n - 2) + 2n + 1, so f(n + 3) = -f(n) + 2n + 5.", "Then f(n + 6) = -f(n + 3) + 2n + 11 = f(n) + 6.", "2018 = 2 + 6 x 336, so f(2018) = f(2) + 2016 = 2017."],
  "A code run of the recursion gives 2017.",
  "Assuming f(n) = n.",
  ["2016", "2017", "2018", "2019", "2020"])

q(A + "19", "An even 4-digit number n has 323 as a divisor. What is the smallest possible divisor right after 323 in the list of its divisors?",
  "(C) 340",
  "323 = 17 x 19; the next divisor must share a factor with 323, or n would be too big.",
  ["If the next divisor were coprime to 323, n would be at least 323 x 324, more than 4 digits.", "So it is a multiple of 17 or 19 above 323: 340 = 17 x 20 or 342 = 19 x 18.", "340 works with n = 17 x 19 x 20 = 6460."],
  "6460 is even and 4-digit, and has no divisor between 323 and 340.",
  "Picking 324 ignores the size limit.",
  ["324", "330", "340", "361", "646"])

q(A + "22", "How many polynomials of degree at most 3 with coefficients in {0, ..., 9} satisfy P(-1) = -9?",
  "(D) 220",
  "With P = ax^3 + bx^2 + cx + d: -a + b - c + d = -9.",
  ["So a + c = b + d + 9. Replace b by 9 - b' and d by 9 - d': a + c + b' + d' = 27 with each from 0 to 9.", "Count with inclusion-exclusion: C(30,3) - 4 C(20,3) + 6 C(10,3) = 4060 - 4560 + 720 = 220."],
  "A code count of all 10^4 coefficient choices gives 220.",
  "Forgetting the upper limit 9 on each coefficient.",
  ["110", "143", "165", "220", "286"])

q(A + "23", "Point A is at latitude 0, longitude 110 E; point B at latitude 45 N, longitude 115 W. Treating Earth as a sphere with centre C, find angle ACB.",
  "(C) 120",
  "Write both as unit vectors and take the dot product.",
  ["The longitudes differ by 360 - 225 = 135 degrees.", "Dot product = cos 0 x cos 45 x cos 135 = (sqrt 2/2)(-sqrt 2/2) = -1/2 (A has no height term).", "Angle 120 degrees."],
  "A code dot product gives 120.0.",
  "Adding the longitudes as 225 degrees without the cosine view.",
  ["105", "112.5", "120", "135", "150"])

q(A + "24", "How many real x satisfy x^2 + 10000 floor(x) = 10000 x?",
  "(C) 199",
  "Rearranged: x^2/10000 = x - floor(x), the fractional part, which is in [0, 1).",
  ["So x^2 < 10000, and on each interval [n, n + 1) the rising sawtooth can meet the slowly growing parabola at most once.", "Checking the ends, there is exactly one solution for each n from -100 to 98 (x = 0 is the one for n = 0); on [99, 100) the parabola stays above the sawtooth.", "199 solutions."],
  "A code count over all integer parts finds 199.",
  "Assuming the solutions run symmetrically from -99 to 99 gets the right count by luck but the wrong solutions.",
  ["197", "198", "199", "200", "201"])
