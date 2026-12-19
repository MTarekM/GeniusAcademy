"""AMC 12A 2025: our own restatements and step-by-step solutions (answers checked by code). Problems 5, 7, 10, 12, 14 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2025-Q"

q(A + "1", "Andy cycles north at 8 mph from 1:30. Betsy leaves the same spot at 2:30, cycling east at 12 mph. When are they the same distance from the start?",
  "(E) 4:30",
  "Measure time t in hours after 2:30.",
  ["Andy has ridden t + 1 hours: 8(t + 1). Betsy: 12t.", "8t + 8 = 12t gives t = 2, so 4:30."],
  "At 4:30 both are 24 miles out.",
  "Ignoring Andy's one-hour head start.",
  ["3:30", "3:45", "4:00", "4:15", "4:30"])

q(A + "2", "10 pounds of nuts are 50% peanuts, 20% cashews, 30% almonds. A second mix of 20% peanuts, 40% cashews, 40% almonds is added until the whole is 40% peanuts. How many pounds of cashews are there now?",
  "(B) 4",
  "Track peanuts to find how much was added.",
  ["With x pounds added: (5 + 0.2x)/(10 + x) = 0.4, so x = 5.", "Cashews: 2 from the first mix + 0.4 x 5 = 2 from the second: 4 pounds."],
  "Peanuts 6 out of 15 pounds is 40%.",
  "Answering with the cashew percentage instead of pounds.",
  ["3.5", "4", "4.5", "5", "6"])

q(A + "3", "15 people split into students (mean age 12) and teachers (mean age 55). Ash joining the students would raise their mean to 14; joining the teachers would lower theirs to 52. How old is Ash?",
  "(A) 28",
  "Let there be s students and 15 - s teachers.",
  ["Students: Ash = 14(s + 1) - 12s = 2s + 14.", "Teachers: Ash = 52(16 - s) - 55(15 - s) = 3s + 7.", "2s + 14 = 3s + 7 gives s = 7, so Ash is 28."],
  "Teachers: (8 x 55 + 28)/9 = 468/9 = 52.",
  "Forgetting that each team grows by one person.",
  ["28", "29", "30", "32", "33"])

q(A + "4", "Four statements: (1) at least one is true; (2) at least two are true; (3) at least two are false; (4) at least one is false. Each is true or false. How many are false?",
  "(B) 1",
  "Try each possible number of false statements.",
  ["If T statements are true, statement 1 says T >= 1, statement 2 says T >= 2, statement 3 says T <= 2, statement 4 says T <= 3.", "T = 3 makes 1, 2, 4 true and 3 false: that is 3 true statements, consistent.", "T = 0, 1, 2 or 4 each give a different count of true statements than assumed, so only one statement is false."],
  "A truth-table check of all 16 cases finds only this one.",
  "Assuming the true and false statements come in equal numbers.",
  ["0", "1", "2", "3", "4"])

q(A + "6", "Two students and two teachers pick four of six chairs around a round table at random. What is the probability that the students sit next to each other and the teachers sit next to each other?",
  "(B) 1/5",
  "Count ordered seat choices.",
  ["All: 6 x 5 x 4 x 3 = 360.", "Students: an adjacent pair (6) in 2 orders. Teachers: the other 4 chairs form a row with 3 adjacent pairs, in 2 orders.", "6 x 2 x 3 x 2 = 72, and 72/360 = 1/5."],
  "A computer check of all seatings gives 1/5.",
  "Treating the remaining four chairs as still a circle.",
  ["1/6", "1/5", "2/9", "3/13", "1/4"])

q(A + "8", "Pentagon ABCDE is in a circle with angle BEC = angle CED = 30 degrees. Lines AC and BD meet at F, AB = 9, AD = 24. What is BF?",
  "(E) 63/11",
  "Equal angles at E mean equal arcs BC and CD.",
  ["Angle BAD = angle BED = 60 degrees, so BD^2 = 81 + 576 - 216 = 441 and BD = 21.", "C is the midpoint of arc BD, so AC bisects angle BAD.", "BF/FD = 9/24 = 3/8, so BF = 21 x 3/11 = 63/11."],
  "FD = 168/11 and BF + FD = 21.",
  "Using a 120 degree angle at A.",
  ["57/11", "59/11", "60/11", "61/11", "63/11"])

q(A + "9", "w = 2 + i. Which real number r makes r, w, w^2 collinear in the complex plane?",
  "(E) 5/3",
  "w^2 = 3 + 4i; find where the line through w and w^2 meets the real axis.",
  ["Going from w to w^2 moves 1 right and 3 up.", "From (2, 1), going down 1 moves 1/3 left: r = 5/3."],
  "Slope from (5/3, 0) to (2, 1) is 3, same as to (3, 4).",
  "Using the line through 0 and w.",
  ["3/4", "1", "7/5", "3/2", "5/3"])

q(A + "11", "What is the sum of the coordinates of the orthocenter of the triangle A(2, 31), B(8, 27), C(18, 27)?",
  "(A) 5",
  "BC is horizontal, so the altitude from A is vertical.",
  ["Altitude from A: x = 2.", "AC has direction (16, -4), slope -1/4, so the altitude from B has slope 4: y = 27 + 4(x - 8).", "At x = 2: y = 3. Sum 5."],
  "The orthocenter lies outside the triangle, which fits an obtuse angle at B.",
  "Finding the centroid instead.",
  ["5", "17", "10 + 4 sqrt 17 + 2 sqrt 13", "113/3", "54"])

q(A + "13", "N is the largest size of a subset of {1, ..., 13} with no five consecutive integers. If N numbers are picked at random, what is the probability they contain no five consecutive integers?",
  "(D) 1/26",
  "Count which numbers are left out.",
  ["One omission leaves a run of at least 6, so N = 11 (two omissions).", "The left-out pair a < b needs a <= 5, b >= 9 and b - a <= 5: (4, 9), (5, 9), (5, 10).", "3 out of C(13, 2) = 78: probability 1/26."],
  "A computer check of all 11-element subsets agrees.",
  "Thinking N = 10.",
  ["3/130", "3/143", "5/143", "1/26", "5/78"])

q(A + "15", "A set is sum-free if no sum of two of its elements (repeats allowed) is also in it. What is the largest sum-free subset of {1, ..., 20}?",
  "(C) 10",
  "Show 10 is possible, then that 11 is not.",
  ["{11, ..., 20} works: any sum is at least 22.", "Let m be the largest element. For each other element s, m - s is between 1 and m - 1 and cannot be in the set.", "So the other elements and their partners m - s fill at most m - 1 <= 19 numbers: 2(size - 1) <= 19, size <= 10."],
  "The odd numbers 1, 3, ..., 19 are another sum-free set of size 10.",
  "Thinking every set of large numbers works, and adding 10.",
  ["8", "9", "10", "11", "12"])

q(A + "16", "Triangle ABC has AB = 80, BC = 45, AC = 75. The bisector of angle B meets the altitude to AB at P. What is BP?",
  "(D) 21",
  "Find where the altitude lands on AB, then use the half angle.",
  ["Foot D of the altitude from C: BD = (45^2 - 75^2 + 80^2)/160 = 17.5.", "cos B = 17.5/45 = 7/18, so cos(B/2) = sqrt((1 + 7/18)/2) = 5/6.", "In right triangle BDP: BP = BD/cos(B/2) = 21."],
  "Coordinates give BP = 21.0.",
  "Using cos B instead of cos(B/2).",
  ["18", "19", "20", "21", "22"])

q(A + "17", "(z + i)(z + 2i)(z + 3i) + 10 has three roots. What is the area of the triangle they form?",
  "(A) 6",
  "Shift to the middle factor: let z = t - 2i.",
  ["(t - i) t (t + i) + 10 = t^3 + t + 10 = 0.", "(t + 2)(t^2 - 2t + 5) = 0: t = -2, 1 + 2i, 1 - 2i.", "Base 4 (between 1 +/- 2i), height 3: area 6. Shifting does not change the area."],
  "Numerical roots give area 6.",
  "Expanding the cubic directly and solving it the hard way.",
  ["6", "8", "10", "12", "14"])

q(A + "18", "How many ordered triples (x, y, z) of different integers from 1 to 8 satisfy xy > z, xz > y and yz > x?",
  "(C) 186",
  "Sort them: with x < y < z, only xy > z can fail.",
  ["x = 1 never works. x = 2: z < 2y gives 2 + 3 + 3 + 2 + 1 = 11 sets.", "x = 3: all (4 + 3 + 2 + 1 = 10). x = 4: 6, x = 5: 3, x = 6: 1. Total 31 sets.", "Each set gives 6 orders: 186."],
  "A computer check of all ordered triples gives 186.",
  "Counting sets and forgetting the orders.",
  ["36", "84", "186", "336", "486"])

q(A + "19", "a, b, c are the roots of x^3 + kx + 1. What is a^3 b^2 + a^2 b^3 + b^3 c^2 + b^2 c^3 + c^3 a^2 + c^2 a^3?",
  "(E) k",
  "Group as the sum of a^2 b^2 (a + b).",
  ["a + b + c = 0, so a + b = -c and each term is -a^2 b^2 c.", "The sum is -abc(ab + bc + ca).", "abc = -1 and ab + bc + ca = k, so the sum is k."],
  "Numerical roots with k = 2 give 2.",
  "Sign slip with abc = -1.",
  ["-k", "-k + 1", "1", "k - 1", "k"])

q(A + "20", "A pentahedron has a 13 by 8 rectangular base. Its side faces are two isosceles triangles (base 8, equal sides 13) and two isosceles trapezoids (bases 7 and 13, legs 13). What is its volume?",
  "(C) 528",
  "It is a roof shape: a ridge of length 7 above the middle of the base.",
  ["Each ridge end sits above a point 3 in from a short side and 4 in from each long side, 5 from the nearest corners.", "The edge from that corner is 13, so the height is sqrt(169 - 25) = 12.", "Split into a prism (7 long, triangle 8 by 12: 336) and two end pyramids (3 by 8 base, height 12: 96 each). Total 528."],
  "Wedge formula: (12 x 8/6)(2 x 13 + 7) = 528.",
  "Treating it as a full prism of length 13 (624).",
  ["416", "520", "528", "676", "832"])

q(A + "21", "Nonnegative integers a, k, m satisfy (4^a + 4^(a+k) + ... + 4^(a+mk))/(2^a + 2^(a+k) + ... + 2^(a+mk)) = 964. What is a + k + m?",
  "(A) 8",
  "With x = 2^k, the ratio is 2^a (x^(m+1) + 1)/(x + 1).",
  ["964 = 4 x 241, and (x^(m+1) + 1)/(x + 1) is odd, so a = 2.", "(x^(m+1) + 1)/(x + 1) = 241: x = 16 with m + 1 = 3 gives 4097/17 = 241.", "k = 4, m = 2: a + k + m = 8."],
  "Direct computation: (16 + 4096 + 1048576)/(4 + 64 + 1024) = 964.",
  "Cancelling 4^i with 2^i term by term.",
  ["8", "9", "10", "11", "12"])

q(A + "22", "Three numbers are chosen at random from [0, 1]. What is the probability that the largest is more than twice each of the other two?",
  "(E) 1/4",
  "Fix the largest value a; the others must be below a/2.",
  ["For a given first number a, both others below a/2 has probability (a/2)^2 = a^2/4.", "Average over a: integral of a^2/4 from 0 to 1 = 1/12.", "Any of the 3 numbers can be the largest: 3/12 = 1/4."],
  "Simulation gives about 0.25.",
  "Forgetting to multiply by 3.",
  ["1/12", "1/9", "1/8", "1/6", "1/4"])

q(A + "23", "A positive integer is fair if it uses no digit twice, has no 0s, and no digit sits between two larger digits. How many fair integers are there?",
  "(C) 9841",
  "No digit between two larger ones means the digits rise to a peak and then fall.",
  ["Choose the set of k digits from 1 to 9; the largest is the peak.", "Each other digit goes left or right of the peak: 2^(k-1) numbers.", "Sum over k of C(9, k) 2^(k-1) = (3^9 - 1)/2 = 9841."],
  "A computer count of all digit strings gives 9841.",
  "Allowing only increasing or only decreasing numbers.",
  ["511", "2584", "9841", "17711", "19682"])

q(A + "24", "A circle of radius r is surrounded by 12 circles of radius 1, each touching it and its two neighbours. r = sqrt a + sqrt b + c. What is a + b + c?",
  "(C) 7",
  "Neighbouring small centres are 2 apart and lie on a circle of radius r + 1.",
  ["They are 30 degrees apart around the centre, so (r + 1) sin 15 = 1.", "1/sin 15 = sqrt 6 + sqrt 2.", "r = sqrt 6 + sqrt 2 - 1, so a + b + c = 6 + 2 - 1 = 7."],
  "r is about 2.86.",
  "Using sin 30 instead of sin 15.",
  ["3", "5", "7", "9", "11"])
