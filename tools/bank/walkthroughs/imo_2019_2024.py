"""IMO 2019-2024 problems restated by Genius Academy, with our own step-by-step solutions.

The wording is ours; the official text stays one click away through each record's link.
Answers were checked by computer search for small cases on 2026-12-14 (see each item's check line);
proofs follow the standard approaches and were checked by hand.
"""

W, P = {}, {}
HAND = "Our own solution. The argument was checked step by step by hand."
CODE = "Our own solution. The answer was also confirmed by a computer search over small cases."


def add(rid, problem, answer, steps, check=HAND):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps), "check": check}


# ------------------------------------------------------------------ 2024
add("OFF-IMO-2024-P1",
    "Find every real number α with this property: for every positive integer n, the sum ⌊α⌋ + ⌊2α⌋ + … + ⌊nα⌋ is a multiple of n.",
    "All even integers α (…, −4, −2, 0, 2, 4, …).",
    ["If α = 2m with m an integer, the sum is 2m(1 + 2 + … + n) = m·n(n + 1), a multiple of n. So every even integer works.",
     "Adding an even integer 2m to α adds m·n(n + 1) to the sum, which does not change divisibility by n. So we may shift α by an even integer and assume 0 ≤ α < 2.",
     "Case 0 ≤ α < 1. Suppose ⌊iα⌋ = 0 for all i < n. Then the sum for n equals ⌊nα⌋, which lies between 0 and n − 1 and is a multiple of n, so it is 0. By induction ⌊nα⌋ = 0 for every n, so nα < 1 for all n, which forces α = 0.",
     "Case 1 ≤ α < 2. Here ⌊α⌋ = 1. Suppose ⌊iα⌋ = 2i − 1 for all i < n. The sum for n is (1 + 3 + … + (2n − 3)) + ⌊nα⌋ = (n − 1)² + ⌊nα⌋, so ⌊nα⌋ ≡ −1 (mod n). Since n ≤ ⌊nα⌋ ≤ 2n − 1, this gives ⌊nα⌋ = 2n − 1.",
     "So ⌊nα⌋ = 2n − 1 for every n, meaning α ≥ 2 − 1/n for every n. Then α ≥ 2, a contradiction. So this case gives nothing.",
     "Undoing the shift, α must be an even integer."],
    "Our own solution. We also checked by computer that, among multiples of 1/4 from −4 to 4, exactly the even integers pass for n up to 60.")

add("OFF-IMO-2024-P2",
    "Find all pairs of positive integers (a, b) for which there are positive integers g and N such that gcd(aⁿ + b, bⁿ + a) = g for every integer n ≥ N.",
    "Only (a, b) = (1, 1).",
    ["For (1, 1) the gcd is gcd(2, 2) = 2 for every n, so it works.",
     "Now suppose (a, b) works and let M = ab + 1. Then a and b are both coprime to M.",
     "Take n ≥ N with n ≡ −1 (mod φ(M)), using Euler's theorem. Then aⁿ ≡ a⁻¹ (mod M), so aⁿ + b ≡ a⁻¹(1 + ab) ≡ 0 (mod M). In the same way bⁿ + a ≡ 0 (mod M). So M divides g.",
     "Because g divides aⁿ + b for every n ≥ N, M divides both aⁿ + b and aⁿ⁺¹ + b. Then M divides a(aⁿ + b) − (aⁿ⁺¹ + b) = b(a − 1).",
     "M is coprime to b, so M divides a − 1. But 0 ≤ a − 1 < ab + 1 = M, so a − 1 = 0 and a = 1. By symmetry b = 1."],
    "Our own solution. A computer search over a, b ≤ 12 found no other pair with a constant gcd for large n.")

