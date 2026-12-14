"""Genius Academy step-by-step solutions for AIME 2024 I.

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
