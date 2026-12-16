"""Genius Academy AMC 8 Mock 1: 25 original multiple-choice problems, answers checked."""
import itertools, math
from fractions import Fraction as F
from math import comb
from common import mc, save

P = []
def add(*a): P.append(mc(len(P) + 1, *a))

add("Arithmetic: pairing",
 r"What is the value of $2026 - 2025 + 2024 - 2023 + \cdots + 2 - 1$?",
 ["$1012$", "$1013$", "$1014$", "$2025$", "$2026$"], [1012, 1013, 1014, 2025, 2026],
 sum(k if k % 2 == 0 else -k for k in range(1, 2027)),
 r"Group the terms in pairs that each give the same small number.",
 [r"Pair them: $(2026-2025) + (2024-2023) + \cdots + (2-1)$.", r"Each pair equals $1$.", r"There are $2026/2 = 1013$ pairs, so the sum is $1013$."],
 "1013", r"Small version: $4-3+2-1 = 2 = 4/2$. ✓", r"Counting 2026 pairs instead of 1013: each pair uses two numbers.")

add("Percentages",
 r"What is $15\%$ of $80$ plus $80\%$ of $15$?",
 ["$12$", "$16$", "$20$", "$22$", "$24$"], [12, 16, 20, 22, 24], F(15, 100) * 80 + F(80, 100) * 15,
 r"$a\%$ of $b$ equals $b\%$ of $a$, because both are $ab/100$.",
 [r"$15\%$ of $80$ is $0.15 \times 80 = 12$.", r"$80\%$ of $15$ is $0.8\times 15 = 12$ (the same, by the swap rule).", r"Total: $12 + 12 = 24$."],
 "24", r"$2\times\dfrac{15\cdot 80}{100} = 24$. ✓", r"Stopping at $12$ after the first part.")

add("Speed: average speed",
 r"A train travels $120$ km in $1.5$ hours and then $60$ km in $0.5$ hours. What is its average speed for the whole trip, in km per hour?",
 ["$90$", "$95$", "$100$", "$110$", "$120$"], [90, 95, 100, 110, 120], F(180, 2),
 r"Average speed is total distance divided by total time, never the average of the two speeds.",
 [r"Total distance: $120 + 60 = 180$ km.", r"Total time: $1.5 + 0.5 = 2$ hours.", r"Average speed: $180 / 2 = 90$ km/h."],
 "90", r"The two speeds were $80$ and $120$; the answer lies between them, nearer $80$ because more time was spent at $80$. ✓",
 r"Averaging $80$ and $120$ to get $100$.")

add("Geometry: polygons",
 r"What is the sum of the interior angles of a hexagon, in degrees?",
 ["$360$", "$480$", "$540$", "$600$", "$720$"], [360, 480, 540, 600, 720], (6 - 2) * 180,
 r"Cut the polygon into triangles from one corner.",
 [r"From one vertex of a hexagon you can draw diagonals that split it into $6 - 2 = 4$ triangles.", r"Each triangle has angles adding to $180^\circ$.", r"Total: $4 \times 180 = 720^\circ$."],
 "720", r"A regular hexagon has angles of $120^\circ$, and $6 \times 120 = 720$. ✓", r"Using $6 \times 180$: the triangles must not overlap, and there are only $n-2$ of them.")

add("Clocks",
 r"What is the smaller angle, in degrees, between the hour hand and the minute hand of a clock at 3:30?",
 ["$60$", "$75$", "$80$", "$90$", "$105$"], [60, 75, 80, 90, 105], abs(30 * 3 + F(1, 2) * 30 - 6 * 30),
 r"The hour hand moves too: half a degree every minute.",
 [r"Minute hand at 30 minutes: $30 \times 6^\circ = 180^\circ$ from 12.", r"Hour hand: $3 \times 30^\circ = 90^\circ$, plus $30 \times 0.5^\circ = 15^\circ$ for the half hour, so $105^\circ$.", r"Difference: $180 - 105 = 75^\circ$."],
 "75", r"At 3:00 the minute hand is $90^\circ$ behind the hour hand. In 30 minutes it gains $30 \times 5.5^\circ = 165^\circ$, so it ends $165 - 90 = 75^\circ$ ahead. ✓",
 r"Leaving the hour hand on the 3 and answering $90$.")