# ------------------------------------------------------------------ 2023
add("OFF-IMO-2023-P1",
    "Find all composite integers n > 1 with this property: if 1 = d₁ < d₂ < … < d_k = n are all the positive divisors of n, then dᵢ divides dᵢ₊₁ + dᵢ₊₂ for every i from 1 to k − 2.",
    "Exactly the prime powers n = pᵐ with p prime and m ≥ 2.",
    ["Prime powers work: the divisors are 1, p, p², …, pᵐ, and pⁱ divides pⁱ⁺¹ + pⁱ⁺².",
     "Pair the divisors from both ends: dⱼ · d_{k+1−j} = n. Let p = d₂, the smallest prime factor of n.",
     "Apply the condition near the top of the list with j = k − i − 1: n/d_{i+2} divides n/d_{i+1} + n/dᵢ. Dividing, d_{i+2}(dᵢ + d_{i+1})/(dᵢ·d_{i+1}) must be an integer.",
     "Induction claim: dᵢ = p^(i−1). It holds for i = 1, 2. If dᵢ = p^(i−1) and d_{i+1} = pⁱ, the expression above is d_{i+2}(1 + p)/pⁱ. Since p and 1 + p are coprime, pⁱ divides d_{i+2}.",
     "d_{i+2} is the next divisor after pⁱ and a multiple of pⁱ. If it were pⁱ·m with m not a power of p, then m has a prime factor q > p, and q itself is a divisor of n. If q < pⁱ it would already be in the list of powers of p, impossible; if q > pⁱ it would come before pⁱ·m, impossible. So d_{i+2} = p^(i+1).",
     "This runs up to i = k − 2, so every divisor is a power of p and n is a prime power."],
    "Our own solution. A computer check of every composite n below 6000 found that the property holds exactly for prime powers.")

add("OFF-IMO-2023-P4",
    "Let x₁, x₂, …, x₂₀₂₃ be distinct positive real numbers such that for every n from 1 to 2023 the number aₙ = √((x₁ + … + xₙ)(1/x₁ + … + 1/xₙ)) is an integer. Prove that a₂₀₂₃ ≥ 3034.",
    "Proof (a₂₀₂₃ ≥ 3034).",
    ["Write S = x₁ + … + xₙ, T = 1/x₁ + … + 1/xₙ, so aₙ² = ST, and let x = xₙ₊₁, y = xₙ₊₂.",
     "Expand: aₙ₊₂² = (S + x + y)(T + 1/x + 1/y) = ST + (S/x + Tx) + (S/y + Ty) + (x + y)(1/x + 1/y).",
     "By AM–GM, S/x + Tx ≥ 2√(ST) = 2aₙ, and likewise S/y + Ty ≥ 2aₙ. Also (x + y)(1/x + 1/y) ≥ 4.",
     "So aₙ₊₂² ≥ aₙ² + 4aₙ + 4 = (aₙ + 2)². Equality would need x² = S/T = y², so x = y, which is not allowed. Hence aₙ₊₂ > aₙ + 2.",
     "All aₙ are integers, so aₙ₊₂ ≥ aₙ + 3.",
     "a₁ = √(x₁ · 1/x₁) = 1. Stepping by two from 1 to 2023 takes 1011 steps, so a₂₀₂₃ ≥ 1 + 3 · 1011 = 3034."])

# ------------------------------------------------------------------ 2022
add("OFF-IMO-2022-P1",
    "There are n coins of type A and n coins of type B in a row, in any order. Fix k with 1 ≤ k ≤ 2n. One move: take the longest run of same-type coins that contains the k-th coin from the left, and move the whole run to the left end. For which pairs (n, k) is it true that, whatever the starting order, at some moment the leftmost n coins are all of one type?",
    "Exactly the pairs with n ≤ k ≤ ⌈3n/2⌉.",
    ["If k < n, start with A^(n−1) B^n A (n − 1 A's, then n B's, then one A). The k-th coin is in the first run, moving it changes nothing, and the leftmost n coins are never one type.",
     "If k > ⌈3n/2⌉ (so n ≥ 2), let x = ⌊n/2⌋ and start with Aˣ Bˣ A^(n−x) B^(n−x). Every run has length at most ⌈n/2⌉, so the k-th coin is always in the last run. Moving the last run to the front just rotates the four runs, so the row cycles forever with four runs and never has n equal coins on the left.",
     "Now let n ≤ k ≤ ⌈3n/2⌉. The number of runs never goes up. If the moved run is not the last one, its two neighbours (same type) join, so the number of runs drops.",
     "If the k-th coin is in the first run, that run has at least k ≥ n coins and we are done.",
     "If the number of runs stayed the same forever, every move would move the last run, so the runs would rotate and every run would at some time be last. A last run containing coin k has at least 2n − k + 1 ≥ ⌊n/2⌋ + 1 > n/2 coins, so every run would be longer than n/2. Then each type has only one run, the row is AⁿBⁿ or BⁿAⁿ, and we are done.",
     "So the number of runs keeps falling until the goal is reached."],
    "Our own solution. A computer check of every starting order for n = 1 to 5 gave exactly n ≤ k ≤ ⌈3n/2⌉.")

