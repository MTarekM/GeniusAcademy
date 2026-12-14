"""Genius Academy step-by-step solutions for AIME 2024 I and II.

The statements belong to the MAA and stay linked (AoPS wiki); these walkthroughs are written by
Genius Academy in its own words. Every final answer matches the official answer key, and the
counting and numeric steps were re-checked by code on 2026-12-14.
"""

W = {}


def w(rid, answer, *steps):
    W[rid] = {"answer": answer, "steps": list(steps)}


I = "OFF-AIMEI-2024-Q"

w(I + "1", "204",
  "Let the coffee stop be t hours. Walking time is 9/s at speed s and 9/(s+2) at speed s+2.",
  "The two totals differ only in walking time: 9/s − 9/(s+2) = 4 − 2.4 = 1.6 hours.",
  "This gives s² + 2s − 11.25 = 0, so s = 2.5 km/h, walking takes 3.6 h and t = 0.4 h = 24 minutes.",
  "At 3 km/h the walk takes 3 hours, so the whole trip is 180 + 24 = 204 minutes.")
w(I + "2", "25",
  "Bring the exponents down: x·log_x(y) = 10 and 4y·log_y(x) = 10.",
  "Multiply the two equations. Since log_x(y)·log_y(x) = 1, we get 4xy = 100.",
  "So xy = 25.")
w(I + "3", "809",
  "Mark each pile size as winning or losing for the player about to move (moves take 1 or 4).",
  "Working up from 0 shows the losing sizes are exactly those ≡ 0 or 2 (mod 5).",
  "Check the pattern: from 0 or 2 (mod 5) every move lands on a winning size, and from any other size some move reaches 0 or 2 (mod 5).",
  "Bob wins when n is a losing size for Alice: 404 multiples of 5 plus 405 numbers ≡ 2 (mod 5) up to 2024, total 809.")
w(I + "4", "116",
  "There are C(10,4) = 210 possible draws, and exactly 1 of them is Jen's own set.",
  "Draws that share at most one number with her set: C(6,4) + 4·C(6,3) = 15 + 80 = 95.",
  "So 210 − 95 = 115 draws win a prize, and the grand prize is 1 of them.",
  "The conditional probability is 1/115, so m + n = 116.")
w(I + "5", "104",
  "Put line DC on the x-axis with D = (0,0) and C = (107,0). A lies on the other side from EFGH, so A = (0,−16).",
  "Let E = (x,0); then H = (x,17) and G = (x+184,17).",
  "The circle through A, D, H, G has its centre on y = −8 (chord AD) and on x = x + 92 (chord HG).",
  "Equal distances to D and H: (x+92)² + 64 = 92² + 25², so (x+92)² = 9025 and x = 3.",
  "Then CE = 107 − 3 = 104.")
w(I + "6", "294",
  "A path of 8 R-steps and 8 U-steps that turns exactly 4 times is made of 5 straight runs.",
  "Starting with R the runs are R,U,R,U,R: split 8 R-steps into 3 positive parts (C(7,2) = 21) and 8 U-steps into 2 parts (C(7,1) = 7).",
  "That gives 21 · 7 = 147 paths; starting with U gives another 147 by symmetry.",
  "Total 294.")
w(I + "7", "540",
  "Write z = 4(cos θ + i sin θ), so 1/z = (cos θ − i sin θ)/4.",
  "The real part becomes 4(75 cos θ − 117 sin θ) + (24 cos θ + 36 sin θ) = 324 cos θ − 432 sin θ.",
  "An expression a cos θ + b sin θ has largest value √(a² + b²).",
  "√(324² + 432²) = 108·√(9 + 16) = 540.")
w(I + "8", "197",
  "Let k = cot(B/2) + cot(C/2) and let ρ be the inradius, so BC = ρ·k.",
  "A chain of n circles of radius r along BC, first touching AB and last touching AC, has length r·k + 2r(n − 1) = BC.",
  "Eight circles of radius 34: 34k + 476 = ρk. 2024 circles of radius 1: k + 4046 = ρk.",
  "Subtract: 33k = 3570, so k = 1190/11, and ρ = 1 + 4046/k = 1 + 37.4 = 192/5.",
  "So m + n = 192 + 5 = 197.")
