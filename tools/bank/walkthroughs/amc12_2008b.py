"""AMC 12B 2008: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2008-Q"

q(A + "1", "A player scores 5 baskets, each worth 2 or 3 points. How many different point totals are possible?",
  "(E) 6",
  "Only the number of 3-pointers matters, and it can be 0, 1, 2, 3, 4 or 5.",
  ["If k baskets are 3-pointers, the total is 2(5 - k) + 3k = 10 + k.",
   "k runs over 0 to 5, giving totals 10, 11, 12, 13, 14, 15.",
   "These are all different, so there are 6 totals."],
  "Smallest 5 x 2 = 10, largest 5 x 3 = 15, and every whole number in between is reached.",
  "Counting only the mixed cases and forgetting all-2s or all-3s gives 4.",
  ["2", "3", "4", "5", "6"])

q(A + "2", "A 4 by 4 block of calendar dates has rows 1 2 3 4 / 8 9 10 11 / 15 16 17 18 / 22 23 24 25. Reverse the order in row 2, then reverse the order in row 4. Add the numbers on each diagonal. What is the positive difference of the two diagonal sums?",
  "(B) 4",
  "Write the new grid out and add; nothing clever is needed.",
  ["After the reversals the rows are 1 2 3 4 / 11 10 9 8 / 15 16 17 18 / 25 24 23 22.",
   "Top-left to bottom-right: 1 + 10 + 17 + 22 = 50.",
   "Top-right to bottom-left: 4 + 9 + 16 + 25 = 54.",
   "Difference 54 - 50 = 4."],
  "Each diagonal still takes one number from each row and each column, so both sums are near 4 x 13 = 52.",
  "Reversing the wrong rows (1 and 3) changes which numbers lie on each diagonal.",
  ["2", "4", "6", "8", "10"])

q(A + "3", "A team has 21 players. Each must be paid at least $15,000 and the team's total pay cannot exceed $700,000. What is the largest salary one player can get?",
  "(C) $400,000",
  "To make one salary as big as possible, make the other 20 as small as possible.",
  ["Pay the other 20 players the minimum: 20 x 15,000 = 300,000.",
   "That leaves 700,000 - 300,000 = 400,000 for the star."],
  "Total 300,000 + 400,000 = 700,000, exactly the cap.",
  "Subtracting 21 minimum salaries instead of 20 forgets that the star is one of the 21.",
  ["$270,000", "$385,000", "$400,000", "$430,000", "$700,000"])

q(A + "4", "AB is a diameter of a circle with centre O. Points C and D lie on the same side of AB with angle AOC = 30 degrees and angle DOB = 45 degrees. What fraction of the circle's area is the smaller sector COD?",
  "(D) 7/24",
  "The three angles at O on one side of the diameter add to 180 degrees.",
  ["Angle AOC + angle COD + angle DOB = 180, so angle COD = 180 - 30 - 45 = 105 degrees.",
   "A sector's share of the circle equals its angle over 360: 105/360 = 7/24."],
  "7/24 is a little under 1/3, matching an angle a little under 120 degrees.",
  "Using 30 + 45 = 75 degrees as the sector angle gives 5/24, which is not even offered; the sector is between C and D.",
  ["2/9", "1/4", "5/18", "7/24", "3/10"])

q(A + "5", "A class has exactly $50 to spend on roses at $3 and carnations at $2, using all the money. How many different bouquets (by number of each flower) are possible?",
  "(C) 9",
  "3r + 2c = 50 forces the number of roses r to be even.",
  ["2c = 50 - 3r must be even and not negative, so r is even and 3r is at most 50.",
   "So r = 0, 2, 4, ..., 16, and each gives a whole number c = (50 - 3r)/2.",
   "That is 9 values of r, so 9 bouquets."],
  "r = 16 gives c = 1; r = 0 gives c = 25; both are valid bouquets.",
  "Stopping at r = 14 or leaving out the bouquet with no roses gives 8.",
  ["1", "7", "9", "16", "17"])

q(A + "6", "A step counter shows up to 99999 and then rolls back to 00000. It starts at 00000 on January 1, rolls over 44 times during the year and reads 50000 on December 31. At 1800 steps per mile, which is closest to the miles walked: 2500, 3000, 3500, 4000 or 4500?",
  "(A) 2500",
  "Each roll-over is 100,000 steps.",
  ["Total steps = 44 x 100,000 + 50,000 = 4,450,000.",
   "Miles = 4,450,000 / 1800, which is about 2472.",
   "The closest choice is 2500."],
  "1800 x 2500 = 4,500,000, very close to the total.",
  "Forgetting the 44 full laps and using only the final reading of 50,000 gives about 28 miles.",
  ["2500", "3000", "3500", "4000", "4500"])

q(A + "7", "Define a * b = (a - b)^2. What is (x - y)^2 * (y - x)^2?",
  "(A) 0",
  "(x - y)^2 and (y - x)^2 are the same number.",
  ["A number and its negative have the same square, so (x - y)^2 = (y - x)^2.",
   "a * a = (a - a)^2 = 0."],
  "Try x = 3, y = 1: both are 4, and (4 - 4)^2 = 0.",
  "Expanding everything into four powers is long and invites sign slips.",
  ["0", "x^2 + y^2", "2x^2", "2y^2", "4xy"])

q(A + "8", "Points B and C lie on segment AD. AB is 4 times BD, and AC is 9 times CD. What fraction of AD is BC?",
  "(C) 1/10",
  "Call AD = 1 and place each point by the ratio it gives.",
  ["AB = 4 BD with AB + BD = 1 gives BD = 1/5, so B is 4/5 of the way along.",
   "AC = 9 CD with AC + CD = 1 gives CD = 1/10, so C is 9/10 of the way along.",
   "BC = 9/10 - 4/5 = 1/10."],
  "AB : BD = 0.8 : 0.2 = 4 and AC : CD = 0.9 : 0.1 = 9.",
  "Taking BD = 1/4 (reading 'four times' as a quarter of AD) puts B in the wrong place.",
  ["1/36", "1/13", "1/10", "5/36", "1/5"])

q(A + "9", "Points A and B are on a circle of radius 5 with AB = 6. C is the midpoint of the minor arc AB. Find AC.",
  "(A) sqrt(10)",
  "The radius through C cuts chord AB in half at a right angle.",
  ["Let M be the midpoint of AB, so AM = 3 and OM is perpendicular to AB.",
   "OM = sqrt(5^2 - 3^2) = 4, so MC = 5 - 4 = 1.",
   "Right triangle AMC: AC = sqrt(3^2 + 1^2) = sqrt(10)."],
  "AC is a bit more than 3, as it must be for a short arc.",
  "Using the far arc's midpoint (MC = 9) gives sqrt(90), the major-arc answer.",
  ["sqrt(10)", "7/2", "sqrt(14)", "sqrt(15)", "4"])

q(A + "10", "Builder X would build a chimney alone in 9 hours and builder Y alone in 10 hours. Together they chat, so their combined rate drops by 10 bricks per hour, and they finish in 5 hours. How many bricks are in the chimney?",
  "(B) 900",
  "Write each rate in bricks per hour with N bricks in total.",
  ["X lays N/9 and Y lays N/10 bricks per hour.",
   "Together for 5 hours: 5(N/9 + N/10 - 10) = N.",
   "5N(19/90) - 50 = N gives 19N/18 - N = 50, so N/18 = 50 and N = 900."],
  "Rates 100 and 90, minus 10, make 180 per hour; 5 x 180 = 900.",
  "Subtracting 10 bricks in total instead of 10 per hour gives a wrong equation.",
  ["500", "900", "950", "1000", "1900"])

q(A + "11", "A cone-shaped mountain stands on the ocean floor and is 8000 feet tall. The top 1/8 of its volume is above the water. How deep is the ocean at the mountain's base?",
  "(A) 4000 ft",
  "The part above water is a smaller cone similar to the whole.",
  ["Volumes of similar cones scale as the cube of the height ratio.",
   "Ratio^3 = 1/8 gives ratio 1/2, so the top 4000 feet is above water.",
   "Depth = 8000 - 4000 = 4000 feet."],
  "(1/2)^3 = 1/8, as required.",
  "Treating volume as proportional to height gives 1000 feet above water and 7000 deep.",
  ["4000", "2000(4 - sqrt(2))", "6000", "6400", "7000"])

q(A + "12", "For every n, the average of the first n terms of a sequence is n. What is the 2008th term?",
  "(B) 4015",
  "Turn averages into sums: the first n terms add to n^2.",
  ["Sum of first n terms = n x n = n^2.",
   "The nth term is the difference of consecutive sums: n^2 - (n - 1)^2 = 2n - 1.",
   "For n = 2008: 4016 - 1 = 4015."],
  "The sequence is 1, 3, 5, ...; averages 1, 2, 3 check out.",
  "Answering 2008 confuses the average with the term itself.",
  ["2008", "4015", "4016", "4030056", "4032064"])

q(A + "13", "ABCD is a unit square and ABE is an equilateral triangle with E inside the square. R is the set of points in the square but outside the triangle whose distance from side AD is between 1/3 and 2/3. Find the area of R.",
  "(B) (12 - 5 sqrt(3))/36",
  "Take the strip of width 1/3 and cut away the part of the triangle inside it.",
  ["Put A = (0,0), B = (1,0), D = (0,1); distance from AD is x, so the strip is 1/3 <= x <= 2/3, area 1/3.",
   "The triangle's height above x is sqrt(3) x for x up to 1/2 and sqrt(3)(1 - x) after.",
   "Triangle area in the strip = 2 x integral from 1/3 to 1/2 of sqrt(3) x dx = sqrt(3)(1/4 - 1/9) = 5 sqrt(3)/36.",
   "R = 1/3 - 5 sqrt(3)/36 = (12 - 5 sqrt(3))/36."],
  "Numerically 0.333 - 0.241 = 0.093, positive and small, as the triangle fills much of the strip.",
  "Without calculus: the triangle's part is a trapezoid pair; forgetting to double one half gives the 72 answer.",
  ["(12 - 5 sqrt(3))/72", "(12 - 5 sqrt(3))/36", "sqrt(3)/18", "(3 - sqrt(3))/9", "sqrt(3)/12"])

q(A + "14", "A circle has radius log10(a^2) and circumference log10(b^4). Find log_a(b).",
  "(C) pi",
  "Pull the powers out of the logs and use C = 2 pi r.",
  ["Radius = 2 log a and circumference = 4 log b (base 10).",
   "4 log b = 2 pi x 2 log a, so log b = pi log a.",
   "log_a b = log b / log a = pi."],
  "If a = 10, the radius is 2, circumference 4 pi, so log b = pi and b = 10^pi; log_10 b = pi.",
  "Answering 10^(2 pi) mixes up b itself with log_a b.",
  ["1/(4 pi)", "1/pi", "pi", "2 pi", "10^(2 pi)"])

q(A + "15", "Build an equilateral triangle of side 1 outward on each side of a unit square. Then on each of the two new sides of every such triangle, build another equilateral triangle of side 1 outward. No interiors overlap. Let R be the union and S the smallest convex polygon containing R. Find the area inside S but outside R.",
  "(C) 1",
  "Look at one corner of the square: the pieces meeting there leave a thin gap.",
  ["At a corner of the square meet the square (90 degrees), two first triangles (60 each) and two second triangles (60 each): 330 degrees.",
   "The leftover 30-degree gap is closed by the hull: a triangle with two sides of length 1 and angle 30 degrees between them.",
   "Its area is (1/2) x 1 x 1 x sin 30 = 1/4.",
   "Four corners give 4 x 1/4 = 1."],
  "A computer hull of the 12 outer points has area 1 + 3 sqrt(3) + 1, i.e. the union plus 1.",
  "Assuming the hull is the diamond through the four first apexes ignores the second triangles that stick out past it.",
  ["1/4", "sqrt(2)/4", "1", "sqrt(3)", "2 sqrt(3)"])

q(A + "16", "A floor is a by b feet (whole numbers, b > a). A rectangle is painted on it leaving an unpainted border 1 foot wide all round, and the border is half the floor's area. How many pairs (a, b) are possible?",
  "(B) 2",
  "The painted part is (a - 2)(b - 2) and must be half of ab; then factor.",
  ["(a - 2)(b - 2) = ab/2 expands to ab - 4a - 4b + 8 = 0.",
   "Add 8 to both sides: (a - 4)(b - 4) = 8.",
   "With b > a and both factors positive: 1 x 8 gives (5, 12) and 2 x 4 gives (6, 8).",
   "Negative factor pairs would make a or b too small to leave a painted rectangle, so there are 2 pairs."],
  "5 x 12 = 60 with painted 3 x 10 = 30; 6 x 8 = 48 with painted 4 x 6 = 24.",
  "Forgetting the border is on both sides (using a - 1) gives a different equation.",
  ["1", "2", "3", "4", "5"])

q(A + "17", "Points A, B and C lie on y = x^2, with AB parallel to the x-axis, and triangle ABC is right-angled with area 2008. What is the sum of the digits of C's y-coordinate?",
  "(C) 18",
  "The right angle must be at C, and that forces the height of the triangle to be exactly 1.",
  ["Let A = (-a, a^2), B = (a, a^2), C = (c, c^2). A right angle at A or B would put C straight above or below A or B, which is impossible on the parabola.",
   "Right angle at C: (-a - c)(a - c) + (a^2 - c^2)^2 = 0, which simplifies to a^2 - c^2 = 1.",
   "So the height is 1, and the area is (1/2)(2a)(1) = a = 2008.",
   "c^2 = 2008^2 - 1 = 4,032,063, with digit sum 4 + 3 + 2 + 6 + 3 = 18."],
  "A code check of the dot product with a = 2008 confirms the right angle.",
  "Reporting the digit sum of 2008^2 = 4,032,064 gives 19.",
  ["16", "17", "18", "19", "20"])

q(A + "18", "A pyramid has square base ABCD of area 196 and apex E. Triangles ABE and CDE have areas 105 and 91. Find the volume.",
  "(E) 784",
  "Slice through E across AB and CD: you get a triangle with base 14 whose height is the pyramid's height.",
  ["The base side is 14.",
   "Distance from E to line AB is 2 x 105/14 = 15; to line CD it is 2 x 91/14 = 13.",
   "In the slice, a triangle with sides 15, 13 and base 14 has height 12 (Heron or the 5-12-13 and 9-12-15 split).",
   "Volume = (1/3) x 196 x 12 = 784."],
  "The base splits as 9 + 5 = 14: 9^2 + 12^2 = 15^2 and 5^2 + 12^2 = 13^2.",
  "Using a slant height (15 or 13) as the height overstates the volume.",
  ["392", "196 sqrt(6)", "392 sqrt(2)", "392 sqrt(3)", "784"])

q(A + "19", "f(z) = (4 + i) z^2 + alpha z + gamma for complex alpha, gamma. If f(1) and f(i) are both real, what is the smallest possible |alpha| + |gamma|?",
  "(B) sqrt(2)",
  "Write alpha = a + bi, gamma = c + di and set the imaginary parts to zero.",
  ["f(1) = 4 + i + alpha + gamma has imaginary part 1 + b + d = 0.",
   "f(i) = -(4 + i) + alpha i + gamma has imaginary part -1 + a + d = 0.",
   "So a = 1 - d and b = -1 - d, giving |alpha| = sqrt(2 + 2d^2), and |gamma| is at least |d| (take c = 0).",
   "Both are smallest at d = 0: |alpha| + |gamma| = sqrt(2)."],
  "alpha = 1 - i, gamma = 0: f(1) = 5 and f(i) = -4 - i + i + 1 = -3, both real.",
  "Forgetting that i^2 = -1 changes the sign in f(i).",
  ["1", "sqrt(2)", "2", "2 sqrt(2)", "4"])

q(A + "20", "A walker moves at 5 ft/s along a path with bins every 200 ft. A truck moves at 10 ft/s the same way and stops 30 s at each bin. As the walker passes a bin, the truck is just leaving the next bin ahead. How many times do they meet?",
  "(B) 5",
  "Track the gap between them over each 50-second truck cycle (20 s driving, 30 s stopped).",
  ["Start: gap 200 ft. While driving the gap grows by 5 ft/s for 20 s (+100); while stopped it shrinks by 5 ft/s for 30 s (-150).",
   "So each cycle the gap falls by 50 ft at the stop. After 4 cycles (t = 200 s) the gap is 0 just as the truck leaves: meeting 1.",
   "Next cycle the gap goes 0 up to 100, then down past 0 to -50: the walker passes the stopped truck (meeting 2), then the truck passes him while driving (meeting 3), and he passes it again at its next stop (meeting 4).",
   "Next cycle the gap rises from -50 just to 0 and falls again: they touch once more (meeting 5). After that the walker stays ahead."],
  "A code simulation of both positions finds exactly 5 meetings.",
  "Dividing distances alone, without the stops, misses the back-and-forth passing.",
  ["4", "5", "6", "7", "8"])

q(A + "21", "Circle A of radius 1 has its centre chosen at random on the segment from (0,0) to (2,0). Circle B of radius 1 has its centre chosen independently at random on the segment from (0,1) to (2,1). What is the probability that the circles meet?",
  "(E) (4 sqrt(3) - 3)/4",
  "They meet when the centres are at most 2 apart, which means the horizontal gap is at most sqrt(3).",
  ["Centres (x, 0) and (y, 1) are at distance sqrt((x - y)^2 + 1); this is at most 2 when |x - y| <= sqrt(3).",
   "In the 2 by 2 square of (x, y), the bad region is two corner triangles with legs 2 - sqrt(3).",
   "Their total area is (2 - sqrt(3))^2 = 7 - 4 sqrt(3).",
   "Probability = 1 - (7 - 4 sqrt(3))/4 = (4 sqrt(3) - 3)/4."],
  "That is about 0.982; a random simulation gives 0.982.",
  "Using |x - y| <= 2 makes the probability 1.",
  ["(2 + sqrt(2))/4", "(3 sqrt(3) + 2)/8", "(2 sqrt(2) - 1)/2", "(2 + sqrt(3))/4", "(4 sqrt(3) - 3)/4"])

q(A + "22", "A row of 16 parking spaces; 12 cars park in random spaces. Then a van needing 2 adjacent spaces arrives. What is the probability it can park?",
  "(E) 17/28",
  "Find the chance it cannot: the 4 empty spaces are all separated.",
  ["The empty spaces are a random 4 of 16: C(16,4) = 1820 equally likely sets.",
   "No two empties adjacent: place 12 cars, then choose 4 of the 13 gaps: C(13,4) = 715.",
   "P(cannot park) = 715/1820 = 11/28, so P(can park) = 17/28."],
  "17/28 is about 0.61, plausible with 4 gaps in 16.",
  "Answering 11/28 gives the chance of failure.",
  ["11/20", "4/7", "81/140", "3/5", "17/28"])

q(A + "23", "The base-10 logarithms of all divisors of 10^n add up to 792. Find n.",
  "(A) 11",
  "Pair each divisor d with 10^n/d: each pair's logs add to n.",
  ["10^n = 2^n 5^n has (n + 1)^2 divisors.",
   "Pairing d with 10^n/d, the average log is n/2, so the sum is n(n + 1)^2/2.",
   "n(n + 1)^2 = 1584 = 11 x 144, so n = 11."],
  "11 x 12^2 / 2 = 792.",
  "Counting n + 1 divisors instead of (n + 1)^2 gives a far too large n.",
  ["11", "12", "13", "14", "15"])

q(A + "24", "A0 = (0, 0). Points A1, A2, ... are on the x-axis and B1, B2, ... on y = sqrt(x), all distinct, and each A(n-1) Bn An is equilateral. What is the least n with A0An >= 100?",
  "(C) 17",
  "The side lengths grow by the same amount each time: they are 2/3, 4/3, 2, ...",
  ["If A(n-1) = (x, 0) and the side is s, then Bn = (x + s/2, s sqrt(3)/2) on y = sqrt(x) gives 3s^2/4 = x + s/2.",
   "Starting at x = 0 gives s1 = 2/3; checking the next steps shows s_n = 2n/3.",
   "So A0An = (2/3)(1 + 2 + ... + n) = n(n + 1)/3.",
   "n(n + 1) >= 300 first holds at n = 17 (306), since 16 x 17 = 272."],
  "A code run of the construction gives A0A17 = 102 and A0A16 about 90.7.",
  "Solving n(n + 1)/3 = 100 and rounding down gives 16, which is short.",
  ["13", "15", "17", "19", "21"])

q(A + "25", "Trapezoid ABCD has AB parallel to CD, AB = 11, BC = 5, CD = 19, DA = 7. The bisectors of angles A and D meet at P, and those of B and C meet at Q. Find the area of hexagon ABQCDP.",
  "(B) 30 sqrt(3)",
  "Hexagon = trapezoid minus triangles APD and BQC; P and Q sit halfway between the parallel sides.",
  ["Height: the legs cover a total overhang of 19 - 11 = 8; with x + y = 8 and 49 - x^2 = 25 - y^2 we get x = 5.5, so h = sqrt(49 - 30.25) = 5 sqrt(3)/2.",
   "Trapezoid area = (11 + 19)/2 x h = 75 sqrt(3)/2.",
   "P lies on both bisectors, so it is equally far from AB, AD and CD: that distance is h/2. So area APD = (1/2)(7)(h/2) = 7h/4, and likewise BQC = 5h/4.",
   "Hexagon = 75 sqrt(3)/2 - 3h = 75 sqrt(3)/2 - 15 sqrt(3)/2 = 30 sqrt(3)."],
  "Angles A and D add to 180 degrees, so angle APD is 90 degrees; the heights to AD and BC are consistent with that.",
  "Subtracting triangles with height h instead of h/2 removes twice too much.",
  ["28 sqrt(3)", "30 sqrt(3)", "32 sqrt(3)", "35 sqrt(3)", "36 sqrt(3)"])