add("OFF-IMO-2022-P2",
    "Find all functions f from the positive reals to the positive reals such that for every positive x there is exactly one positive y with x·f(y) + y·f(x) ≤ 2.",
    "Only f(x) = 1/x.",
    ["f(x) = 1/x works: x/y + y/x ≤ 2 holds only when x = y, by AM–GM.",
     "Call y the partner of x. The condition is symmetric, so if y is the partner of x then x is the partner of y.",
     "Suppose the partner of some x is y ≠ x. Then x is not its own partner, so 2x·f(x) > 2, i.e. f(x) > 1/x; likewise f(y) > 1/y. Then x·f(y) + y·f(x) > x/y + y/x ≥ 2, a contradiction. So every x is its own partner, giving x·f(x) ≤ 1, i.e. f(x) ≤ 1/x.",
     "Suppose f(x) < 1/x for some x. For y ≠ x, x·f(y) + y·f(x) ≤ x/y + y·f(x), which tends to 1 + x·f(x) < 2 as y → x. So some y ≠ x near x also satisfies the inequality, breaking uniqueness.",
     "Hence f(x) = 1/x for all x."])

# ------------------------------------------------------------------ 2021
add("OFF-IMO-2021-P1",
    "Let n ≥ 100. The numbers n, n + 1, …, 2n are written on n + 1 cards, which are shuffled and split into two piles. Prove that one pile holds two cards whose sum is a perfect square.",
    "Proof.",
    ["Look for three numbers a < b < c whose pairwise sums are the squares (2k − 1)², (2k)², (2k + 1)².",
     "Solving a + b = (2k − 1)², a + c = (2k)², b + c = (2k + 1)² gives a = 2k² − 4k, b = 2k² + 1, c = 2k² + 4k.",
     "We need n ≤ a and c ≤ 2n, i.e. k² + 2k ≤ n ≤ 2k² − 4k.",
     "For k ≥ 9 these intervals overlap: the next one starts at (k + 1)² + 2(k + 1) ≤ 2k² − 4k + 1. For k = 9 the interval is [99, 126]. So every n ≥ 100 lies in one of them.",
     "With such k, the cards a, b, c are all present. Two of the three land in the same pile, and their sum is a square."],
    "Our own solution. A computer check confirmed the intervals cover every n from 100 to 30 000.")

add("OFF-IMO-2021-P2",
    "Prove that for any real numbers x₁, …, xₙ, the sum of √|xᵢ − xⱼ| over all pairs (i, j) (each from 1 to n) is at most the sum of √|xᵢ + xⱼ| over all pairs.",
    "Proof.",
    ["Key formula: for every real x, √|x| = C·∫₀^∞ (1 − cos(xt)) t^(−3/2) dt for a fixed positive constant C (substitute u = |x|t). The integral converges at both ends.",
     "Apply it to every term. The '1' parts cancel between the two sides, so (right side) − (left side) = C·∫₀^∞ Σ [cos((xᵢ − xⱼ)t) − cos((xᵢ + xⱼ)t)] t^(−3/2) dt.",
     "Use cos(A − B) − cos(A + B) = 2 sin A sin B. The bracket becomes 2 Σᵢ Σⱼ sin(xᵢt) sin(xⱼt) = 2(Σᵢ sin(xᵢt))².",
     "So the difference is 2C·∫₀^∞ (Σ sin(xᵢt))² t^(−3/2) dt, which is at least 0.",
     "That is exactly the inequality."],
    "Our own solution. We also tested it on 2000 random lists of up to six numbers.")

