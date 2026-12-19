"""AMC 12A 2011: our own restatements and step-by-step solutions (answers checked by code). Problem 2 needs its picture and is left as a link."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2011-Q"

q(A + "1", "A phone plan costs $20 a month, plus 5 cents per text, plus 10 cents per minute beyond 30 hours. A customer sends 100 texts and talks 30.5 hours. What is the bill?",
  "(D) $28.00",
  "Only the half hour beyond 30 hours is charged per minute.",
  ["Texts: 100 x $0.05 = $5.", "Extra talk: 0.5 hours = 30 minutes x $0.10 = $3.", "Total: 20 + 5 + 3 = $28."],
  "Each part is a round number, and they add to 28.",
  "Charging the half hour as 0.5 minutes (5 cents) gives $25.05.",
  ["24.00", "24.50", "25.50", "28.00", "30.00"])

q(A + "3", "A small bottle holds 35 mL and a large one 500 mL. What is the least number of small bottles needed to fill a large bottle completely?",
  "(E) 15",
  "Divide and round up: a partly used bottle still has to be bought.",
  ["500/35 is about 14.3.", "14 bottles give 490 mL, 10 short, so 15 are needed."],
  "15 x 35 = 525, which is enough.",
  "Rounding 14.3 down to 14 leaves the bottle unfilled.",
  ["11", "12", "13", "14", "15"])

q(A + "4", "Third, fourth and fifth graders run 12, 15 and 10 minutes a day on average. There are twice as many third graders as fourth graders, and twice as many fourth graders as fifth graders. What is the overall average?",
  "(C) 88/7",
  "Weight each grade's average by its number of students: 4 : 2 : 1.",
  ["Say 1 fifth grader, 2 fourth graders, 4 third graders.", "Minutes: 4 x 12 + 2 x 15 + 1 x 10 = 88.", "Students: 7. Average 88/7."],
  "88/7 is about 12.6, between 10 and 15 and close to the third graders' 12.",
  "Averaging 12, 15 and 10 equally gives 37/3.",
  ["12", "37/3", "88/7", "13", "14"])

q(A + "5", "On a lake, 30% of birds are geese, 25% swans, 10% herons and 35% ducks. What percent of the non-swan birds are geese?",
  "(C) 40",
  "Shrink the whole to the 75% that are not swans.",
  ["Non-swans are 75% of the birds.", "Geese share: 30/75 = 0.4 = 40%."],
  "Out of 100 birds: 75 non-swans, 30 geese, 30/75 = 40%.",
  "Answering 30 forgets to remove the swans.",
  ["20", "30", "40", "50", "60"])

q(A + "6", "A team scores the same number of points from 2-pointers as from 3-pointers, makes one more free throw than 2-pointers, and scores 61 points. How many free throws?",
  "(A) 13",
  "If there are w two-pointers, the 3-pointers also give 2w points and free throws give w + 1.",
  ["Points: 2w (two-pointers) + 2w (three-pointers) + (w + 1) free throws = 5w + 1.", "5w + 1 = 61 gives w = 12.", "Free throws: 13."],
  "12 two-pointers = 24, 8 three-pointers = 24, 13 free throws: 61.",
  "Answering w = 12 gives the two-pointers, not the free throws.",
  ["13", "14", "15", "16", "17"])

q(A + "7", "More than half of a class of 30 buy pencils; each buys the same number (more than 1), each pencil costs more cents than that number, and the total is $17.71. What does a pencil cost?",
  "(B) 11 cents",
  "1771 = 7 x 11 x 23 splits into students x pencils each x price.",
  ["Students between 16 and 30: only 23 fits.", "That leaves pencils x price = 77 = 7 x 11, with price bigger than the number of pencils.", "So 7 pencils each at 11 cents."],
  "23 x 7 x 11 = 1771.",
  "Taking 7 as the price breaks the rule that the price exceeds the number of pencils.",
  ["7", "11", "17", "23", "77"])

q(A + "8", "In the sequence A, B, C, D, E, F, G, H, C = 5 and any three consecutive terms add to 30. Find A + H.",
  "(C) 25",
  "Comparing overlapping sums shows the sequence repeats every 3 terms.",
  ["A + B + C = B + C + D gives A = D; similarly the pattern repeats: A, B, C, A, B, C, A, B.", "So H = B and A + H = A + B.", "A + B = 30 - C = 25."],
  "Example: 10, 15, 5, 10, 15, 5, 10, 15 works and A + H = 25.",
  "Assuming every term is 10 ignores that C = 5.",
  ["17", "18", "25", "26", "43"])

q(A + "9", "At a meeting there are 9 sets of twins and 6 sets of triplets, from different families. Each twin shakes hands with every twin except their sibling and with half the triplets. Each triplet shakes hands with every triplet except their siblings and with half the twins. How many handshakes are there?",
  "(B) 441",
  "Count twin-twin, triplet-triplet and twin-triplet shakes separately.",
  ["18 twins each meet 16 others: 18 x 16 / 2 = 144.", "18 triplets each meet 15 others: 18 x 15 / 2 = 135.", "Each twin shakes 9 triplets: 18 x 9 = 162 mixed handshakes (the same 162 counted from the triplets' side).", "Total 144 + 135 + 162 = 441."],
  "From the triplet side, 18 triplets x 9 twins is also 162, so the mixed count is consistent.",
  "Adding the mixed handshakes from both sides counts them twice (603).",
  ["324", "441", "630", "648", "882"])

q(A + "10", "Two dice are rolled and their sum is the diameter of a circle. What is the probability that the circle's area is numerically less than its circumference?",
  "(B) 1/12",
  "pi d^2/4 < pi d means d < 4.",
  ["The sum must be 2 or 3.", "Sum 2: 1 way; sum 3: 2 ways; out of 36.", "Probability 3/36 = 1/12."],
  "At d = 4 they are equal (4 pi each), so 4 does not count.",
  "Using radius = d in the area formula changes the cutoff.",
  ["1/36", "1/12", "1/6", "1/4", "5/18"])

q(A + "11", "Circles A and B of radius 1 touch each other. Circle C, also of radius 1, touches the point where A and B meet. Find the area inside C but outside A and B.",
  "(C) 2",
  "C overlaps each of A and B in a lens; remove two lenses from C.",
  ["Put A at (-1, 0), B at (1, 0) and C at (0, 1); C's centre is sqrt(2) from each of A's and B's.", "A lens between two unit circles sqrt(2) apart has area pi/2 - 1 (a quarter-circle sector twice, minus the square between).", "Area = pi - 2(pi/2 - 1) = 2."],
  "Numerically: 3.1416 - 2 x 0.5708 = 2.000.",
  "Subtracting half-discs instead of lenses gives a negative answer.",
  ["3 - pi/2", "pi/2", "2", "3 pi/4", "1 + pi/2"])

q(A + "12", "A raft drifts downstream from dock A at the current's speed; a motorboat leaves A at the same time with constant speed relative to the water, reaches dock B downstream, turns and meets the raft 9 hours after leaving. How long did A to B take?",
  "(D) 4.5 hours",
  "Watch from the water's point of view: the raft stands still and the boat goes out and back at the same speed.",
  ["Relative to the water, the boat moves away from the raft and then returns at the same speed.", "So the outward and return legs take equal time: 9/2 = 4.5 hours.", "The turning point is dock B, so A to B took 4.5 hours."],
  "With any current speed the algebra gives 4.5 too.",
  "Using ground speeds makes the two legs look different and leads to a messy, wrong split.",
  ["3", "3.5", "4", "4.5", "5"])

q(A + "13", "Triangle ABC has AB = 12, BC = 24, AC = 18. The line through the incentre parallel to BC meets AB at M and AC at N. Find the perimeter of triangle AMN.",
  "(B) 30",
  "MB = MI and NC = NI, so AMN's perimeter equals AB + AC.",
  ["BI bisects angle B and MN is parallel to BC, so angle MIB = angle IBC = angle MBI: triangle MBI is isosceles, MI = MB.", "Likewise NI = NC.", "Perimeter = AM + MI + IN + NA = AM + MB + NC + NA = AB + AC = 30."],
  "The scale factor of AMN to ABC is 30/54 = 5/9, a sensible size.",
  "Halving the big perimeter (27) assumes the line is the midline.",
  ["27", "30", "33", "36", "42"])

q(A + "14", "a and b are random digits from 1 to 9. What is the probability that the point (a, b) lies above the parabola y = ax^2 - bx?",
  "(E) 19/81",
  "At x = a the parabola has height a^3 - ab, so we need b > a^3 - ab.",
  ["b > a^3 - ab means b(a + 1) > a^3, i.e. b > a^3/(a + 1).", "a = 1: b > 1/2, 9 values. a = 2: b > 8/3, 7 values. a = 3: b > 27/4, 3 values (7, 8, 9).", "a = 4: b > 12.8, none; larger a also none.", "Total 9 + 7 + 3 = 19 out of 81."],
  "A code check over all 81 pairs counts 19.",
  "Using y = ax^2 - bx at x = b instead of x = a.",
  ["11/81", "13/81", "5/27", "17/81", "19/81"])

q(A + "15", "A hemisphere of radius 2 sits on the base of a square pyramid of height 6, touching the four slanted faces. Find the pyramid's base edge.",
  "(A) 3 sqrt(2)",
  "Cut through the apex and the middles of two opposite sides: a triangle with a semicircle of radius 2 touching both slopes.",
  ["In that cut, half the base is s/2, the height 6, and the slope's distance from the centre is 2.", "Distance from centre to slope = (s/2)(6)/sqrt(36 + s^2/4) = 2.", "9s^2 = 4(36 + s^2/4) gives 8s^2 = 144, s = 3 sqrt(2)."],
  "With s/2 = 2.12, the slant is sqrt(36 + 4.5) = 6.36 and 2.12 x 6/6.36 = 2.",
  "Using the half-diagonal instead of half the side picks the wrong cross-section.",
  ["3 sqrt(2)", "13/3", "4 sqrt(2)", "6", "13/2"])

q(A + "16", "The vertices of a convex pentagon get colours from 6 options, and the two ends of every diagonal must differ. How many colourings are there?",
  "(C) 3120",
  "The diagonals of a pentagon form one 5-cycle (a star), so we colour a 5-cycle.",
  ["Diagonals AC, CE, EB, BD, DA make a closed loop of 5.", "Proper colourings of a 5-cycle with k colours: (k - 1)^5 - (k - 1).", "With k = 6: 3125 - 5 = 3120."],
  "A code count of all 6^5 colourings gives 3120.",
  "Requiring sides to differ as well (every pair different) leaves only 6 x 5 x 4 x 3 x 2 = 720.",
  ["2520", "2880", "3120", "3250", "3750"])

q(A + "17", "Circles of radii 1, 2 and 3 touch each other externally. Find the area of the triangle formed by the three touching points.",
  "(D) 6/5",
  "The centres form a 3-4-5 triangle; cut off the three corner triangles.",
  ["Centre distances 3, 4, 5: area 6, right angle at the radius-1 centre.", "Corner triangles: (1/2)(1)(1)(1) = 1/2; (1/2)(2)(2)(4/5) = 8/5; (1/2)(3)(3)(3/5) = 27/10.", "6 - (1/2 + 8/5 + 27/10) = 6 - 4.8 = 6/5."],
  "Coordinates of the touching points give the same area by the shoelace formula.",
  "Using sines of the wrong angles (sin 4/5 at the radius-3 centre) swaps two corner areas.",
  ["3/5", "4/5", "1", "6/5", "4/3"])

q(A + "18", "If |x + y| + |x - y| = 2, what is the largest possible value of x^2 - 6x + y^2?",
  "(D) 8",
  "|x + y| + |x - y| = 2 max(|x|, |y|), so (x, y) lies on the square with corners (+/-1, +/-1).",
  ["The condition says max(|x|, |y|) = 1: the boundary of the square from -1 to 1.", "x^2 - 6x + y^2 = (x - 3)^2 + y^2 - 9: squared distance from (3, 0), minus 9.", "The farthest points are (-1, +/-1): 16 + 1 - 9 = 8."],
  "At (-1, 1): 1 + 6 + 1 = 8.",
  "Taking the circle x^2 + y^2 = 1 instead of the square gives 7.",
  ["5", "6", "7", "8", "9"])

q(A + "19", "With N players, the number with elite status is 2^(1 + floor(log2(N - 1))) - N. If 19 players are elite, what is the sum of the two smallest possible N?",
  "(C) 154",
  "The formula is 'next power of 2 at or above N, minus N' in disguise.",
  ["If 2^k <= N - 1 < 2^(k+1), the formula is 2^(k+1) - N = 19, so N = 2^(k+1) - 19.", "This N must still satisfy N - 1 >= 2^k, which needs 2^k >= 20, so k >= 5.", "k = 5 gives N = 45; k = 6 gives N = 109. Sum 154."],
  "N = 45: floor(log2 44) = 5, and 64 - 45 = 19.",
  "k = 4 gives N = 13, but then floor(log2 12) = 3, not 4, so it fails.",
  ["38", "90", "154", "406", "1024"])

q(A + "20", "f(x) = ax^2 + bx + c with whole-number coefficients has f(1) = 0, 50 < f(7) < 60, 70 < f(8) < 80 and 5000k < f(100) < 5000(k + 1). Find k.",
  "(C) 3",
  "f(1) = 0 lets us write f(x) = (x - 1)(ax + m) with whole numbers a, m.",
  ["f(7) = 6(7a + m) lies strictly between 50 and 60, so 7a + m = 9.", "f(8) = 7(8a + m) lies between 70 and 80, so 8a + m = 11.", "So a = 2, m = -5 and f(100) = 99 x 195 = 19305.", "19305 lies between 15000 and 20000, so k = 3."],
  "f(7) = 54 and f(8) = 77 fit the ranges.",
  "Writing f(x) = ax^2 + bx + c and guessing is slow; the factor (x - 1) does most of the work.",
  ["1", "2", "3", "4", "5"])

q(A + "21", "f1(x) = sqrt(1 - x) and f_n(x) = f_(n-1)(sqrt(n^2 - x)) for n >= 2. N is the largest n with a non-empty domain, and that domain is a single number c. Find N + c.",
  "(A) -226",
  "Track the domain step by step: each new domain is the set of x with sqrt(n^2 - x) inside the previous domain.",
  ["D1: x <= 1. D2: sqrt(4 - x) <= 1, so 3 <= x <= 4.", "D3: sqrt(9 - x) in [3, 4], so -7 <= x <= 0.", "D4: sqrt(16 - x) in [-7, 0] forces the square root to be 0, so x = 16.", "D5: sqrt(25 - x) = 16 gives x = 25 - 256 = -231. D6 would need a square root equal to -231: impossible. So N = 5, c = -231, N + c = -226."],
  "f5(-231) works its way down: sqrt(25 + 231) = 16, sqrt(16 - 16) = 0, sqrt(9 - 0) = 3, sqrt(4 - 3) = 1, sqrt(1 - 1) = 0.",
  "Stopping at n = 4 because the domain became a single point; a single point is still non-empty.",
  ["-226", "-144", "-20", "20", "144"])

q(A + "22", "A point X inside a unit square is n-ray partitional if n rays from X cut the square into n triangles of equal area. How many points are 100-ray partitional but not 60-ray partitional?",
  "(C) 2320",
  "Rays must go to the four corners, and the triangle on each side has area (distance to that side)/2, a multiple of 1/n.",
  ["If X is x from the left side, the left triangles add to x/2, which must be k/n: x = 2k/n. The same for y.", "For n = 100: x and y are multiples of 1/50 strictly between 0 and 1: 49 x 49 = 2401 points.", "For n = 60: multiples of 1/30. Points in both have coordinates that are multiples of 1/10: 9 x 9 = 81.", "2401 - 81 = 2320."],
  "The centre (1/2, 1/2) is in both lists, as it should be.",
  "Using multiples of 1/100 forgets the factor 2 in x = 2k/n.",
  ["1500", "1560", "2320", "2480", "2500"])

q(A + "23", "f(z) = (z + a)/(z + b) with |a| = 1, and g = f(f(z)) satisfies g(g(z)) = z wherever defined. What is the difference between the largest and smallest possible |b|?",
  "(C) sqrt(3) - 1",
  "f applied four times is the identity; for the matrix [[1, a], [1, b]] this pins down its trace and determinant.",
  ["f^4 = identity means the two eigenvalues have ratio -1, i or -i (not 1, as f is not the identity).", "Ratio -1: trace 0, so b = -1 and |b| = 1.", "Ratio +/- i: trace^2 = 2 x det, so (1 + b)^2 = 2(b - a), i.e. b^2 = -1 - 2a.", "|b|^2 = |1 + 2a| runs from 1 to 3 as a moves round the unit circle, so |b| goes from 1 to sqrt(3). Difference sqrt(3) - 1."],
  "a = 1 gives b^2 = -3, b = i sqrt 3; composing f four times numerically returns z.",
  "Requiring only f(f(z)) = z (b = -1) gives difference 0.",
  ["0", "sqrt(2) - 1", "sqrt(3) - 1", "1", "2"])

q(A + "24", "Quadrilaterals ABCD have AB = 14, BC = 9, CD = 7, DA = 12. What is the radius of the largest circle that fits inside such a quadrilateral?",
  "(C) 2 sqrt(6)",
  "14 + 7 = 9 + 12, so an inscribed circle is possible; it is largest when the area is largest, i.e. when the shape is also cyclic.",
  ["Opposite sides add to 21 each way, so the shape can have a circle touching all four sides, with r = area / 21.", "Area is largest for the cyclic shape (Brahmagupta): sqrt(7 x 12 x 14 x 9) = sqrt(10584) = 42 sqrt(6).", "r = 42 sqrt(6)/21 = 2 sqrt(6)."],
  "Area 42 sqrt 6 is about 102.9; divided by the semiperimeter 21 gives 4.90 = 2 sqrt 6.",
  "Using Heron's formula on a triangle drops a side.",
  ["sqrt(15)", "sqrt(21)", "2 sqrt(6)", "5", "2 sqrt(7)"])

q(A + "25", "Triangle ABC has angle A = 60 degrees, angle B at most 90, BC = 1 and AC >= AB. H, I, O are the orthocentre, incentre and circumcentre. If pentagon BCOIH has the largest possible area, what is angle B?",
  "(D) 80 degrees",
  "With angle A = 60, the angles BOC, BIC and BHC are all 120, so O, I and H lie on one arc over BC.",
  ["Angles BOC, BIC and BHC are all 120 degrees, so O, I and H lie on the 120-degree arc over BC of one circle.", "Their places on that arc (measured from C, as twice the angle at B): O at 60 (angle OBC = 30), I at B (angle IBC = B/2), H at 2B - 60 (angle HBC = B - 30). B itself is at 120.", "Write u = B - 60. The arcs C-O, O-I, I-H, H-B are 60, u, u and 60 - 2u. The pentagon's area is the sum of the centre triangles on these arcs minus the one on BC, so we maximise 2 sin u + sin(60 - 2u).", "Setting the derivative 2 cos u - 2 cos(60 - 2u) to 0 gives u = 60 - 2u, so u = 20 and angle B = 80 degrees."],
  "At B = 80, the computed area is about 0.1710, larger than at 75 or 90.",
  "At B = 90 the point H lands on B and the pentagon shrinks, so the end of the range is not the best.",
  ["60", "72", "75", "80", "90"])
