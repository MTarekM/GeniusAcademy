"""AIME 1994: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 3-7 and 13 are missing from our source; 14 and 15 need their figures. They stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1994-Q"

q(A + "1", "The list 3, 15, 24, 48, ... contains the positive multiples of 3 that are one less than a perfect square. Find the remainder when its 1994th term is divided by 1000.",
  "63",
  "Terms are n^2 - 1 where n is not a multiple of 3.",
  ["n runs through 2, 4, 5, 7, 8, 10, ...; the k-th value for even k is 3k/2 + 1.", "k = 1994 gives n = 2992.", "2992^2 - 1 ends like 992^2 - 1 = 984063, so the remainder is 63."],
  "Check k = 4: n = 7 and 48 = 7^2 - 1, matching the list.",
  "Including multiples of 3 for n, which give n^2 - 1 not divisible by 3.")

q(A + "2", "A circle with diameter PQ = 10 touches a circle of radius 20 from inside at P. Square ABCD has A and B on the big circle, CD tangent to the small circle at Q, and the small circle outside the square. AB = m + sqrt n. Find m + n.",
  "312",
  "Put the big circle's centre at the origin, P = (-20, 0), Q = (-10, 0).",
  ["CD lies on the line x = -10 and the square extends to the right, with AB on x = -10 + s and A, B = (-10 + s, +/- s/2).", "On the big circle: (s - 10)^2 + s^2/4 = 400, so s^2 - 16s - 240 = 0.", "s = 8 + sqrt 304, so m + n = 312."],
  "s is about 25.4, less than the big circle's diameter.",
  "Putting the square on the same side as the small circle.")

q(A + "8", "(0, 0), (a, 11) and (b, 37) form an equilateral triangle. Find ab.",
  "315",
  "Turning (a, 11) by 60 degrees about the origin gives (b, 37).",
  ["(a + 11i)(1/2 + i sqrt 3/2) = (a/2 - 11 sqrt 3/2) + i(a sqrt 3/2 + 11/2).", "Imaginary part 37 gives a = 21 sqrt 3; real part gives b = 5 sqrt 3.", "ab = 105 x 3 = 315."],
  "All sides squared are 1444: 1323 + 121, 75 + 1369, and (16 sqrt 3)^2 + 26^2 = 768 + 676.",
  "Turning the wrong way, which gives non-matching heights.")

q(A + "9", "Six pairs of matching tiles are in a bag. Tiles are drawn one at a time and kept, but a matching pair is set aside as soon as both are held. The game is lost if the player ever holds three tiles with no two matching. The probability of emptying the bag is p/q in lowest terms. Find p + q.",
  "394",
  "Only the number of unmatched tiles in hand matters: 0, 1 or 2.",
  ["With 2 unmatched tiles in hand, the next draw must be one of their 2 partners, or the game is lost.", "Following every possible state (full pairs left in the bag and unmatched tiles in hand) and multiplying the chances gives the exact probability.", "It comes to 9/385, so p + q = 394."],
  "An exact recursive computation gives 9/385.",
  "Forgetting that holding 1 unmatched tile is always safe.")

q(A + "10", "Triangle ABC has a right angle at C; the altitude from C meets AB at D. The sides are integers and BD = 29^3. cos B = m/n in lowest terms. Find m + n.",
  "450",
  "BD = BC^2/AB.",
  ["BC^2 = 29^3 AB forces AB = 29t^2 and BC = 29^2 t.", "AC^2 = AB^2 - BC^2 = 29^2 t^2 (t^2 - 29^2) must be a square, so t^2 - 841 = s^2, giving t - s = 1, t + s = 841: t = 421.", "cos B = BC/AB = 29/421, so m + n = 450."],
  "BD = BC cos B = 29^2 x 421 x 29/421 = 29^3.",
  "Taking cos B = AC/AB.")

q(A + "11", "94 bricks, each 4 by 10 by 19 inches, are stacked into a tower, each brick adding 4, 10 or 19 inches of height. How many different tower heights are possible?",
  "465",
  "Start from all 4s and count the extra height.",
  ["The height is 376 + 6a + 15b, where a bricks use 10 and b bricks use 19, with a + b <= 94.", "Different heights match different values of 2a + 5b, which range from 0 to 470.", "Only 1, 3, 463, 466, 468 and 469 are impossible, leaving 471 - 6 = 465."],
  "A computer count of all (a, b) gives 465 values.",
  "Counting all pairs (a, b) without noticing repeats like 2 x 5 = 5 x 2.")

q(A + "12", "A 24 m by 52 m field is to be split into equal square plots with sides parallel to the edges, using at most 1994 m of internal fence. What is the largest number of plots?",
  "702",
  "The square side must divide both 24 and 52, so it is 4/k for a whole number k.",
  ["Then there are 6k by 13k plots.", "Internal fence: (6k - 1) x 52 + (13k - 1) x 24 = 624k - 76 <= 1994, so k <= 3.", "k = 3: 18 x 39 = 702 plots."],
  "k = 3 uses 1796 m; k = 4 would need 2420 m.",
  "Forgetting that the fence along the outer edge is not internal.")