w(I + "9", "480",
  "The diagonals of a rhombus are perpendicular and here meet at the origin, so the vertices sit at distance r₁ along some direction θ and r₂ along θ + 90°.",
  "A point at distance r in direction θ is on the hyperbola when 1/r² = cos²θ/20 − sin²θ/24.",
  "Adding the two perpendicular directions: 1/r₁² + 1/r₂² = 1/20 − 1/24 = 1/120.",
  "Since 1/r₁² > 0, 1/r₂² < 1/120, so r₂² > 120 and BD² = 4r₂² > 480, getting as close to 480 as we like.",
  "The greatest number below every BD² is 480.")
w(I + "10", "113",
  "The tangents at B and C meet at D, so AD is the symmedian from A. Let it meet BC at K.",
  "A symmedian splits BC in the ratio AB² : AC² = 25 : 100, so BK = 9/5 and KC = 36/5.",
  "The median from A has length √((2·100 + 2·25 − 81)/4) = 13/2, and the symmedian to BC is AK = 2·AB·AC·m/(AB² + AC²) = 650/125 = 26/5.",
  "Power of K: AK·KP = BK·KC = 324/25, so KP = 162/65.",
  "AP = 26/5 + 162/65 = 500/65 = 100/13, and m + n = 113.")
w(I + "11", "371",
  "We need a rotation that moves every blue vertex onto a vertex that was red, i.e. the blue set B and its rotation do not overlap.",
  "With 5 or more blue vertices this is impossible (B and its image would need 10+ places).",
  "Count good colourings by number of blue vertices: 1 (none), 8 (one), 28 (two), 56 (three), and 22 sets of four.",
  "For four blue vertices the rotation must send B exactly onto the red set; checking the 70 sets leaves 22.",
  "Probability 115/256, so m + n = 371.")
w(I + "12", "385",
  "Both f and g fold the line, so 4g(f(·)) takes values in [0,1]; both curves stay inside the unit square.",
  "y = 4g(f(sin 2πx)) runs between 0 and 1 many times as x goes from 0 to 1 (the sine passes the fold points 0, ±1/4, ±1/2 repeatedly), and x = 4g(f(cos 3πy)) does the same in y, faster.",
  "Count crossings piece by piece: each monotone piece of one curve meets each monotone piece of the other, with care at the corner points where both reach 1.",
  "The careful count, confirmed by a fine numerical scan of x − 4g(f(cos(3π·y(x)))), is 385.")
w(I + "13", "110",
  "If p² divides n⁴ + 1 then n⁴ ≡ −1 and n⁸ ≡ 1 (mod p), so n has order 8 and 8 divides p − 1.",
  "The smallest prime ≡ 1 (mod 8) is 17, and solutions mod 17 lift to mod 289 (Hensel), so p = 17.",
  "The fourth roots of −1 mod 17 are 2, 8, 9, 15; lift each to mod 289 and take the smallest positive result.",
  "The smallest m with 289 | m⁴ + 1 is 110.")
w(I + "14", "104",
  "Opposite edges are equal, so the tetrahedron fits inside a box with face diagonals √41, √80, √89.",
  "Box sides: a² + b² = 41, a² + c² = 80, b² + c² = 89 give a = 4, b = 5, c = 8; the tetrahedron's volume is abc/3 = 160/3.",
  "All four faces are congruent with sides √41, √80, √89; 16·Area² = 4·41·80 − (41 + 80 − 89)² = 12096, so each face has area 6√21.",
  "The equal distance is the inradius r = 3V / (total area) = 160 / (24√21) = 20√21/63.",
  "So m + n + p = 20 + 21 + 63 = 104.")
w(I + "15", "721",
  "A box with sides a, b, c fits in a sphere of radius r exactly when r² ≥ (a² + b² + c²)/4.",
  "We know ab + bc + ca = 27 and abc = 23, so we must make a + b + c as large as possible.",
  "At the extreme two sides are equal: a = b gives a³ − 27a + 46 = 0, i.e. (a − 2)(a² + 2a − 23) = 0.",
  "a = 2, c = 23/4 gives sum 39/4; the other root gives a smaller sum. So the largest a² + b² + c² = (39/4)² − 54 = 657/16.",
  "r² = 657/64, so p + q = 721.")