add("Ages",
 r"Ana is three times as old as Ben. In $8$ years, Ana will be twice as old as Ben. How old is Ana now?",
 ["$16$", "$18$", "$21$", "$24$", "$27$"], [16, 18, 21, 24, 27],
 next(3 * b for b in range(1, 100) if 3 * b + 8 == 2 * (b + 8)),
 r"Call Ben's age $b$ and write each sentence as an equation.",
 [r"Now: Ana is $3b$.", r"In 8 years: $3b + 8 = 2(b + 8) = 2b + 16$.", r"So $b = 8$ and Ana is $3 \times 8 = 24$."],
 "24", r"In 8 years: Ana $32$, Ben $16$, and $32 = 2 \times 16$. ✓", r"Adding 8 to only one of the two ages.")

add("Remainders",
 r"What is the smallest whole number greater than $1$ that leaves a remainder of $1$ when divided by each of $2, 3, 4, 5$ and $6$?",
 ["$61$", "$121$", "$181$", "$241$", "$721$"], [61, 121, 181, 241, 721],
 next(n for n in range(2, 1000) if all(n % d == 1 for d in range(2, 7))),
 r"If $n$ leaves remainder $1$ each time, then $n - 1$ is divisible by all of them.",
 [r"$n - 1$ must be a common multiple of $2, 3, 4, 5, 6$.", r"The least common multiple is $\operatorname{lcm}(4, 3, 5) = 60$ (it already covers 2 and 6).", r"So $n - 1 = 60$ and $n = 61$."],
 "61", r"$61 = 2\cdot30+1 = 3\cdot20+1 = 4\cdot15+1 = 5\cdot12+1 = 6\cdot10+1$. ✓",
 r"Multiplying $2\cdot3\cdot4\cdot5\cdot6 = 720$ and answering $721$: that is a common multiple, but not the least.")

add("Probability",
 r"A bag holds $3$ red and $5$ blue marbles. Two marbles are taken out at random, without putting the first back. What is the probability that both are red?",
 [r"$\dfrac{3}{28}$", r"$\dfrac{9}{64}$", r"$\dfrac{3}{16}$", r"$\dfrac{1}{4}$", r"$\dfrac{3}{8}$"],
 [F(3, 28), F(9, 64), F(3, 16), F(1, 4), F(3, 8)], F(comb(3, 2), comb(8, 2)),
 r"Multiply the chance of red first by the chance of red second, remembering the bag now has one fewer marble.",
 [r"First red: $\tfrac38$.", r"Then $2$ red remain among $7$: $\tfrac27$.", r"Both: $\tfrac38 \times \tfrac27 = \tfrac{6}{56} = \tfrac{3}{28}$."],
 r"$\tfrac{3}{28}$", r"Counting pairs: $\binom32 = 3$ red pairs out of $\binom82 = 28$ pairs. ✓",
 r"Using $\tfrac38 \times \tfrac38$ as if the first marble went back.")

add("Counting: inclusion and exclusion",
 r"How many whole numbers from $1$ to $100$ are multiples of $3$ or of $5$ (or both)?",
 ["$40$", "$45$", "$47$", "$50$", "$53$"], [40, 45, 47, 50, 53], sum(1 for k in range(1, 101) if k % 3 == 0 or k % 5 == 0),
 r"Add the two groups, then take away the numbers you counted twice.",
 [r"Multiples of 3: $\lfloor 100/3\rfloor = 33$.", r"Multiples of 5: $100/5 = 20$.", r"Multiples of both (of 15): $\lfloor 100/15 \rfloor = 6$, counted twice.", r"Total: $33 + 20 - 6 = 47$."],
 "47", r"Numbers that are multiples of neither: $100 - 47 = 53$, which matches $100\cdot\tfrac23\cdot\tfrac45 \approx 53$. ✓", r"Forgetting to subtract the 6 numbers counted twice, giving $53$.")

add("Geometry: perimeter and area",
 r"A rectangle measures $8$ by $5$. A square has the same perimeter as the rectangle. What is the area of the square?",
 ["$36$", "$40$", "$41$", "$42$", r"$42\tfrac14$"], [36, 40, 41, 42, F(169, 4)], F(2 * (8 + 5), 4) ** 2,
 r"Find the perimeter first, then the square's side.",
 [r"Perimeter of the rectangle: $2(8 + 5) = 26$.", r"Square side: $26 / 4 = 6.5$.", r"Area: $6.5^2 = 42.25 = 42\tfrac14$."],
 r"$42\tfrac14$", r"Among rectangles with perimeter 26, the square has the largest area, and $42.25 > 40$. ✓", r"Giving the rectangle's area, $40$.")