# ------------------------------------------------------------------ 2020
add("OFF-IMO-2020-P1",
    "ABCD is a convex quadrilateral and P a point inside it with ∠PAD : ∠PBA : ∠DPA = 1 : 2 : 3 and ∠CBP : ∠BAP : ∠BPC = 1 : 2 : 3. Prove that the bisectors of angles ADP and PCB and the perpendicular bisector of AB meet at one point.",
    "Proof: all three lines pass through the circumcentre O of triangle PAB.",
    ["Let ∠PAD = α, so ∠PBA = 2α and ∠DPA = 3α. In triangle APD, ∠ADP = 180° − 4α.",
     "Let O be the circumcentre of triangle PAB. The central angle ∠AOP = 2∠ABP = 4α.",
     "So ∠AOP + ∠ADP = 180°, with O and D on opposite sides of AP, which makes A, O, P, D concyclic.",
     "On that circle OA = OP, so O is the midpoint of arc AP not containing D, and therefore lies on the bisector of angle ADP.",
     "The same argument with ∠CBP = β, ∠BAP = 2β, ∠BPC = 3β shows O lies on the bisector of angle PCB.",
     "O also lies on the perpendicular bisector of AB, since OA = OB. So the three lines meet at O."])

add("OFF-IMO-2020-P2",
    "Real numbers a ≥ b ≥ c ≥ d > 0 add up to 1. Prove that (a + 2b + 3c + 4d)·aᵃ·bᵇ·cᶜ·dᵈ < 1.",
    "Proof.",
    ["Weighted AM–GM with weights a, b, c, d (summing to 1) applied to the numbers a, b, c, d gives aᵃbᵇcᶜdᵈ ≤ a·a + b·b + c·c + d·d = a² + b² + c² + d².",
     "So it is enough to show (a + 2b + 3c + 4d)(a² + b² + c² + d²) < (a + b + c + d)³, since the right side is 1.",
     "Let S = a + b + c + d. Expanding, S³ = Σ x²(3S − 2x) + 6(abc + abd + acd + bcd) > Σ x²(3S − 2x), the sums running over x = a, b, c, d.",
     "Note 3S − (a + 2b + 3c + 4d) = 2a + b − d. So we need Σ x²(2a + b − d − 2x) ≥ 0.",
     "Check each term with a ≥ b ≥ c ≥ d: for x = a it is a²(b − d) ≥ 0; for x = b, b²(2a − b − d) ≥ 0; for x = c, c²(2(a − c) + (b − d)) ≥ 0; for x = d, d²(2a + b − 3d) ≥ 0.",
     "Adding up gives the needed inequality, and it is strict because abc + … > 0."],
    "Our own solution. We also tested it numerically on 2000 random quadruples.")

add("OFF-IMO-2020-P3",
    "There are 4n pebbles weighing 1, 2, …, 4n, coloured with n colours, four pebbles of each colour. Show that they can be split into two piles of equal total weight, each pile containing exactly two pebbles of every colour.",
    "Proof.",
    ["Pair the pebbles as {i, 4n + 1 − i} for i = 1, …, 2n. Each pair weighs 4n + 1, so any choice of n whole pairs per pile gives equal weights.",
     "Build a graph: one vertex per colour, and for each pair an edge joining the colours of its two pebbles (a loop if they match).",
     "Each colour has four pebbles, so every vertex has degree 4. Every vertex has even degree, so each connected part has a closed walk using every edge once (an Euler circuit).",
     "A part with v vertices has 2v edges, an even number. Walk its circuit and put the edges alternately into pile 1 and pile 2.",
     "Each time the walk passes through a vertex it uses one edge of each pile, so every colour gets two pebble-ends in each pile, i.e. two pebbles of each colour per pile.",
     "Each pile gets half of the 2n pairs, so the weights are equal too."])