J = "OFF-AIMEII-2024-Q"

w(J + "1", "73",
  "Everyone owns candy hearts, so 'exactly two things' means candy plus one other item, and 'exactly three' means candy plus two others.",
  "Let x be the number who own all four. Count item-ownerships of the three other items: 437·1 + 234·2 + 3x.",
  "That count must equal 195 + 367 + 562 = 1124, so 905 + 3x = 1124.",
  "x = 73.")
w(J + "2", "236",
  "The mode 9 must appear at least twice, and the median is not in the list, so the list has an even number of terms.",
  "Two terms are too few (9, 9 has median 9). Try four terms a < b < 9 = 9 with a + b = 12.",
  "The median (b + 9)/2 must be a whole number not in the list, so b is odd: b = 7, a = 5 gives median 8, which works (b = 11 is too big).",
  "Six or more terms cannot reach a sum of 30 under these rules, so the list is 5, 7, 9, 9 and the sum of squares is 25 + 49 + 81 + 81 = 236.")
w(J + "3", "45",
  "Call the top row a b c and the bottom row d e f. The two row numbers add to 999, and with no carries this forces a + d = b + e = c + f = 9.",
  "The column numbers 10a + d, 10b + e, 10c + f add to 99, so 10(a + b + c) + (d + e + f) = 99.",
  "Since d + e + f = 27 − (a + b + c), this gives 9(a + b + c) = 72, so a + b + c = 8.",
  "Choose the top row as three digits summing to 8: C(10,2) = 45 ways, and the bottom row is then fixed.")
w(J + "4", "33",
  "Let a = log₂x, b = log₂y, c = log₂z. The equations become a − b − c = 1/2, b − a − c = 1/3, c − a − b = 1/4.",
  "Adding pairs: −2c = 5/6, −2b = 3/4, −2a = 7/12, so a = −7/24, b = −3/8, c = −5/12.",
  "Then log₂(x⁴y³z²) = 4a + 3b + 2c = −7/6 − 9/8 − 5/6 = −25/8.",
  "The absolute value is 25/8, so m + n = 33.")
w(J + "5", "80",
  "Extending AB, CD, EF gives a big triangle; the three corners cut off outside the hexagon are small triangles similar to it, each with one side equal to the hexagon's side s.",
  "Because opposite sides are parallel, each side of the big triangle is made of pieces whose proportions add up: s/200 + s/240 + s/300 = 1.",
  "So s·(6 + 5 + 4)/1200 = 1, giving s = 80.")
w(J + "6", "55",
  "For each a in A, the sets B with largest element a are a together with any subset of {1, …, a − 1}: that is 2^(a−1) sets.",
  "So the total is the sum of 2^(a−1) over a in A, which must equal 2024.",
  "In binary 2024 = 11111101000, i.e. 2^10 + 2^9 + 2^8 + 2^7 + 2^6 + 2^5 + 2^3.",
  "So A = {11, 10, 9, 8, 7, 6, 4} and its sum is 55.")
w(J + "7", "699",
  "Write N = 1000a + 100b + 10c + d. Changing a digit to 1 changes N by (1 − digit) times 1000, 100, 10 or 1, and each result must be 0 mod 7.",
  "So 1000(a − 1), 100(b − 1), 10(c − 1) and (d − 1) are all congruent to N mod 7, which ties each digit to the others.",
  "Search from 9999 downward, or solve the congruences digit by digit: the largest solution is N = 5694 (check 1694, 5194, 5614, 5691 are all multiples of 7).",
  "Q = 5 and R = 694, so Q + R = 699.")
w(J + "8", "127",
  "The torus is made by a circle of radius 3 whose centre runs around a circle of radius 6. The sphere has radius 11.",
  "Inside tangency: the sphere's centre is 11 − 3 = 8 from the tube's centre circle, and the touching points lie on the line from the sphere's centre through it, at distance 11.",
  "By similar triangles r_i = 6 · 11/8 = 33/4. Outside tangency uses distance 11 + 3 = 14, so r_o = 6 · 11/14 = 33/7.",
  "r_i − r_o = 33/4 − 33/7 = 99/28, so m + n = 127.")