add("Number theory: last digits",
 r"What is the units digit of $7^{2026}$?",
 ["$1$", "$3$", "$5$", "$7$", "$9$"], [1, 3, 5, 7, 9], pow(7, 2026, 10),
 r"Units digits of powers repeat in a short cycle.",
 [r"Units digits of $7^1, 7^2, 7^3, 7^4$: $7, 9, 3, 1$; then it repeats every 4.", r"$2026 = 4 \cdot 506 + 2$, so $7^{2026}$ is in position 2 of the cycle.", r"Position 2 is $9$."],
 "9", r"$7^2 = 49$ ends in 9, and $7^{2026} = (7^4)^{506}\cdot 7^2$ ends like $1 \cdot 9$. ✓", r"Using $2026 \div 4$ remainder $2$ but reading the cycle from position 0.")

add("Geometry: right triangles",
 r"A right triangle has legs $9$ and $12$. What is the length of the altitude drawn to the hypotenuse?",
 ["$6$", r"$6\tfrac34$", r"$7\tfrac15$", "$7.5$", "$8$"], [6, F(27, 4), F(36, 5), F(15, 2), 8], F(9 * 12, 15),
 r"Write the area two ways: with the legs, and with the hypotenuse and its altitude.",
 [r"Hypotenuse: $\sqrt{81 + 144} = 15$.", r"Area: $\tfrac12 \cdot 9 \cdot 12 = 54$.", r"Also area $= \tfrac12 \cdot 15 \cdot h$, so $h = 108/15 = 7.2 = 7\tfrac15$."],
 r"$7\tfrac15$", r"The altitude must be shorter than both legs: $7.2 < 9$. ✓", r"Taking half the hypotenuse, $7.5$ (that is the distance to the midpoint, not the altitude).")

add("Counting: rectangles in a grid",
 r"A grid of $3$ rows and $4$ columns of unit squares is drawn. How many rectangles of any size (squares included) can be found in it?",
 ["$12$", "$30$", "$48$", "$60$", "$72$"], [12, 30, 48, 60, 72], comb(4, 2) * comb(5, 2),
 r"A rectangle is fixed by choosing two horizontal lines and two vertical lines.",
 [r"The grid has $3 + 1 = 4$ horizontal lines and $4 + 1 = 5$ vertical lines.", r"Choose 2 horizontal: $\binom42 = 6$. Choose 2 vertical: $\binom52 = 10$.", r"Rectangles: $6 \times 10 = 60$."],
 "60", r"A $1 \times 2$ grid by the same rule: $\binom22\binom32 = 3$ (two squares and the whole). ✓", r"Counting only the 12 unit squares.")

add("Solid geometry: painted cube",
 r"A $3 \times 3 \times 3$ cube is painted on the outside and cut into $27$ small cubes. How many small cubes have paint on exactly two faces?",
 ["$4$", "$6$", "$8$", "$9$", "$12$"], [4, 6, 8, 9, 12],
 sum(1 for x, y, z in itertools.product(range(3), repeat=3) if sum(c in (0, 2) for c in (x, y, z)) == 2),
 r"Two painted faces means an edge cube that is not a corner.",
 [r"A cube has $12$ edges.", r"Each edge of the big cube holds 3 small cubes; the two end ones are corners (3 faces painted).", r"That leaves $1$ middle cube per edge: $12 \times 1 = 12$."],
 "12", r"Full count: 8 corners (3 faces) + 12 edges (2) + 6 face centres (1) + 1 hidden (0) $= 27$. ✓", r"Counting corners too, which have three painted faces.")

add("Averages",
 r"Ten numbers have an average of $20$. Which number must be added so that the eleven numbers have an average of $22$?",
 ["$22$", "$24$", "$40$", "$42$", "$44$"], [22, 24, 40, 42, 44], 11 * 22 - 10 * 20,
 r"Work with totals.",
 [r"Current total: $10 \times 20 = 200$.", r"Needed total: $11 \times 22 = 242$.", r"The new number is $242 - 200 = 42$."],
 "42", r"$(200 + 42)/11 = 22$. ✓", r"Answering $22$ or $24$: one new number must lift all ten others by 2, so it must be far above 22.")

add("Counting: lattice paths",
 r"A bug walks along grid lines from $(0,0)$ to $(4,3)$, moving only one unit right or one unit up at each step. How many different routes can it take?",
 ["$12$", "$21$", "$35$", "$70$", "$128$"], [12, 21, 35, 70, 128], comb(7, 3),
 r"Every route is a word of 4 R's and 3 U's.",
 [r"Every route has $4 + 3 = 7$ steps.", r"Choosing which 3 of the 7 steps go up decides the route.", r"Routes: $\binom73 = 35$."],
 "35", r"Choosing the 4 right steps instead gives $\binom74 = 35$ too. ✓", r"Multiplying $4 \times 3 = 12$.")

