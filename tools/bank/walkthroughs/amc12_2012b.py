"""AMC 12B 2012: our own restatements and step-by-step solutions (answers checked by code). Problems 12, 20-22, 24, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2012-Q"

q(A + "1", "Each of 4 classrooms has 18 students and 2 pet rabbits. How many more students than rabbits are there in all?",
  "(C) 64",
  "Find the difference in one room, then multiply by 4.",
  ["Per room: 18 - 2 = 16.", "Four rooms: 4 x 16 = 64."],
  "72 students minus 8 rabbits = 64.",
  "Answering 72 counts students only.",
  ["48", "56", "64", "72", "80"])

q(A + "2", "A circle of radius 5 sits inside a rectangle, touching it, and the rectangle's length is twice its width. Find the rectangle's area.",
  "(E) 200",
  "The circle touches the two long sides, so the width equals the diameter.",
  ["Width = 10, length = 20.", "Area = 200."],
  "The circle (area 25 pi, about 79) fits easily inside 200.",
  "Using the radius as the width gives 50.",
  ["50", "100", "125", "150", "200"])

q(A + "3", "A chipmunk hides 3 acorns per hole and a squirrel 4 per hole. They hide the same number of acorns, but the squirrel uses 4 fewer holes. How many acorns did the chipmunk hide?",
  "(D) 48",
  "Let the squirrel dig h holes; the chipmunk dug h + 4.",
  ["4h = 3(h + 4) gives h = 12.", "Acorns = 4 x 12 = 48."],
  "Chipmunk: 16 holes x 3 = 48.",
  "Answering 12 or 16 gives holes, not acorns.",
  ["30", "36", "42", "48", "54"])

q(A + "4", "A euro is worth $1.30. One person has $500 and another 400 euros. By what percent is the second person's money worth more?",
  "(B) 4",
  "Convert the euros to dollars first.",
  ["400 euros = 400 x 1.30 = $520.", "520 is 20 more than 500, and 20/500 = 4%."],
  "1.04 x 500 = 520.",
  "Comparing 400 with 500 directly mixes currencies.",
  ["2", "4", "6.5", "8", "13"])

q(A + "5", "Two whole numbers add to 26; adding two more makes 41; adding two more makes 57. What is the least number of even numbers among the six?",
  "(A) 1",
  "Look at each pair's sum: 26, then 15, then 16.",
  ["First pair sums to 26 (even): it can be two odd numbers.", "Second pair sums to 41 - 26 = 15 (odd): one must be even.", "Third pair sums to 16 (even): two odd numbers work.", "So at least 1 even number, and 1 is possible."],
  "Example: 13, 13, 7, 8, 7, 9.",
  "Assuming an even sum needs two even numbers.",
  ["1", "2", "3", "4", "5"])

q(A + "6", "To estimate x - y (with x > y > 0), someone rounds x up by a small amount and y down by the same amount, then subtracts. Which is always true?",
  "(A) The estimate is larger than x - y",
  "Rounding x up and y down both push the difference up.",
  ["(x + e) - (y - e) = x - y + 2e.", "Since e > 0, the estimate is bigger than x - y."],
  "x = 5, y = 3, e = 0.1: 5.1 - 2.9 = 2.2 > 2.",
  "Thinking the two roundings cancel.",
  ["Her estimate is larger than x - y", "Her estimate is smaller than x - y", "Her estimate equals x - y", "Her estimate equals y - x", "Her estimate is 0"])

q(A + "7", "Lights hang 6 inches apart in the repeating pattern red, red, green, green, green. How many feet apart are the 3rd and 21st red lights?",
  "(E) 22.5",
  "Red lights sit at positions 1, 2, 6, 7, 11, 12, ...: two reds every 5 lights.",
  ["The 3rd red is light 6.", "The 21st red: after 10 blocks of 5 (20 reds) the next red is light 51.", "Gaps between lights 6 and 51: 45 gaps x 6 inches = 270 inches = 22.5 feet."],
  "Red number 2k + 1 is light 5k + 1: k = 1 gives 6, k = 10 gives 51.",
  "Counting lights (46) instead of gaps (45).",
  ["18", "18.5", "20", "20.5", "22.5"])

q(A + "8", "A chef picks one of 4 desserts for each day of a week starting Sunday, never the same two days in a row, and Friday must be cake. How many menus are possible?",
  "(A) 729",
  "Count forward to Friday, then Saturday has 3 choices.",
  ["Without the Friday rule, Sunday has 4 choices and each later day 3.", "The menus Sunday to Friday number 4 x 3^5 = 972, and by symmetry each dessert is equally likely on Friday: 972/4 = 243 end in cake.", "Saturday: 3 choices. Total 243 x 3 = 729."],
  "A code check of all 4^7 menus finds 729.",
  "Forgetting Saturday must differ from Friday gives 972.",
  ["729", "972", "1024", "2187", "2304"])

q(A + "9", "Walking down a stopped escalator takes 60 seconds; walking down the moving escalator takes 24 seconds. How long does riding it (standing) take?",
  "(B) 40",
  "Add speeds: walking covers 1/60 of the length per second, both together 1/24.",
  ["Escalator speed = 1/24 - 1/60 = (5 - 2)/120 = 1/40 per second.", "Standing takes 40 seconds."],
  "Together: 1/60 + 1/40 = 1/24.",
  "Subtracting times (60 - 24 = 36) instead of rates.",
  ["36", "40", "42", "48", "52"])

q(A + "10", "Find the area of the polygon whose corners are the intersection points of x^2 + y^2 = 25 and (x - 4)^2 + 9y^2 = 81.",
  "(B) 27",
  "Replace y^2 by 25 - x^2 in the second equation.",
  ["(x - 4)^2 + 9(25 - x^2) = 81 gives -8x^2 - 8x + 160 = 0, i.e. x^2 + x - 20 = 0: x = 4 or x = -5.", "x = 4 gives y = +/- 3; x = -5 gives y = 0.", "Triangle with base 6 (from (4,-3) to (4,3)) and height 9: area 27."],
  "All three points satisfy both equations.",
  "Missing the point (-5, 0) gives no polygon at all.",
  ["24", "27", "36", "37.5", "42"])

q(A + "11", "A and B are consecutive whole numbers (B = A + 1) used as bases with 132 (base A) + 43 (base B) = 69 (base A + B). Find A + B.",
  "(C) 13",
  "Write each numeral in base 10.",
  ["A^2 + 3A + 2 + 4B + 3 = 6(A + B) + 9.", "With B = A + 1: A^2 + 7A + 9 = 12A + 15, so A^2 - 5A - 6 = 0 and A = 6.", "A + B = 13 (digits 4 and 9 fit their bases)."],
  "132 in base 6 is 56, 43 in base 7 is 31, 69 in base 13 is 87: 56 + 31 = 87.",
  "Forgetting that the digit 4 needs base above 4 and the digit 9 a base above 9.",
  ["9", "11", "13", "15", "17"])

q(A + "13", "a, b, c, d are each a fair die roll. What is the chance that y = x^2 + ax + b and y = x^2 + cx + d share at least one point?",
  "(D) 31/36",
  "Subtracting: (a - c)x = d - b. This has a solution unless a = c and b differs from d.",
  ["If a and c differ, there's exactly one meeting point.", "If a = c (probability 1/6), they meet only if b = d too (probability 1/6).", "P(no meeting) = (1/6)(5/6) = 5/36, so P(meet) = 31/36."],
  "A code count over all 1296 rolls gives 1116 = 31/36 of them.",
  "Forgetting the case a = c, b = d (the same parabola) gives 30/36.",
  ["1/2", "25/36", "5/6", "31/36", "1"])

q(A + "14", "A number from 0 to 999 goes to player 1, who doubles it and passes it on; player 2 adds 50 and passes it back; and so on. The last to produce a number below 1000 wins. What is the digit sum of the smallest start that makes player 1 win?",
  "(A) 7",
  "Player 1 wins if player 2 is the first to reach 1000 or more.",
  ["After moves the numbers are N, 2N, 2N + 50, 4N + 100, 4N + 150, 8N + 300, 8N + 350, 16N + 700, 16N + 750, ...", "Player 1 wins when 16N + 700 < 1000 but 16N + 750 >= 1000 (or a similar pair earlier).", "16N >= 250 and 16N < 300 gives N = 16 (16 x 16 = 256). Smaller N let the game run to player 1's overflow.", "Digit sum of 16: 7."],
  "Simulating N = 16 by code: player 2 is the first to pass 999.",
  "Taking the condition at the wrong pair of moves gives N = 13 or similar.",
  ["7", "8", "9", "10", "11"])

q(A + "15", "A disc of radius 12 is cut into sectors of 120 and 240 degrees, and each is rolled into a cone. What is the ratio of the smaller cone's volume to the larger's?",
  "(C) sqrt(10)/10",
  "Each cone has slant height 12; its base circumference is the sector's arc.",
  ["120-degree sector: base radius 4, height sqrt(144 - 16) = sqrt(128).", "240-degree sector: base radius 8, height sqrt(144 - 64) = sqrt(80).", "Ratio = (16 sqrt 128)/(64 sqrt 80) = (1/4) sqrt(8/5) = sqrt(10)/10."],
  "Numerically 0.316 for both expressions.",
  "Scaling volumes by the cube of the angle ratio (1/8) treats the cones as similar, which they are not.",
  ["1/8", "1/4", "sqrt(10)/10", "sqrt(5)/6", "sqrt(5)/5"])

q(A + "16", "Three friends hear four songs. No song is liked by all three, and for each pair of friends there is a song liked by exactly that pair. In how many ways can the likes be arranged?",
  "(B) 132",
  "Each song is liked by one of 7 groups (not all three); count with inclusion-exclusion over the three required pairs.",
  ["Total arrangements: 7^4 = 2401.", "Missing a given pair: 6^4 = 1296 (three pairs). Missing two pairs: 5^4 = 625 (three ways). Missing all three: 4^4 = 256.", "2401 - 3(1296) + 3(625) - 256 = 132."],
  "A code count over all 7^4 choices gives 132.",
  "Forgetting songs nobody likes leaves only 6 groups per song.",
  ["108", "132", "671", "846", "1105"])

q(A + "17", "Square PQRS is in the first quadrant. Lines SP, RQ, PQ and SR pass through (3, 0), (5, 0), (7, 0) and (13, 0). Find the sum of the coordinates of the square's centre.",
  "(C) 32/5",
  "Opposite sides are parallel and equally spaced: the spacing of SP and RQ must equal that of PQ and SR.",
  ["If PQ points along (cos t, sin t), the gap between SP and RQ is 2|cos t| and between PQ and SR is 6|sin t|; equal gaps give tan t = 1/3 in size.", "The centre lies on the line through (4, 0) parallel to SP and on the line through (10, 0) parallel to PQ.", "With PQ along (3, -1) and SP along (1, 3) (so the square is above the axis): (4 + t, 3t) = (10 + 3s, -s) gives t = 0.6, centre (4.6, 1.8).", "Sum 6.4 = 32/5."],
  "The other slope choice puts the centre below the x-axis, so it is ruled out.",
  "Assuming the sides are horizontal and vertical.",
  ["6", "31/5", "32/5", "33/5", "34/5"])

q(A + "18", "How many orderings of 1 to 10 have the property that every number after the first has a neighbour value (one more or one less) somewhere before it?",
  "(B) 512",
  "The numbers placed so far always form a block of consecutive values; each new number extends the block up or down.",
  ["Once the first number is chosen, every later step adds the next value just above or just below the block.", "The ordering is fixed by which of the 9 later steps go up; the first number must then equal 1 + (number of down steps).", "So each up/down pattern of 9 steps gives exactly one ordering: 2^9 = 512."],
  "A code check of all 10! orderings finds 512.",
  "Multiplying by 10 choices for the first number overcounts: the pattern decides it.",
  ["120", "512", "1024", "181,440", "362,880"])

q(A + "19", "A unit cube has corner P1 with neighbours P2, P3, P4, and Pi' is opposite Pi. A regular octahedron has one vertex on each of P1P2, P1P3, P1P4, P1'P2', P1'P3', P1'P4'. Find its side length.",
  "(A) 3 sqrt(2)/4",
  "Put P1 at the origin; by symmetry the vertices are (a,0,0), (0,a,0), (0,0,a) and (1-a,1,1), (1,1-a,1), (1,1,1-a).",
  ["Side within one triangle: distance between (a,0,0) and (0,a,0) = a sqrt(2).", "Side across: (a,0,0) to (1,1-a,1) has length^2 = 2(1 - a)^2 + 1.", "Set 2a^2 = 2(1 - a)^2 + 1: a = 3/4, side = 3 sqrt(2)/4."],
  "The opposite pair (a,0,0) and (1-a,1,1) are sqrt(2.25) = 1.5 apart, which is side x sqrt 2, as in a regular octahedron.",
  "Taking a = 1/2 (midpoints) gives an octahedron that isn't regular.",
  ["3 sqrt(2)/4", "7 sqrt(6)/16", "sqrt(5)/2", "2 sqrt(3)/3", "sqrt(6)/2"])

q(A + "23", "P(z) = 4z^4 + az^3 + bz^2 + cz + d with whole numbers 0 <= d <= c <= b <= a <= 4 has a zero of size 1. Find the sum of P(1) over all such polynomials.",
  "(B) 92",
  "Check the candidates on the unit circle that the coefficient pattern allows: -1, +/- i, cube roots and fifth roots of unity.",
  ["z = -1: 4 - a + b - c + d = 0 forces a = 4, b = c, d = 0: (4,0,0,0), (4,1,1,0), (4,2,2,0), (4,3,3,0), (4,4,4,0).", "4z^4 + 4z^3 + 4z^2 = 4z^2(z^2 + z + 1) has cube roots of unity: (4,4,0,0).", "4(z^4 + z^3 + z^2 + z + 1) has fifth roots of unity: (4,4,4,4).", "P(1) values: 8 + 10 + 12 + 14 + 16 + 12 + 20 = 92."],
  "A code search over all 70 allowed coefficient sets finds exactly these 7.",
  "Missing the fifth-roots case (4,4,4,4) gives 72.",
  ["84", "92", "100", "108", "120"])