w(J + "9", "902",
  "Each nonempty row has one colour and each nonempty column has one colour; a chip can sit only where its row colour equals its column colour.",
  "Maximality means no row or column is left empty (otherwise a chip could be added there), so every row and every column gets a colour, and a cell is filled exactly when they match.",
  "If rows use both colours, columns must too (each column needs a matching row), giving (2⁵ − 2)² = 900 grids.",
  "Add the two grids that are completely white or completely black: 900 + 2 = 902.")
w(J + "10", "468",
  "Euler's formula gives OI² = R(R − 2r) = 13. Since IA ⊥ OI, triangle OIA is right-angled at I, so IA² = 169 − 13 = 156.",
  "IA = r / sin(A/2), so sin²(A/2) = 36/156 = 3/13.",
  "Use AB·AC·(s − a)/s = IA² together with r = (s − a)·tan(A/2) and the area formulas; equivalently compute B and C from r = 4R sin(A/2) sin(B/2) sin(C/2).",
  "Either route gives AB·AC = 468 (we checked it numerically with the law of sines, AB·AC = (2R sin B)(2R sin C)).")
w(J + "11", "601",
  "With a + b + c = 300, the sum a²b + a²c + … equals (a + b + c)(ab + bc + ca) − 3abc = 300(ab + bc + ca) − 3abc.",
  "Setting it to 6,000,000 and rearranging gives (a − 100)(b − 100)(c − 100) = 0.",
  "So at least one number is 100. If a = 100 then b + c = 200: 201 ordered pairs; the same for b and c.",
  "Inclusion–exclusion: 3·201 − 3·1 + 1 = 601 triples (the triple (100,100,100) is counted once).")
w(J + "12", "23",
  "The unit segments from (cos t, 0) to (0, sin t) sweep out the region under the astroid x^(2/3) + y^(2/3) = 1; each segment touches the astroid at (cos³t, sin³t).",
  "AB is the segment with t = 60°, and the only point of AB not covered by any other segment is where AB touches the astroid.",
  "So C = (cos³60°, sin³60°) = (1/8, 3√3/8).",
  "OC² = 1/64 + 27/64 = 7/16, so p + q = 23.")
w(J + "13", "321",
  "Each factor is (ω^k − 1)² + 1 = (ω^k − 1 − i)(ω^k − 1 + i).",
  "Since ∏(x − ω^k) = x¹³ − 1 over all 13th roots, ∏(ω^k − z) = 1 − z¹³ for any z.",
  "The product is (1 − (1+i)¹³)(1 − (1−i)¹³). Now (1+i)¹³ = −64 − 64i and (1−i)¹³ = −64 + 64i.",
  "(65 + 64i)(65 − 64i) = 65² + 64² = 8321, so the remainder mod 1000 is 321.")
w(J + "14", "211",
  "A two-digit base-b number n = xb + y is b-eautiful when x + y = √n. Put s = x + y, so s² = xb + y and s² − s = x(b − 1).",
  "So b − 1 must divide s(s − 1), with s between 2 and 2b − 2 and the digits valid; the count depends on how many such s work.",
  "For s(s − 1) ≡ 0 mod (b − 1), the number of solutions grows with the number of prime factors of b − 1: each way of splitting b − 1 into coprime parts gives one s.",
  "We need more than ten, so b − 1 needs at least four distinct prime factors: the smallest is 210 = 2·3·5·7, giving b = 211 (checked by direct count).")
w(J + "15", "315",
  "Every side or diagonal points in one of 12 directions (multiples of 15°). A rectangle uses two perpendicular directions, so there are 6 perpendicular pairs.",
  "Three pairs are parallel to the sides: each direction has 6 chord lines. The other three pairs have 5 chord lines per direction.",
  "Pick two lines from each direction; the rectangle counts when all four corners lie inside (or on) the dodecagon.",
  "Counting the allowed choices gives 54 rectangles for each side-parallel pair and 51 for each other pair: 3·54 + 3·51 = 315.")