add("Work and rates",
 r"Pipe A fills a pool in $6$ hours and pipe B fills it in $3$ hours. How many hours do they take together?",
 ["$2$", "$2.5$", "$3$", "$4.5$", "$9$"], [2, 2.5, 3, 4.5, 9], 1 / (F(1, 6) + F(1, 3)),
 r"Add the rates (pools per hour), not the times.",
 [r"Pipe A fills $\tfrac16$ of the pool per hour; pipe B fills $\tfrac13$.", r"Together: $\tfrac16 + \tfrac13 = \tfrac12$ pool per hour.", r"Time: $1 \div \tfrac12 = 2$ hours."],
 "2", r"Together they must be faster than the faster pipe alone: $2 < 3$. ✓", r"Averaging the times to get $4.5$.")

add("Number theory: divisors",
 r"How many positive whole numbers divide $360$ exactly?",
 ["$12$", "$18$", "$20$", "$24$", "$36$"], [12, 18, 20, 24, 36], sum(1 for d in range(1, 361) if 360 % d == 0),
 r"Use the prime factorisation: each divisor picks an exponent for each prime.",
 [r"$360 = 2^3 \cdot 3^2 \cdot 5$.", r"A divisor is $2^a 3^b 5^c$ with $a \in \{0..3\}$, $b \in \{0..2\}$, $c \in \{0,1\}$.", r"Count: $4 \times 3 \times 2 = 24$."],
 "24", r"Pairs $d \cdot \tfrac{360}{d}$: $1\cdot360, 2\cdot180, \ldots, 18\cdot20$ give 12 pairs, so 24 divisors. ✓", r"Multiplying the exponents $3 \cdot 2 \cdot 1 = 6$ instead of (exponent + 1).")

add("Geometry: circle in a square",
 r"A circle is drawn inside a square of side $10$, touching all four sides. What is the area inside the square but outside the circle?",
 [r"$100 - 10\pi$", r"$100 - 25\pi$", r"$100 - 50\pi$", r"$100 - 100\pi$", r"$25\pi$"],
 [100 - 10 * math.pi, 100 - 25 * math.pi, 100 - 50 * math.pi, 100 - 100 * math.pi, 25 * math.pi], 100 - math.pi * 5 ** 2,
 r"The circle's diameter equals the square's side.",
 [r"Diameter $10$, so radius $5$.", r"Circle area: $\pi \cdot 5^2 = 25\pi$.", r"Left over: $100 - 25\pi$."],
 r"$100 - 25\pi$", r"$25\pi \approx 78.5$, so about $21.5$ is left, roughly a fifth of the square. ✓", r"Using radius $10$, which gives a negative area.")

add("Coordinate geometry",
 r"What is the area of the triangle with vertices $(0,0)$, $(8,0)$ and $(2,6)$?",
 ["$24$", "$28$", "$30$", "$32$", "$48$"], [24, 28, 30, 32, 48], F(abs(8 * 6 - 0 * 2), 2),
 r"Take the side on the $x$-axis as the base.",
 [r"Base from $(0,0)$ to $(8,0)$: length $8$.", r"Height: the third vertex is $6$ above the axis.", r"Area: $\tfrac12 \cdot 8 \cdot 6 = 24$."],
 "24", r"Shoelace: $\tfrac12|0\cdot0 + 8\cdot6 + 2\cdot0 - (0\cdot8 + 0\cdot2 + 6\cdot0)| = 24$. ✓", r"Forgetting the $\tfrac12$ and answering $48$.")

add("Digit sums",
 r"Every whole number from $1$ to $99$ is written down. What is the sum of all the digits written?",
 ["$450$", "$810$", "$900$", "$990$", "$4950$"], [450, 810, 900, 990, 4950], sum(int(c) for k in range(1, 100) for c in str(k)),
 r"Think of the numbers as 00 to 99: each digit appears equally often in each place.",
 [r"Write $1..99$ as two-digit strings $00..99$ (adding $00$ changes nothing).", r"In the units place each digit $0..9$ appears $10$ times: sum $10 \times 45 = 450$.", r"The tens place is the same: $450$. Total: $900$."],
 "900", r"Check $1..9$: digit sum $45$, which is the units-place share for one decade. ✓", r"Adding the numbers themselves ($4950$) instead of their digits.")