add("OFF-IMO-2020-P4",
    "On a slope there are n² stations (n > 1) at different heights. Companies A and B each run k cable cars; within a company the k cars start at k different stations and end at k different stations, and a car that starts higher also ends higher. Two stations are linked by a company if you can ride up from the lower to the higher using only that company's cars. Find the smallest k that guarantees two stations linked by both companies.",
    "k = n² − n + 1.",
    ["Within one company each station has at most one car arriving and at most one leaving, so the cars form disjoint upward chains. With k cars there are n² − k chains (a station with no car counts as its own chain), and two stations are linked exactly when they lie on the same chain.",
     "With k = n² − n + 1, each company has n − 1 chains. There are only (n − 1)² < n² pairs (A-chain, B-chain), so two stations share both chains, and they are linked by both companies.",
     "For k = n² − n, number the stations 1 to n² from the bottom. Let A run cars i → i + 1 whenever n does not divide i: its chains are the blocks {1..n}, {n+1..2n}, …. Let B run cars i → i + n for i ≤ n² − n: its chains are the classes of the same remainder mod n. Starts and ends are distinct and order-preserving.",
     "Two different stations in the same block have different remainders, so no pair is linked by both. Fewer cars only remove links, so smaller k fails too."])

add("OFF-IMO-2020-P5",
    "A deck of n > 1 cards each carries a positive integer. For every two cards, the average of their numbers equals the geometric mean of the numbers on some nonempty set of cards. For which n does this force all numbers to be equal?",
    "For every n > 1.",
    ["Suppose some deck has numbers that are not all equal. Dividing all numbers by their gcd keeps the property (both means scale), so assume the gcd is 1. Choose such a deck with the smallest possible largest number.",
     "A geometric mean of integers is an integer or irrational (an m-th root of an integer). An average of two integers is an integer or a half-integer. So every average is an integer: all numbers have the same parity.",
     "They cannot all be even (the gcd is 1), so they are all odd.",
     "Let M be the largest number. It is not 1 (the numbers are not all equal), so take a prime p dividing M; p is odd. Not every number is a multiple of p, so let x be the largest number not divisible by p. Then x < M.",
     "(M + x)/2 is not divisible by p, because p is odd and divides M but not x. It equals the geometric mean of some cards, so none of those cards is a multiple of p, and each of them is at most x. Their geometric mean is then at most x.",
     "But (M + x)/2 > x because M > x. This contradiction shows the numbers must all be equal, for every n."])

# ------------------------------------------------------------------ 2019
add("OFF-IMO-2019-P1",
    "Find all functions f from the integers to the integers such that f(2a) + 2f(b) = f(f(a + b)) for all integers a and b.",
    "f(x) = 0 for all x, or f(x) = 2x + c for any integer constant c.",
    ["Put a = 0: f(0) + 2f(b) = f(f(b)). So f(f(t)) = 2f(t) + f(0) for every t.",
     "Using this on the right side, the equation becomes f(2a) + 2f(b) = 2f(a + b) + f(0).",
     "Put a = 1: f(2) + 2f(b) = 2f(b + 1) + f(0), so f(b + 1) − f(b) = (f(2) − f(0))/2 is the same for every b. Hence f(x) = mx + c.",
     "Plug into f(f(x)) = 2f(x) + c: m²x + mc + c = 2mx + 3c, so m² = 2m and mc = 2c.",
     "m = 0 forces c = 0, giving f ≡ 0. m = 2 allows any c.",
     "Check f(x) = 2x + c: left side 4a + c + 4b + 2c = 4(a + b) + 3c, right side 2(2(a + b) + c) + c = 4(a + b) + 3c. And f ≡ 0 clearly works."])

