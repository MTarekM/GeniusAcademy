"""AIME 2024 and 2025 problems restated by Genius Academy in its own words.

The mathematics is the same as the official problem; the wording is ours, so a student can work
on our page. The official wording stays one click away through each record's canonical link.
"""

P = {}
A5, B5, A4, B4 = "OFF-AIMEI-2025-Q", "OFF-AIMEII-2025-Q", "OFF-AIMEI-2024-Q", "OFF-AIMEII-2024-Q"


def p(rid, text):
    P[rid] = text


# AIME 2025 I
p(A5 + "1", "For which integer bases b > 9 does the base-b number 17 divide the base-b number 97? Give the sum of all such b.")
p(A5 + "2", "In triangle ABC, D and E are on side AB with AD = 4, DE = 16, EB = 8, and F and G are on side AC with AF = 13, FG = 52, GC = 26 (in the order A, D, E, B and A, F, G, C). M is the mirror image of D in F, and N is the mirror image of G in E. Quadrilateral DEGF has area 288. Find the area of the seven-sided figure AFNBCEM.")
p(A5 + "3", "Nine players each pick one ice-cream flavour: chocolate, vanilla or strawberry. Every flavour is picked at least once, and more players pick chocolate than vanilla, and more pick vanilla than strawberry. If N is the number of ways to assign flavours to the (distinct) players, find N mod 1000.")
p(A5 + "4", "Count the ordered pairs of integers (x, y) with −100 ≤ x, y ≤ 100 that satisfy 12x² − xy − 6y² = 0.")
p(A5 + "5", "Among the 8! = 40320 eight-digit numbers that use each digit 1 to 8 exactly once, let N be how many are multiples of 22. Find N − 2025.")
p(A5 + "6", "An isosceles trapezoid has a circle of radius 3 touching all four sides, and the trapezoid's area is 72. Its parallel sides have different lengths r and s. Find r² + s².")
p(A5 + "7", "The letters A to L are split at random into six pairs. Each pair is written as a two-letter word in alphabetical order, and the six words are then sorted alphabetically. The chance that the last word contains G is m/n in lowest terms. Find m + n.")
p(A5 + "8", "For a real number k, the complex equations |25 + 20i − z| = 5 and |z − 4 − k| = |z − 3i − k| have exactly one common solution z. The sum of all such k is m/n in lowest terms. Find m + n.")
p(A5 + "9", "Turn the parabola y = x² − 4 by 60° anticlockwise about the origin. The original and the turned parabola meet at exactly one point in the fourth quadrant, whose y-coordinate is (a − √b)/c with a, b, c positive integers and a, c coprime. Find a + b + c.")
p(A5 + "10", "Fill a 3 × 9 grid with the numbers 1 to 9 so that every row uses all nine numbers and each of the three 3 × 3 blocks (columns 1–3, 4–6, 7–9) also uses all nine, like the top band of a Sudoku. The number of such grids is p^a·q^b·r^c·s^d for distinct primes p, q, r, s and positive integers a, b, c, d. Find p·a + q·b + r·c + s·d.")
p(A5 + "11", "f is periodic with period 4, with f(x) = x for −1 ≤ x < 1 and f(x) = 2 − x for 1 ≤ x < 3 (a zigzag between −1 and 1). The parabola x = 34y² meets the graph of f at finitely many points. The sum of their y-coordinates is (a + b√c)/d with a, b, d sharing no common factor and c squarefree. Find a + b + c + d.")
p(A5 + "12", "In the plane x + y + z = 75, the points satisfying x − yz < y − zx < z − xy form three separate convex regions, and only one of them is bounded. Its area is a√b with b squarefree. Find a + b.")
p(A5 + "13", "A disc is cut into quarters by two perpendicular diameters. Then 25 more chords are drawn, each joining two random points on the edge that lie in different quarters. Find the expected number of pieces the disc is cut into by all 27 segments.")
p(A5 + "14", "Pentagon ABCDE is convex with AB = 14, BC = 7, CD = 24, DE = 13, EA = 26 and angles B and E both 60°. For a point X, let f(X) = AX + BX + CX + DX + EX. The smallest value of f is m + n√p with p squarefree. Find m + n + p.")
p(A5 + "15", "Let N count the ordered triples of positive integers (a, b, c), each at most 3⁶, for which a³ + b³ + c³ is a multiple of 3⁷. Find N mod 1000.")
# AIME 2025 II
p(B5 + "1", "Points A, B, C, D, E, F lie on a line in that order, and G is off the line. AC = 26, BD = 22, CE = 31, DF = 33, AF = 73, CG = 40 and DG = 30. Find the area of triangle BGE.")
p(B5 + "2", "Add up all positive integers n for which n + 2 divides 3(n + 3)(n² + 9).")
p(B5 + "3", "A 2 × 2 block of unit squares is drawn with 12 unit edges. Colour each edge red or blue so that every one of the four squares has exactly two red and two blue edges. How many colourings are there?")
p(B5 + "4", "Evaluate the product, for k from 4 to 63, of log_k(5^(k²−1)) / log_(k+1)(5^(k²−4)). It equals m/n in lowest terms. Find m + n.")
p(B5 + "5", "Triangle ABC has angles A = 84°, B = 60°, C = 36°. D, E, F are the midpoints of BC, CA, AB. The circle through D, E, F meets BD, AE, AF again at G, H, J. The points G, D, E, H, J, F cut this circle into six small arcs. Find arc DE + 2·arc HJ + 3·arc FG, in degrees.")
p(B5 + "6", "Circle ω₁ (centre A, radius 6) touches circle ω₂ (radius 15) from inside at B. On ω₂, BC is a diameter and D is chosen so that AD ⊥ BC. Rectangle EFGH sits inside ω₁ with its corners on ω₁, EF ⊥ BC, C nearer to side GH than to EF, and D nearer to side FG than to EH. Triangles DGF and CHG have equal areas. The rectangle's area is m/n in lowest terms. Find m + n.")
p(B5 + "7", "A is the set of positive divisors of 2025, and B is a random subset of A (all subsets equally likely). The chance that B is nonempty and the least common multiple of its elements is exactly 2025 is m/n in lowest terms. Find m + n.")
p(B5 + "8", "With coins of 1, 10 and 25 cents, the greedy method for N cents keeps taking the largest coin that does not overshoot. Say greedy works for N when no other set of coins worth N cents uses fewer coins. For how many N from 1 to 1000 does greedy work?")
p(B5 + "9", "On 0 < x < 2π, the function f(x) = sin(7π·sin 5x) is zero at n points, and at t of these the graph just touches the x-axis. Find n + t.")
p(B5 + "10", "Sixteen chairs stand in a row. Eight people sit down so that nobody has people on both sides. If N is the number of possible sets of 8 occupied chairs, find N mod 1000.")
p(B5 + "11", "S is the set of 24 vertices of a regular 24-gon. In how many ways can we draw 12 segments, all the same length, so that every vertex is the end of exactly one segment?")
p(B5 + "12", "A₁A₂…A₁₁ is a non-convex 11-gon. For each i from 2 to 10, triangle A_iA₁A_(i+1) has area 1 and cos(∠A_iA₁A_(i+1)) = 12/13. The perimeter is 20. Then A₁A₂ + A₁A₁₁ = (m√n − p)/q with n squarefree and m, p, q sharing no common factor. Find m + n + p + q.")
p(B5 + "13", "Start with x₁ = 25/11 and set x_(k+1) = (x_k + 1/x_k − 1)/3. Writing x₂₀₂₅ = m/n in lowest terms, find (m + n) mod 1000.")
p(B5 + "14", "Triangle ABC has a right angle at A and BC = 38. There are points K and L inside it with AK = AL = BK = CL = KL = 14. The area of quadrilateral BKLC is n√3. Find n.")
p(B5 + "15", "Let f(x) = (x − 18)(x − 72)(x − 98)(x − k)/x. There are exactly three positive values of k for which f has a minimum at exactly two real x. Find the sum of these three k.")
# AIME 2024 I
p(A4 + "1", "Aya walks 9 km and then stops at a café for t minutes. At s km/h the whole outing takes 4 hours; at s + 2 km/h it takes 2 hours 24 minutes (both including the café stop). How many minutes does the outing take at s + 1/2 km/h, café included?")
p(A4 + "2", "Real numbers x, y > 1 satisfy log_x(y^x) = log_y(x^(4y)) = 10. Find xy.")
p(A4 + "3", "Alice and Bob share a pile of n tokens, Alice first. On a turn a player removes 1 or 4 tokens, and whoever takes the last token wins. For how many n ≤ 2024 can Bob guarantee a win whatever Alice does?")
p(A4 + "4", "Jen picks 4 different numbers from {1, 2, …, 10}, and then 4 numbers are drawn at random from the same set. She wins a prize if at least two of her numbers are drawn, and the grand prize if all four are. Given that she won a prize, the chance she won the grand prize is m/n in lowest terms. Find m + n.")
p(A4 + "5", "Rectangles ABCD and EFGH have D, E, C, F on one line (in that order) and A, D, H, G on one circle. BC = 16, AB = 107, FG = 17, EF = 184. Find CE.")
p(A4 + "6", "Paths on an 8 × 8 grid go from the bottom-left corner to the top-right corner using 16 unit steps right or up. How many such paths change direction exactly four times?")
p(A4 + "7", "For complex z with |z| = 4, find the largest possible real part of (75 + 117i)z + (96 + 144i)/z.")
p(A4 + "8", "Eight circles of radius 34 sit in a row, each touching the next, with the first touching side AB and the last touching side AC of triangle ABC, all resting on BC. In the same way 2024 circles of radius 1 fit along BC. The inradius of ABC is m/n in lowest terms. Find m + n.")
p(A4 + "9", "A, B, C, D lie on the hyperbola x²/20 − y²/24 = 1 and form a rhombus ABCD whose diagonals meet at the origin. Find the largest number that is less than BD² for every such rhombus.")
p(A4 + "10", "Triangle ABC has AB = 5, BC = 9, AC = 10 and circumcircle ω. The tangents to ω at B and C meet at D, and line AD meets ω again at P. AP = m/n in lowest terms. Find m + n.")
p(A4 + "11", "Each vertex of a regular octagon is coloured red or blue at random with equal chance. The chance that the octagon can be turned so that every blue vertex lands where a red vertex was is m/n in lowest terms. Find m + n.")
p(A4 + "12", "Let f(x) = ||x| − 1/2| and g(x) = ||x| − 1/4|. Count the intersection points of the graphs y = 4g(f(sin 2πx)) and x = 4g(f(cos 3πy)).")
p(A4 + "13", "Let p be the smallest prime for which some positive n makes n⁴ + 1 divisible by p². Find the smallest positive m with m⁴ + 1 divisible by p².")
p(A4 + "14", "Tetrahedron ABCD has AB = CD = √41, AC = BD = √80, BC = AD = √89. A point inside is the same distance from all four faces; that distance is m√n/p with m, p coprime and n squarefree. Find m + n + p.")
p(A4 + "15", "Consider all rectangular boxes with surface area 54 and volume 23, and let r be the radius of the smallest sphere that can hold every one of them. r² = p/q in lowest terms. Find p + q.")
# AIME 2024 II
p(B4 + "1", "A town has 900 people. 195 own a diamond ring, 367 own golf clubs, 562 own a garden spade, and everyone owns a bag of candy hearts. 437 people own exactly two of these four things and 234 own exactly three. How many own all four?")
p(B4 + "2", "A list of positive integers adds up to 30, its only mode is 9, and its median is a positive integer that is not in the list. Find the sum of the squares of the list's numbers.")
p(B4 + "3", "Put a digit in each cell of a 2 × 3 grid so that the two three-digit numbers read across the rows add to 999 and the three two-digit numbers read down the columns add to 99. How many ways are there?")
p(B4 + "4", "Positive reals x, y, z satisfy log₂(x/(yz)) = 1/2, log₂(y/(xz)) = 1/3 and log₂(z/(xy)) = 1/4. Then |log₂(x⁴y³z²)| = m/n in lowest terms. Find m + n.")
p(B4 + "5", "ABCDEF is a convex hexagon with all sides equal and each pair of opposite sides parallel. The lines AB, CD and EF form a triangle with sides 200, 240 and 300. Find the hexagon's side length.")
p(B4 + "6", "Alice picks a set A of positive integers. Bob lists every finite nonempty set B of positive integers whose largest element is in A, and his list has 2024 sets. Find the sum of the elements of A.")
p(B4 + "7", "N is the largest four-digit number such that replacing any one of its digits by 1 always gives a multiple of 7. Divide N by 1000 to get quotient Q and remainder R. Find Q + R.")
p(B4 + "8", "A torus is made by spinning a circle of radius 3 about a line in its plane at distance 6 from its centre. A sphere has radius 11. When the torus rests inside the sphere it touches along a circle of radius r_i, and when it rests outside it touches along a circle of radius r_o. r_i − r_o = m/n in lowest terms. Find m + n.")
p(B4 + "9", "There are 25 identical white chips and 25 identical black chips. Place some of them on a 5 × 5 board, at most one per cell, so that all chips in a row have the same colour, all chips in a column have the same colour, and no further chip could be added without breaking one of these rules. How many placements are there?")
p(B4 + "10", "Triangle ABC has circumcentre O and incentre I with IA ⊥ OI, circumradius 13 and inradius 6. Find AB·AC.")
p(B4 + "11", "Count the triples of nonnegative integers (a, b, c) with a + b + c = 300 and a²b + a²c + b²a + b²c + c²a + c²b = 6,000,000.")
p(B4 + "12", "Let O = (0, 0), A = (1/2, 0), B = (0, √3/2). Consider every segment of length 1 in the first quadrant with one end on the x-axis and the other on the y-axis. There is exactly one point C on AB, other than A and B, that lies on no such segment except AB itself. OC² = p/q in lowest terms. Find p + q.")
p(B4 + "13", "Let ω ≠ 1 be a 13th root of unity. Find the remainder when the product over k = 0 to 12 of (2 − 2ω^k + ω^(2k)) is divided by 1000.")
p(B4 + "14", "For b ≥ 2, call a positive integer n b-beautiful if it has exactly two digits in base b and those two digits add up to √n (for example 81 is 13-beautiful: 81 = 63 in base 13 and 6 + 3 = 9). Find the smallest b with more than ten b-beautiful numbers.")
p(B4 + "15", "Count the rectangles that can be drawn inside a regular 12-gon so that each side of the rectangle lies along a side or a diagonal of the 12-gon.")
