"""AMC 12 2000: our own restatements and student-friendly solutions.

24 of 25 problems (problem 22 needs the official graph and stays as a link).
Answers match the official key; counting answers were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12-2000-Q"

q(A + "1", "I, M and O are three different positive whole numbers whose product is 2001. How large can I + M + O be?",
  "(E) 671",
  "To make a sum big with a fixed product, make one number as large as possible and the others as small as possible.",
  ["Factor 2001: it is 3 × 23 × 29, all primes.",
   "The numbers must be different, so the smallest choice for two of them is 1 and 3, which forces the third to be 2001 ÷ 3 = 667.",
   "The sum is 1 + 3 + 667 = 671."],
  "1 × 3 × 667 = 2001, and the three numbers are different, as required.",
  "Using only the prime factors 3, 23, 29 gives 55. Remember that 1 is allowed.",
  ["23", "55", "99", "111", "671"])

q(A + "2", "Which power is equal to 2000 times 2000²⁰⁰⁰?", "(A) 2000²⁰⁰¹",
  "Multiplying by the base once more raises the exponent by one.",
  ["2000 is 2000¹.", "Same base, so add the exponents: 1 + 2000 = 2001."],
  "With a small base: 2 × 2³ = 16 = 2⁴.",
  "Multiplying the base (4000²⁰⁰⁰) or the exponents (2000⁴⁰⁰⁰) are the two usual slips.",
  ["2000²⁰⁰¹", "4000²⁰⁰⁰", "2000⁴⁰⁰⁰", "4,000,000²⁰⁰⁰", "2000^4,000,000"])

q(A + "3", "Each day Jenny eats 20% of the jellybeans in her jar at the start of the day. After two days 32 are left. How many were there at first?",
  "(B) 50",
  "Eating 20% leaves 80%, so each day multiplies the amount by 0.8.",
  ["After two days the jar holds 0.8 × 0.8 = 0.64 of the start.", "0.64 × start = 32, so start = 32 ÷ 0.64 = 50."],
  "Day 1: 50 → 40. Day 2: 40 → 32.",
  "Taking 40% off once (2 × 20%) gives 53.3, which is not even a choice. The second day's 20% is of a smaller amount.",
  ["40", "50", "55", "60", "75"])

q(A + "4", "In the Fibonacci numbers 1, 1, 2, 3, 5, 8, 13, …, which of the ten digits is the last one to show up as a units digit?",
  "(C) 6",
  "Only units digits matter, so add the units digits and keep the units digit of the sum.",
  ["The units digits run 1, 1, 2, 3, 5, 8, 3, 1, 4, 5, 9, 4, 3, 7, 0, 7, 7, 4, 1, 5, 6, …",
   "New digits appear in the order 1, 2, 3, 5, 8, 4, 9, 7, 0, 6.",
   "6 is the last new one."],
  "Counted in order, 6 first appears at the 21st term (10946).",
  "Stopping too early and guessing 0 or 9. Keep listing until all ten digits are seen.",
  ["0", "4", "6", "7", "9"])

q(A + "5", "If |x − 2| = p and x is less than 2, what is x − p?", "(C) 2 − 2p",
  "When x < 2, the inside x − 2 is negative, so the absolute value flips its sign.",
  ["|x − 2| = 2 − x = p, so x = 2 − p.", "x − p = 2 − p − p = 2 − 2p."],
  "Try x = 1: p = 1, and x − p = 0 = 2 − 2 · 1.",
  "Dropping the bars as if x − 2 were positive gives x = 2 + p, which breaks x < 2.",
  ["−2", "2", "2 − 2p", "2p − 2", "|2p − 2|"])

q(A + "6", "Two different primes between 4 and 18 are picked. Their sum is subtracted from their product. Which result is possible?",
  "(C) 119",
  "pq − p − q is one less than (p − 1)(q − 1), which is easy to test.",
  ["The primes are 5, 7, 11, 13, 17, so p − 1 and q − 1 come from 4, 6, 10, 12, 16.",
   "We need (p − 1)(q − 1) = result + 1. Of 23, 61, 120, 195, 232, only 120 = 10 × 12 is a product of two different numbers from the list.",
   "So p = 11, q = 13 and the result is 119."],
  "11 × 13 − (11 + 13) = 143 − 24 = 119.",
  "Trying every pair by hand is slow; the factoring trick turns it into one multiplication table.",
  ["22", "60", "119", "194", "231"])

q(A + "7", "For how many positive integers b is log base b of 729 a positive whole number?", "(E) 4",
  "log_b 729 = k means bᵏ = 729, so b is a whole-number root of 729.",
  ["729 = 3⁶.", "bᵏ = 3⁶ has whole-number solutions when k divides 6: k = 1, 2, 3, 6.",
   "Those give b = 729, 27, 9, 3."],
  "27² = 729 and 9³ = 729.",
  "Forgetting b = 729 itself (k = 1) and answering 3.",
  ["0", "1", "2", "3", "4"])

q(A + "8", "A pattern of unit squares has 1, 5, 13 and 25 squares in figures 0, 1, 2 and 3. Continuing the pattern, how many squares are in figure 100?",
  "(C) 20201",
  "Look at how much each figure adds: 4, 8, 12, … The gaps grow by 4, so the count is a quadratic.",
  ["Figure n adds 4n squares to figure n − 1.",
   "So figure n has 1 + 4(1 + 2 + ⋯ + n) = 1 + 2n(n + 1) = 2n² + 2n + 1.",
   "For n = 100: 20000 + 200 + 1 = 20201."],
  "The formula gives 1, 5, 13, 25 for n = 0, 1, 2, 3.",
  "Assuming the count grows by a fixed amount each time (a straight line) gives about 400.",
  ["10401", "19801", "20201", "39801", "40801"])

q(A + "9", "Five test scores, 71, 76, 80, 82 and 91, were typed in some order, and the running average was a whole number after every entry. Which score was typed last?",
  "(C) 80",
  "Work backwards: the last score must leave a first four that is divisible by 4, then the first three by 3, and so on.",
  ["The total is 400. The first four must add to a multiple of 4, so the last score is a multiple of 4: 76 or 80.",
   "If 76 is last, the other four add to 324, and we need one of 71, 80, 82, 91 removed to leave a multiple of 3: 324 − x divisible by 3 needs x divisible by 3, and none is.",
   "With 80 last, the first four add to 320. Removing 71 leaves 249 = 3 × 83, and then 76 and 82 or 82 and 76 work for the first two (sum 158, even).",
   "So 80 is last."],
  "Order 76, 82, 91, 71, 80 gives averages 76, 79, 83, 80, 80.",
  "Checking only the final average (400 ÷ 5) tells you nothing about the order.",
  ["71", "76", "80", "82", "91"])

q(A + "10", "The point (1, 2, 3) is reflected in the xy-plane, then turned half a turn about the x-axis, then moved 5 units in the positive y direction. Where does it end?",
  "(E) (1, 3, 3)",
  "Track each move as a sign change or a shift of the coordinates.",
  ["Reflecting in the xy-plane flips z: (1, 2, −3).",
   "A half turn about the x-axis flips y and z: (1, −2, 3).",
   "Adding 5 to y: (1, 3, 3)."],
  "x never changes, since every move keeps the x-axis fixed. Only A and E keep x = 1.",
  "A half turn about an axis changes the other two coordinates, not the one on the axis.",
  ["(1, 7, −3)", "(−1, 7, −3)", "(−1, −2, 8)", "(−1, 3, 3)", "(1, 3, 3)"])

q(A + "11", "Non-zero real numbers a and b satisfy ab = a − b. What can a/b + b/a − ab equal?", "(E) 2",
  "Put everything over ab and replace ab by a − b where it helps.",
  ["a/b + b/a = (a² + b²)/(ab).", "a² + b² = (a − b)² + 2ab = (ab)² + 2ab, using a − b = ab.",
   "So a/b + b/a = ab + 2, and subtracting ab leaves 2."],
  "a = 1, b = 1/2: ab = 1/2 = a − b, and 2 + 1/2 − 1/2 = 2.",
  "Trying to solve for a and b separately; the expression is the same for every valid pair.",
  ["−2", "−1/2", "1/3", "1/2", "2"])

q(A + "12", "A, M and C are non-negative whole numbers with A + M + C = 12. How large can AMC + AM + MC + CA be?",
  "(E) 112",
  "Adding 1 turns the expression into a product: (A + 1)(M + 1)(C + 1) = AMC + AM + MC + CA + A + M + C + 1.",
  ["So the expression is (A + 1)(M + 1)(C + 1) − 13.",
   "The three factors add to 15, and a product with a fixed sum is largest when they are equal: 5 × 5 × 5 = 125.",
   "The maximum is 125 − 13 = 112, at A = M = C = 4."],
  "4 · 4 · 4 + 3 · 16 = 64 + 48 = 112.",
  "Maximising only AMC and forgetting the pair terms gives 64.",
  ["62", "72", "92", "102", "112"])

q(A + "13", "Every member of a family drank an 8-ounce cup of coffee mixed with milk, each cup with some of both. One member drank a quarter of all the milk and a sixth of all the coffee. How many people are in the family?",
  "(C) 5",
  "Her share of the total drink must lie strictly between her share of coffee (1/6) and her share of milk (1/4).",
  ["Let the family use M ounces of milk and C of coffee, with M + C = 8n for n people.",
   "She drank M/4 + C/6 = 8 = (M + C)/n.",
   "Since 1/6 < 1/n < 1/4 (both drinks are present), n is strictly between 4 and 6, so n = 5."],
  "With 16 ounces of milk and 24 of coffee in all (40 = 5 × 8), she drinks 4 + 4 = 8 ounces.",
  "Adding 1/4 and 1/6 or picking 4 or 6; the answer sits strictly between them.",
  ["3", "4", "5", "6", "7"])

q(A + "14", "The list 10, 2, 5, 2, 4, 2, x has a mean, a median and a mode which, put in increasing order, form an arithmetic progression that is not constant. Find the sum of all possible x.",
  "(E) 20",
  "The mode is 2 whatever x is. The median depends on where x falls, so split into cases.",
  ["Mean = (25 + x)/7. If x ≤ 2 the median is 2, equal to the mode, so the progression would need a repeated term: impossible.",
   "If 2 < x < 4 the median is x, and 2, x, mean must be in order with x in the middle: 2x = 2 + (25 + x)/7, so x = 3.",
   "If x ≥ 4 the median is 4, and 2, 4, mean gives mean = 6, so x = 17.",
   "Sum: 3 + 17 = 20."],
  "x = 17: mean 42/7 = 6, median 4, mode 2: 2, 4, 6. x = 3: mean 4, median 3, mode 2.",
  "Missing the case where x itself becomes the median.",
  ["3", "6", "9", "17", "20"])

q(A + "15", "A function satisfies f(x/3) = x² + x + 1. Find the sum of all z with f(3z) = 7.", "(B) −1/9",
  "f(3z) is f(x/3) with x/3 = 3z, that is x = 9z.",
  ["f(3z) = (9z)² + 9z + 1 = 81z² + 9z + 1.", "Set it equal to 7: 81z² + 9z − 6 = 0.",
   "The sum of the roots is −9/81 = −1/9."],
  "The discriminant 81 + 4 · 81 · 6 is positive, so both roots are real.",
  "Using x = 3z instead of x = 9z.",
  ["−1/3", "−1/9", "0", "5/9", "5/3"])

q(A + "16", "A board with 13 rows and 17 columns is numbered row by row (1 to 17 across the top row, 18 to 34 in the next, …) and also column by column (1 to 13 down the first column, 14 to 26 down the next, …). Find the sum of the numbers in the squares that get the same number both ways.",
  "(D) 555",
  "Write both numbers for the square in row r, column c and set them equal.",
  ["Row by row: 17(r − 1) + c. Column by column: 13(c − 1) + r.",
   "Equal when 16r = 12c + 4, that is 4r = 3c + 1.",
   "Solutions in range: (r, c) = (1, 1), (4, 5), (7, 9), (10, 13), (13, 17).",
   "Their numbers are 1, 56, 111, 166, 221, which add to 555."],
  "The numbers go up by 55 each time, so the sum is 5 × 111 = 555.",
  "Stopping at (10, 13) and missing the corner square (13, 17).",
  ["222", "333", "444", "555", "666"])

q(A + "17", "A circle with centre O and radius 1 passes through A. Segment AB touches the circle at A, and angle AOB = θ. C is on OA and BC bisects angle ABO. Find OC.",
  "(D) 1/(1 + sin θ)",
  "Triangle OAB has a right angle at A, and the angle bisector theorem splits OA in the ratio of the sides next to it.",
  ["OA = 1, AB = tan θ, OB = sec θ.",
   "The bisector from B gives OC : CA = OB : AB = sec θ : tan θ = 1 : sin θ.",
   "So OC = 1/(1 + sin θ) of OA."],
  "As θ → 0 the bisector meets OA near its far end: OC → 1, which matches.",
  "Putting the sides in the wrong order in the bisector ratio gives sin θ/(1 + sin θ).",
  ["sec²θ − tan θ", "1/2", "cos²θ/(1 + sin θ)", "1/(1 + sin θ)", "sin θ/cos²θ"])

q(A + "18", "In year N the 300th day is a Tuesday, and in year N + 1 the 200th day is also a Tuesday. On what day of the week was the 100th day of year N − 1?",
  "(A) Thursday",
  "Count days between dates and reduce mod 7. The gap tells us whether year N is a leap year.",
  ["From day 300 of N to day 200 of N + 1 is (length of N) − 100 days, a multiple of 7. 266 is, 265 is not, so N has 366 days.",
   "Then N − 1 is not a leap year (leap years are 4 apart), so it has 365 days.",
   "From day 100 of N − 1 to day 300 of N is 365 − 100 + 300 = 565 days = 80 weeks + 5 days.",
   "Going back 5 days from Tuesday gives Thursday."],
  "Thursday + 5 days = Tuesday.",
  "Assuming every year has 365 days.",
  ["Thursday", "Friday", "Saturday", "Sunday", "Monday"])

q(A + "19", "Triangle ABC has sides AB = 13, BC = 14, AC = 15. D is the midpoint of BC and E is where the bisector of angle A meets BC. Which is closest to the area of triangle ADE?",
  "(C) 3",
  "ADE has the same height from A as the whole triangle, so only the length DE matters.",
  ["The 13–14–15 triangle has area 84 and height 12 onto BC.",
   "BD = 7. The bisector splits BC in the ratio 13 : 15, so BE = 14 · 13/28 = 6.5.",
   "DE = 0.5, and area = (1/2)(0.5)(12) = 3."],
  "Heron: s = 21, area = √(21 · 8 · 7 · 6) = 84.",
  "Swapping the ratio and taking BE = 7.5.",
  ["2", "2.5", "3", "3.5", "4"])

q(A + "20", "Positive numbers x, y, z satisfy x + 1/y = 4, y + 1/z = 1 and z + 1/x = 7/3. Find xyz.", "(B) 1",
  "Multiply the three equations; the product contains xyz, 1/(xyz) and the sum of the three equations.",
  ["(x + 1/y)(y + 1/z)(z + 1/x) = xyz + 1/(xyz) + (x + 1/y) + (y + 1/z) + (z + 1/x).",
   "Left side: 4 · 1 · 7/3 = 28/3. The three brackets add to 4 + 1 + 7/3 = 22/3.",
   "So t + 1/t = 2 with t = xyz, which forces t = 1."],
  "x = 3/2, y = 2/5, z = 5/3 satisfy all three, and their product is 1.",
  "Expanding the product but forgetting the middle terms.",
  ["2/3", "1", "4/3", "2", "7/3"])

q(A + "21", "Lines through a point on the hypotenuse of a right triangle, parallel to the legs, cut it into a square and two smaller right triangles. One small triangle has m times the area of the square. What is the other one's area divided by the square's?",
  "(D) 1/(4m)",
  "The two small triangles are similar, and the square's side is a leg of each.",
  ["Let the square have side 1. One triangle has legs 1 and a with area a/2 = m, so a = 2m.",
   "The other has legs b and 1. Similarity gives a/1 = 1/b, so b = 1/(2m).",
   "Its area is b/2 = 1/(4m)."],
  "m = 1/2 gives a = 1 and b = 1: both triangles equal, both 1/2. The formula gives 1/2.",
  "Assuming the triangles are congruent and answering m.",
  ["1/(2m + 1)", "m", "1 − m", "1/(4m)", "1/(8m²)"])

q(A + "23", "A lottery ticket is six different numbers from 1 to 46. A player picks six whose base-10 logarithms add to a whole number, and the winning six have the same property. What is the chance the player wins?",
  "(B) 1/4",
  "The logs add to a whole number exactly when the product is a power of 10, so only numbers built from 2s and 5s can appear.",
  ["Such numbers up to 46: 1, 2, 4, 5, 8, 10, 16, 20, 25, 32, 40.",
   "The product needs as many factors 2 as 5. Only 5, 10, 20, 25, 40 contain a 5, and the 5s are scarce, so these must be used carefully.",
   "Listing the balanced sets gives exactly four: {1, 2, 4, 5, 10, 25}, {1, 2, 5, 10, 25, 40}, {1, 4, 5, 10, 20, 25}, {1, 5, 10, 20, 25, 40}.",
   "The winning ticket is one of these four, so the chance is 1/4."],
  "Each set's product is 10⁶ or 10⁷; for example 1 · 2 · 4 · 5 · 10 · 25 = 10000.",
  "Counting all six-number sets from the eleven candidates instead of only the balanced ones.",
  ["1/5", "1/4", "1/3", "1/2", "1"])

q(A + "24", "Arc AC has centre B and arc BC has centre A, both with radius AB. A circle touches both arcs and segment AB. Arc BC has length 12. Find the circumference of the circle.",
  "(D) 27",
  "ABC is equilateral, so each arc spans 60°; the small circle sits above the midpoint of AB.",
  ["Arc BC = r · π/3 = 12, so r = AB = 36/π.",
   "Let the circle have radius ρ and centre above the midpoint of AB at height ρ. It touches the arc centred at A from inside, so its centre is r − ρ from A.",
   "(r/2)² + ρ² = (r − ρ)² gives r²/4 = r² − 2rρ, so ρ = 3r/8.",
   "Circumference 2πρ = 2π · 3 · 36/(8π) = 27."],
  "ρ = 3r/8 is less than r/2, so the circle fits under the arcs.",
  "Taking the arc as a quarter circle (90°) instead of 60°.",
  ["24", "25", "26", "27", "28"])

q(A + "25", "Eight equilateral triangles of eight different colours form a regular octahedron. How many different-looking octahedra can be made (turning one to match another counts as the same)?",
  "(E) 1680",
  "Count all colourings of the faces, then divide by the number of ways to turn the solid, since every colouring looks the same in that many positions.",
  ["Fixed in place, there are 8! = 40320 ways to colour the faces.",
   "An octahedron has 24 rotations, and with eight different colours no rotation except the identity leaves a colouring unchanged.",
   "So there are 40320 ÷ 24 = 1680 different octahedra."],
  "Fix one colour on the top face (8 → 1 face choice) and turn it three ways: 7!/3 = 1680.",
  "Dividing by 48, which counts reflections that you cannot do with a real solid.",
  ["210", "560", "840", "1260", "1680"])
