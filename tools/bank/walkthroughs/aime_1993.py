"""AIME 1993: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problem 3 is missing from our source and 14 stays as a link for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1993-Q"

q(A + "1", "How many even integers between 4000 and 7000 have four different digits?",
  "728",
  "Choose the first digit, then the last digit, then the middle two.",
  ["First digit 4 or 6: the last digit is even and different, 4 choices; middle digits 8 x 7. That is 2 x 4 x 56 = 448.", "First digit 5: the last digit is any of 5 even digits; middle 8 x 7: 280.", "Total 728."],
  "A computer count gives 728.",
  "Forgetting that the first digit may itself be even.")

q(A + "2", "A traveller goes east, north, west, south, east, ... on days 1, 2, 3, 4, 5, ..., covering n^2/2 miles on day n. How far from the start is he after day 40?",
  "580",
  "Add the east-west and north-south moves separately.",
  ["East minus west: pairs (4k + 1)^2 - (4k + 3)^2, halved, give -8k - 4; over k = 0..9 that is -400.", "North minus south: pairs (4k + 2)^2 - (4k + 4)^2, halved, give -8k - 6; total -420.", "Distance sqrt(400^2 + 420^2) = 580."],
  "400 : 420 : 580 = 20 : 21 : 29, a right triangle.",
  "Forgetting to halve the squares.")

q(A + "4", "How many 4-tuples of integers 0 < a < b < c < d < 500 have a + d = b + c and bc - ad = 93?",
  "870",
  "Replace d by b + c - a.",
  ["bc - a(b + c - a) = (b - a)(c - a) = 93.", "With 0 < b - a < c - a: (1, 93) or (3, 31).", "d = a + 94 < 500 gives 405 values of a; d = a + 34 < 500 gives 465. Total 870."],
  "a = 1, b = 2, c = 94, d = 95: 188 - 95 = 93.",
  "Allowing b - a = 93, c - a = 1, which breaks b < c.")

q(A + "5", "P_0(x) = x^3 + 313x^2 - 77x - 8 and P_n(x) = P_(n-1)(x - n). Find the coefficient of x in P_20(x).",
  "763",
  "The shifts add up: P_20(x) = P_0(x - 210), since 1 + 2 + ... + 20 = 210.",
  ["The x coefficient of P_0(x - h) is 3h^2 - 2 x 313 h - 77.", "With h = 210: 132300 - 131460 - 77 = 763."],
  "Expanding by computer gives 763.",
  "Shifting by 20 instead of 210.")

q(A + "6", "What is the smallest positive integer that is a sum of 9, of 10 and of 11 consecutive integers?",
  "495",
  "Find what each condition says about the number.",
  ["A sum of 9 consecutive integers is 9 times the middle one: a multiple of 9. Of 11: a multiple of 11.", "A sum of 10 consecutive integers is 5(2a + 9), an odd multiple of 5.", "The smallest multiple of 99 that is an odd multiple of 5: 495."],
  "495 = 51 + ... + 59 (9 numbers) = 45 + ... + 54 (10) = 40 + ... + 50 (11).",
  "Forgetting the 'odd' part and answering 990.")

q(A + "7", "Three numbers a1, a2, a3 are drawn from 1 to 1000, then three more b1, b2, b3 from the rest. The probability that a box a1 x a2 x a3 fits inside a box b1 x b2 x b3 (sides parallel, after turning) is in lowest terms. Find numerator + denominator.",
  "5",
  "Only the relative order of the six numbers matters.",
  ["Sort the six numbers. The brick fits when, after sorting each group, every a is below the matching b.", "Of the C(6, 3) = 20 ways to choose which 3 of the 6 are a's, 5 work (a Catalan number).", "p = 1/4, so 1 + 4 = 5."],
  "The 5 good patterns of a's: positions {1,2,3}, {1,2,4}, {1,2,5}, {1,3,4}, {1,3,5}.",
  "Requiring only the largest a to be below the largest b.")

q(A + "8", "S has six elements. In how many ways can two subsets (not necessarily different, order not mattering) be chosen whose union is S?",
  "365",
  "Count ordered pairs first.",
  ["For ordered pairs (A, B), each element is in A only, B only or both: 3^6 = 729.", "Every unordered pair is counted twice, except A = B = S, counted once.", "(729 + 1)/2 = 365."],
  "For a 1-element set: pairs {S, S}, {S, empty}: 2 = (3 + 1)/2.",
  "Dividing 729 by 2 without fixing the A = B case.")

q(A + "9", "2000 points are on a circle. Label one point 1, count 2 points clockwise and label 2, count 3 more and label 3, and so on up to 1993. What is the smallest label on the same point as 1993?",
  "118",
  "Label k sits k(k + 1)/2 - 1 steps from label 1.",
  ["Labels j and 1993 coincide when j(j + 1)/2 and 1993 x 1994/2 leave the same remainder mod 2000.", "That means (1993 - j)(1994 + j) is a multiple of 4000.", "The smallest j that works is 118."],
  "A computer walk around the circle confirms that 118 and 1993 share a point.",
  "Using k(k + 1)/2 modulo 1993.")

q(A + "10", "A convex polyhedron has 32 faces, all triangles or pentagons. At each vertex T triangles and P pentagons meet. Find 100P + 10T + V.",
  "250",
  "Combine Euler's formula with counts of corners.",
  ["With t triangles and p pentagons: 3t = VT, 5p = VP, and t + p = 32, so V(T/3 + P/5) = 32.", "E = V(T + P)/2 and V - E + 32 = 2 give V(T + P - 2) = 60.", "T = P = 2 gives V = 30 in both (20 triangles, 12 pentagons). Answer 200 + 20 + 30 = 250."],
  "E = 60 and 30 - 60 + 32 = 2.",
  "Assuming each vertex has 3 faces.")

q(A + "11", "Alfred and Bonnie take turns tossing a coin; the first to get a head wins a game. The loser starts the next game. Alfred starts game 1. The probability Alfred wins game 6 is m/n in lowest terms. Find the last three digits of m + n.",
  "93",
  "The player who starts a game wins it with probability 2/3.",
  ["Let f be the chance Alfred starts a game. He wins with chance (2/3)f + (1/3)(1 - f), and he starts the next game only if he lost.", "Starting from f = 1 and updating five times gives Alfred's chance of winning game 6: 364/729.", "m + n = 1093, last three digits 093."],
  "Exact fractions by computer give 364/729.",
  "Assuming the winner starts the next game.")

q(A + "12", "Triangle ABC has A = (0, 0), B = (0, 420), C = (560, 0). A die has two faces each of A, B, C. Starting from P1 = (k, m) inside the triangle, each roll gives a vertex L and P_(n+1) is the midpoint of P_n and L. If P7 = (14, 92), find k + m.",
  "344",
  "Work backwards: P_n = 2P_(n+1) - L.",
  ["Each backwards step doubles the point and subtracts a vertex; only one choice keeps the point inside the triangle.", "From (14, 92): (28, 184), (56, 368), (112, 316), (224, 212), (448, 4), (336, 8).", "k + m = 336 + 8 = 344."],
  "A search over all 729 vertex sequences finds only this path.",
  "Working forwards and guessing the rolls.")

q(A + "13", "Jenny (1 ft/s) and Kenny (3 ft/s) walk the same way on parallel paths 200 ft apart. A round building of diameter 100 sits midway. The moment the building first blocks their view, they are 200 ft apart. After t seconds they see each other again; t in lowest terms is m/n. Find m + n.",
  "163",
  "At the first block they are directly across from each other, with the line of sight tangent to the building.",
  ["Put the building's centre at the origin: Jenny at (t - 50, 100), Kenny at (3t - 50, -100).", "Their line passes through (2t - 50, 0) with direction (2t, -200); its distance from the centre is 100|2t - 50|/sqrt(t^2 + 10000).", "Setting this to 50: 15t^2 - 800t = 0, so t = 160/3 and m + n = 163."],
  "A numerical search finds the line touches the circle again at t = 53.33.",
  "Forgetting they move at different speeds.")

q(A + "15", "CH is an altitude of triangle ABC. The incircles of ACH and BCH touch CH at R and S. AB = 1995, AC = 1994, BC = 1993. RS = m/n in lowest terms. Find m + n.",
  "997",
  "Use tangent lengths in each right triangle.",
  ["HR = (AH + CH - AC)/2 and HS = (BH + CH - BC)/2, so RS = |(AH - BH) - (AC - BC)|/2.", "AH - BH = (AC^2 - BC^2)/AB = 3987/1995, and AC - BC = 1.", "RS = (1992/1995)/2 = 332/665, so m + n = 997."],
  "AH + BH = 1995 and AH - BH = 3987/1995 give AH and BH both positive.",
  "Assuming R and S are at the same height.")