add("OFF-IMO-2019-P2",
    "In triangle ABC, A₁ is on side BC and B₁ on side AC. P and Q are on segments AA₁ and BB₁ with PQ parallel to AB. P₁ is on line PB₁ beyond B₁ (B₁ strictly between P and P₁) with ∠PP₁C = ∠BAC, and Q₁ is on line QA₁ beyond A₁ with ∠CQ₁Q = ∠CBA. Prove that P, Q, P₁, Q₁ lie on one circle.",
    "Proof.",
    ["Let ω be the circumcircle of ABC, and let lines AA₁ and BB₁ meet ω again at A₂ and B₂.",
     "Since PQ ∥ AB, ∠QPA₂ = ∠BAA₂ = ∠BB₂A₂ = ∠QB₂A₂, so P, Q, A₂, B₂ lie on one circle Γ.",
     "∠CP₁B₁ = ∠CP₁P = ∠BAC = ∠BB₂C = ∠B₁B₂C, so C, B₁, P₁, B₂ are concyclic.",
     "Then ∠PP₁B₂ = ∠B₁P₁B₂ = ∠B₁CB₂ = ∠ACB₂ = ∠AA₂B₂ = ∠PA₂B₂, so P₁ lies on the circle through P, A₂, B₂, which is Γ.",
     "The same steps with the roles of A and B swapped put Q₁ on the circle through Q, A₂, B₂, which is also Γ.",
     "So P, Q, P₁, Q₁ all lie on Γ. (Directed angles make the argument independent of the drawing.)"])

add("OFF-IMO-2019-P4",
    "Find all pairs of positive integers (k, n) with k! = (2ⁿ − 1)(2ⁿ − 2)(2ⁿ − 4)···(2ⁿ − 2ⁿ⁻¹).",
    "(k, n) = (1, 1) and (3, 2).",
    ["The factor 2ⁿ − 2ⁱ contains exactly i factors of 2, so the right side contains 0 + 1 + … + (n − 1) = n(n − 1)/2 factors of 2.",
     "k! contains k − s₂(k) < k factors of 2, where s₂(k) is the binary digit sum. So k > n(n − 1)/2, i.e. k ≥ m := n(n − 1)/2 + 1.",
     "Each factor on the right is below 2ⁿ, so the right side is below 2^(n²).",
     "For n ≥ 9: m ≥ 37, and each of the factors 17, 18, …, m of m! is at least 2⁴, so k! ≥ m! > 2^(4(m − 16)) = 2^(2n² − 2n − 60) ≥ 2^(n²). Too big, so no solutions.",
     "For n ≤ 8 a direct check of all k gives only (1, 1) (1! = 1) and (3, 2) (3! = 3·2)."],
    "Our own solution. A computer check of n up to 11 and k up to 59 found only these two pairs.")

add("OFF-IMO-2019-P5",
    "n coins lie in a row, each showing H or T. If exactly k > 0 coins show H, turn over the k-th coin from the left; if all show T, stop. Let L(C) be the number of moves from start C. (a) Show the process always stops. (b) Find the average of L(C) over all 2ⁿ starts.",
    "(a) It always stops. (b) The average is n(n + 1)/4.",
    ["Use induction on n. If the last coin shows T, it is never touched: there are at most n − 1 heads, so the flipped coin is never the last one. So the process is the one for the first n − 1 coins.",
     "If the last coin shows H, write the first n − 1 coins as C′. Reverse C′ and swap H and T to get C″. With h heads in C′, the rule flips coin h + 1 of C′; in C″ this is coin n − 1 − h, and C″ has n − 1 − h heads: exactly the usual rule. So the moves mirror the process on C″.",
     "When the process on C″ stops (after L(C″) moves), C′ is all H, so all n coins are H. Then the n-th coin flips, leaving n − 1 heads at the front, and n − 1 more moves clear them one by one from the right.",
     "So L(C) = L(C″) + n, and the process stops: this proves (a) by induction.",
     "For (b), half of the starts end in T (average Eₙ₋₁) and half in H (average Eₙ₋₁ + n, since C″ runs over all starts of length n − 1). So Eₙ = Eₙ₋₁ + n/2.",
     "With E₁ = 1/2 this gives Eₙ = (1 + 2 + … + n)/2 = n(n + 1)/4."],
    "Our own solution. A computer run over every start for n = 1 to 10 gave exactly n(n + 1)/4.")