add("Counting: making change",
 r"In how many different ways can you make $50$ cents using only $5$-cent, $10$-cent and $25$-cent coins (any number of each)?",
 ["$8$", "$10$", "$12$", "$14$", "$16$"], [8, 10, 12, 14, 16],
 sum(1 for q in range(3) for d in range(6) for n in range(11) if 25 * q + 10 * d + 5 * n == 50),
 r"Fix the number of quarters, then count the ways for the rest.",
 [r"2 quarters: $1$ way.", r"1 quarter: $25$ cents left from dimes and nickels: dimes $0, 1, 2$, so $3$ ways.", r"0 quarters: $50$ cents from dimes and nickels: dimes $0$ to $5$, so $6$ ways.", r"Total: $1 + 3 + 6 = 10$."],
 "10", r"Each case: once the dimes are chosen the nickels are forced, so count the possible numbers of dimes. ✓", r"Counting orders of coins as different ways.")

add("Palindromes and divisibility",
 r"A palindrome reads the same forwards and backwards, like $3443$. How many four-digit palindromes are divisible by $3$?",
 ["$18$", "$22$", "$24$", "$27$", "$30$"], [18, 22, 24, 27, 30],
 sum(1 for a in range(1, 10) for b in range(10) if (1001 * a + 110 * b) % 3 == 0),
 r"A four-digit palindrome is $\overline{abba}$, with digit sum $2(a + b)$.",
 [r"Divisible by 3 exactly when $2(a+b)$ is, that is when $a + b$ is a multiple of 3.", r"For each first digit $a$ from 1 to 9, the digit $b$ ($0$ to $9$) must make $a + b \equiv 0 \pmod 3$.", r"If $a \equiv 0 \pmod 3$ (that is $a = 3, 6, 9$), $b \in \{0,3,6,9\}$: 4 choices. Otherwise $b$ has 3 choices.", r"Total: $3 \cdot 4 + 6 \cdot 3 = 30$."],
 "30", r"Of the $90$ palindromes, about a third are multiples of 3, and $90/3 = 30$. ✓", r"Forgetting that $b$ can be $0$.")

add("Squares and cubes",
 r"How many whole numbers from $1$ to $2026$ are perfect squares or perfect cubes (or both)?",
 ["$51$", "$54$", "$57$", "$60$", "$63$"], [51, 54, 57, 60, 63],
 len({k * k for k in range(1, 46) if k * k <= 2026} | {k ** 3 for k in range(1, 13) if k ** 3 <= 2026}),
 r"Count squares, count cubes, and take away the numbers that are both (sixth powers).",
 [r"Squares: $45^2 = 2025 \le 2026 < 46^2$, so $45$.", r"Cubes: $12^3 = 1728 \le 2026 < 13^3 = 2197$, so $12$.", r"Both are sixth powers: $1, 64, 729$, so $3$.", r"Total: $45 + 12 - 3 = 54$."],
 "54", r"$4^6 = 4096 > 2026$, so there really are only three sixth powers. ✓", r"Adding $45 + 12 = 57$ and counting $1$, $64$ and $729$ twice.")

def tilings(n):
    a, b = 1, 1
    for _ in range(n - 1): a, b = b, a + b
    return b

add("Counting: tilings",
 r"In how many ways can a $2 \times 8$ strip be completely covered by eight $1 \times 2$ dominoes (each domino may lie either way)?",
 ["$21$", "$28$", "$34$", "$55$", "$64$"], [21, 28, 34, 55, 64], tilings(8),
 r"Look at the left end of the strip: it is covered either by one upright domino or by two flat dominoes stacked together.",
 [r"Let $t_n$ be the number of tilings of a $2 \times n$ strip. Then $t_1 = 1$ and $t_2 = 2$.",
  r"An upright domino at the left leaves a $2 \times (n-1)$ strip; two stacked flat dominoes leave a $2 \times (n-2)$ strip. So $t_n = t_{n-1} + t_{n-2}$.",
  r"$t_3 = 3,\ t_4 = 5,\ t_5 = 8,\ t_6 = 13,\ t_7 = 21,\ t_8 = 34$."],
 "34", r"$t_3 = 3$ by hand: three upright, or one upright with a flat pair on either side of it. ✓",
 r"Allowing a single flat domino at the left end: the cell below it can then only be covered by a second flat domino, so flat dominoes always come in stacked pairs.")

assert len(P) == 25
paper = {
 "id": "amc8-mock-1", "competition": "amc8", "title": "AMC 8 Mock 1",
 "description": "25 original multiple-choice problems in 40 minutes, from quick arithmetic to counting and geometry puzzles. Mock 1 matches a typical recent AMC 8 in difficulty.",
 "minutes": 40,
 "instructions": ["25 questions, 40 minutes. Each has five choices and exactly one is correct.", "1 point for each correct answer, no penalty for a wrong one, so answer every question.",
                  "No calculator. Scrap paper, ruler and compass are allowed."],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
save("content/mocks/amc/amc8-mock-1.json", paper)
print("AMC8 letters", "".join(p["answer"] for p in P))
