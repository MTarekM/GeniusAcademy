"""AMC 12A 2017: our own restatements and step-by-step solutions (answers checked by code). Problems 3, 12, 16, 22, 24, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2017-Q"

q(A + "1", "Popsicles cost $1 each, $2 for a box of 3, or $3 for a box of 5. What is the most popsicles $8 can buy?",
  "(D) 13",
  "The 5-box is the best value (60 cents each), then the 3-box.",
  ["Two 5-boxes cost $6 and give 10 popsicles.", "The last $2 buys a 3-box: 13 in total.", "Any other mix of boxes gives fewer."],
  "A code check of every combination finds 13 as the most.",
  "Buying a third 5-box isn't affordable ($9).",
  ["8", "11", "12", "13", "15"])

q(A + "2", "Two nonzero numbers add to 4 times their product. Find the sum of their reciprocals.",
  "(C) 4",
  "1/x + 1/y = (x + y)/(xy).",
  ["Write the reciprocal sum over a common denominator: (x + y)/(xy).", "x + y = 4xy, so it equals 4."],
  "x = y = 1/2: sum 1 = 4 x 1/4, and 2 + 2 = 4.",
  "Answering 1/4 flips the ratio.",
  ["1", "2", "4", "8", "12"])

q(A + "4", "To cross a square field corner to corner, one person walks along two sides and another walks straight along the diagonal. About how much shorter is the diagonal walk: 30%, 40%, 50%, 60% or 70%?",
  "(A) 30%",
  "For side 1, the walks are 2 and sqrt(2).",
  ["Saving = 2 - sqrt(2), about 0.586.", "As a fraction of 2: about 29%, closest to 30%."],
  "1 - sqrt(2)/2 is about 0.29.",
  "Dividing the saving by sqrt(2) instead of by 2.",
  ["30%", "40%", "50%", "60%", "70%"])

q(A + "5", "Of 30 people, 20 all know each other and 10 know nobody. People who know each other hug; others shake hands. How many handshakes?",
  "(B) 245",
  "Every handshake involves at least one of the 10 strangers.",
  ["Each stranger shakes hands with the 20: 200.", "The strangers shake hands among themselves: C(10,2) = 45.", "Total 245."],
  "All pairs: C(30,2) = 435; hugs C(20,2) = 190; 435 - 190 = 245.",
  "Counting stranger-stranger handshakes twice gives 290.",
  ["240", "245", "290", "480", "490"])

q(A + "6", "Rods of every whole length 1 to 30 cm, one each. Rods of 3, 7 and 15 are on the table. How many of the remaining rods can complete a quadrilateral with positive area?",
  "(B) 17",
  "Four lengths make a quadrilateral when the longest is less than the sum of the other three.",
  ["If the new rod d is the longest: d < 25. Otherwise 15 < 3 + 7 + d, so d > 5.", "d from 6 to 24 gives 19 values.", "Remove 7 and 15 (already used): 17."],
  "d = 5 fails (3 + 7 + 5 = 15 is not more than 15).",
  "Forgetting the rods already used gives 19.",
  ["16", "17", "18", "19", "20"])

q(A + "7", "f(1) = 2; for even n, f(n) = f(n - 1) + 1; for odd n > 1, f(n) = f(n - 2) + 2. Find f(2017).",
  "(B) 2018",
  "The odd values step up by 2 each time: f(1) = 2, f(3) = 4, f(5) = 6, ...",
  ["For odd n = 2k + 1: f(n) = 2 + 2k = n + 1.", "f(2017) = 2018."],
  "The even rule never affects odd inputs.",
  "Doubling 2017 gives 4034.",
  ["2017", "2018", "4034", "4035", "4036"])

q(A + "8", "The points within 3 of a segment AB fill a volume of 216 pi. Find AB.",
  "(D) 20",
  "The region is a cylinder of radius 3 with half-balls on both ends.",
  ["Two half-balls make a ball: (4/3) pi 27 = 36 pi.", "The cylinder: 9 pi L.", "36 pi + 9 pi L = 216 pi gives L = 20."],
  "With L = 20: 180 pi + 36 pi = 216 pi.",
  "Forgetting the rounded ends gives 24.",
  ["6", "12", "18", "20", "24"])

q(A + "9", "S is the set of points where two of 3, x + 2 and y - 4 are equal and the third is no bigger. Describe S.",
  "(E) three rays with a common point",
  "Take each pair to be equal in turn.",
  ["3 = x + 2 >= y - 4: x = 1, y <= 7 (a ray downward).", "3 = y - 4 >= x + 2: y = 7, x <= 1 (a ray to the left).", "x + 2 = y - 4 >= 3: y = x + 6 with x >= 1 (a ray up and right).", "All three start at (1, 7)."],
  "At (1, 7) all three quantities equal 3.",
  "Treating each equality as a full line.",
  ["a single point", "two intersecting lines", "three lines meeting at three points", "a triangle", "three rays with a common point"])

q(A + "10", "One number is chosen at random from [0, 2017] and another from [0, 4034]. What is the probability the second is larger?",
  "(C) 3/4",
  "Split by whether the second number lands above 2017.",
  ["With probability 1/2 it is above 2017 and wins for sure.", "Otherwise both are uniform on [0, 2017] and it wins half the time.", "1/2 + 1/4 = 3/4."],
  "The area picture: a 2017 by 4034 rectangle with a corner triangle of 1/4 losing.",
  "Answering 2/3 from the ratio of interval lengths.",
  ["1/2", "2/3", "3/4", "5/6", "7/8"])

q(A + "11", "The interior angles of a convex polygon, with one left out, add to 2017. What is the missing angle?",
  "(D) 143",
  "The full sum is a multiple of 180, and the missing angle is under 180.",
  ["The next multiple of 180 above 2017 is 2160 = 12 x 180, the angle sum of a 14-sided polygon.", "Missing angle = 2160 - 2017 = 143."],
  "143 is between 0 and 180, as a convex angle must be.",
  "Subtracting from 1980 gives a negative angle.",
  ["37", "63", "117", "143", "163"])

q(A + "13", "A drive usually takes 180 minutes. One day, after a third of the way, the driver slows by 20 mph, and the trip takes 276 minutes. How long is the drive?",
  "(B) 135 miles",
  "Usual speed is d/3 mph; the first third still takes 60 minutes.",
  ["The rest (2d/3 miles) takes 216 minutes = 3.6 hours at d/3 - 20 mph.", "2d/3 = 3.6(d/3 - 20) gives 2d = 3.6d - 216, so d = 135."],
  "Usual speed 45 mph; slowed to 25: 90 miles take 3.6 hours.",
  "Applying the slow speed to the whole trip.",
  ["132", "135", "138", "141", "144"])

q(A + "14", "Five people sit in a row. A won't sit next to B or C, and D won't sit next to E. How many seatings work?",
  "(C) 28",
  "Place A first; A's neighbours must come from D and E.",
  ["A at an end (2 ends): its neighbour is D or E (2 ways); the other of D, E must avoid that neighbour, leaving 2 seats, and B, C fill the rest in 2 ways: 2 x 2 x 2 x 2 = 16.", "A in one of the 3 middle seats: its neighbours are D and E in either order (2 ways), which keeps D and E apart, and B, C fill the last 2 seats (2 ways): 3 x 2 x 2 = 12.", "Total 16 + 12 = 28."],
  "Example: D A E B C works.",
  "Forgetting the D-E rule gives more.",
  ["12", "16", "28", "32", "40"])

q(A + "15", "f(x) = sin x + 2 cos x + 3 tan x (radians). In which interval is the smallest positive root?",
  "(D) (3, 4)",
  "Check the sign of f on each quarter turn.",
  ["On (0, pi/2) every term is positive, so no root.", "On (pi/2, pi), 2 cos x + 3 tan x is negative and outweighs sin x, so f < 0; f(pi) = -2.", "At 5pi/4: about -0.71 - 1.41 + 3 = 0.88 > 0, so the root lies between pi and 5pi/4, inside (3, 4)."],
  "A numeric scan finds the root near 3.775.",
  "Looking for a root before pi where f has no sign change.",
  ["(0, 1)", "(1, 2)", "(2, 3)", "(3, 4)", "(4, 5)"])

q(A + "17", "Of the 24 complex numbers with z^24 = 1, for how many is z^6 real?",
  "(D) 12",
  "z^6 is real exactly when z^6 = +/- 1, i.e. z^12 = 1.",
  ["z^6 is a 4th root of unity: 1, i, -1, -i.", "It is real for 1 and -1, which is when z^12 = 1.", "12 of the 24 roots satisfy that."],
  "Half of the 24 roots.",
  "Counting only z^6 = 1 gives 6.",
  ["0", "4", "6", "12", "24"])

q(A + "18", "S(n) is the digit sum of n, and S(n) = 1274. Which could be S(n + 1): 1, 3, 12, 1239 or 1265?",
  "(D) 1239",
  "Adding 1 changes the digit sum by 1 - 9k, where k is the number of trailing 9s.",
  ["So S(n + 1) leaves the same remainder as 1275 on division by 9, i.e. 6.", "Remainders: 1 gives 1, 3 gives 3, 12 gives 3, 1239 gives 6, 1265 gives 5.", "Only 1239 fits (n ending in four 9s)."],
  "1274 + 1 - 9 x 4 = 1239.",
  "Thinking S(n + 1) is always S(n) + 1.",
  ["1", "3", "12", "1239", "1265"])

q(A + "19", "In a 3-4-5 right triangle, a square of side x shares the right-angle corner; in another, a square of side y has a side on the hypotenuse. Find x/y.",
  "(D) 37/35",
  "Use similar triangles for each placement.",
  ["Corner square: x/3 + x/4 = 1, so x = 12/7.", "Hypotenuse square: the height to the hypotenuse is 12/5, and y/(12/5) + y/5 = 1, so y = 60/37.", "x/y = (12/7)(37/60) = 37/35."],
  "x is a little bigger than y, as the ratio says.",
  "Using the hypotenuse 5 as the base for both.",
  ["12/13", "35/37", "1", "37/35", "13/12"])

q(A + "20", "How many pairs (a, b) with a > 0 real and b a whole number from 2 to 200 satisfy (log_b a)^2017 = log_b(a^2017)?",
  "(E) 597",
  "With t = log_b a the equation is t^2017 = 2017t.",
  ["t = 0 or t^2016 = 2017, so t = 0 or t = +/- 2017^(1/2016): 3 values.", "Each t gives one a for every b.", "199 values of b x 3 = 597."],
  "Each solution a = b^t is a positive real.",
  "Forgetting the negative root of t^2016 = 2017.",
  ["198", "199", "398", "399", "597"])

q(A + "21", "Start with S = {0, 10}. Repeatedly add any whole number that is a root of a polynomial (degree at least 1) whose coefficients are all in S. How many elements end up in S?",
  "(D) 9",
  "A whole-number root must divide the nonzero constant term, and S's numbers never exceed 10 in size.",
  ["So every root divides 10: the only candidates are +/-1, +/-2, +/-5, +/-10.", "They can all be reached step by step: -1 from 10x + 10, then 1 (from 10x^10 - x^9 - ... - 1), then +/-2, +/-5 and -10.", "With 0 and 10 that is 9 elements."],
  "No new number can ever have size above 10.",
  "Missing -10, which needs 1 in S first (x + 10 = 0).",
  ["4", "5", "7", "9", "11"])

q(A + "23", "g(x) = x^3 + ax^2 + x + 10 has three distinct roots, all of which are roots of f(x) = x^4 + x^3 + bx^2 + 100x + c. Find f(1).",
  "(C) -7007",
  "f must equal g times a linear factor (x - r).",
  ["(x^3 + ax^2 + x + 10)(x - r): the x term is 10 - r = 100, so r = -90.", "The x^3 term gives a - r = 1, so a = -89.", "f(1) = g(1)(1 - r) = (1 - 89 + 1 + 10)(91) = -77 x 91 = -7007."],
  "b = 1 - ar = 1 - 8010 and c = -10r = 900 are consistent.",
  "Taking r = 90 flips the sign of the factor.",
  ["-9009", "-8008", "-7007", "-6006", "-5005"])
