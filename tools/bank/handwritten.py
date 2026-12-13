"""Hand-written Genius Academy originals with hints and worked solutions.

Some use classic ideas (pigeonhole, parity invariants, Euclid's argument);
the wording, numbers and solutions are the academy's own. All need an
independent subject review before use in assessment.
"""
from generators import rec


def _h(rid, track, level, topics, statement, answer, solution, hints, fmt="proof", competition_style=None):
    r = rec(rid, track, level, topics, statement, answer, solution, hints, fmt=fmt)
    r["source"]["type"] = "academy_original"
    r["rights"]["notes"] = "Genius Academy original, written by hand. Independent subject review pending. Licence not yet chosen by the academy."
    if competition_style:
        r["competition_style"] = competition_style
    return r


def handwritten():
    H = []
    H.append(_h("GA-O-MA-001", "mathematics", 4, ["combinatorics", "pigeonhole principle", "residues"],
        "Prove that among any 7 integers there are two whose sum or difference is divisible by 10.", "proof",
        "Sort residues mod 10 into 6 boxes: {0}, {5}, {1, 9}, {2, 8}, {3, 7}, {4, 6}. Seven integers in six boxes put two, x and y, in the same box. If x ≡ y (mod 10), then 10 | x − y. Otherwise their residues are r and 10 − r, so 10 | x + y.",
        ["Which residues mod 10 pair up so that their sum is 0 mod 10?", "Count the boxes, then use the pigeonhole principle."], competition_style="IMO"))
    H.append(_h("GA-O-MA-002", "mathematics", 3, ["number theory", "divisibility"],
        "Find all positive integers n such that n + 3 divides n² + 7.", "n = 1, 5, 13",
        "Write n² + 7 = (n + 3)(n − 3) + 16. So n + 3 divides n² + 7 exactly when n + 3 divides 16. With n ≥ 1, n + 3 ∈ {4, 8, 16}, giving n = 1, 5, 13. Check: 4 | 8, 8 | 32, 16 | 176.",
        ["Divide n² + 7 by n + 3 and look at the remainder."], fmt="short_answer", competition_style="national olympiad"))
    H.append(_h("GA-O-MA-003", "mathematics", 3, ["inequalities", "AM-GM"],
        "Prove that (a + b)(b + c)(c + a) ≥ 8abc for all positive reals a, b, c. When does equality hold?", "equality iff a = b = c",
        "By AM-GM, a + b ≥ 2√(ab), b + c ≥ 2√(bc), c + a ≥ 2√(ca). All sides are positive, so multiplying gives (a + b)(b + c)(c + a) ≥ 8√(a²b²c²) = 8abc. Equality needs equality in each AM-GM, so a = b = c.",
        ["Bound each factor separately."], competition_style="national olympiad"))
    H.append(_h("GA-O-MA-004", "mathematics", 4, ["combinatorics", "invariants", "parity"],
        "The numbers 1, 2, ..., 2026 are written on a board. A move erases two numbers a and b and writes |a − b|. After 2025 moves one number is left. Can it be 0?", "No",
        "|a − b| ≡ a + b (mod 2), so each move keeps the parity of the total sum. The initial sum is 2026·2027/2 = 1013·2027, a product of two odd numbers, so it is odd. The last number is therefore odd and cannot be 0.",
        ["Look for a quantity that a move cannot change.", "Compare |a − b| and a + b modulo 2."], fmt="short_answer", competition_style="IMO"))
    H.append(_h("GA-O-MA-005", "mathematics", 5, ["calculus", "definite integrals", "symmetry"],
        "Evaluate ∫₀^{π/2} sin²⁰²⁶x / (sin²⁰²⁶x + cos²⁰²⁶x) dx.", "π/4",
        "Call the integral I. The substitution x → π/2 − x swaps sin and cos, so I = ∫₀^{π/2} cos²⁰²⁶x / (sin²⁰²⁶x + cos²⁰²⁶x) dx. Adding the two forms, 2I = ∫₀^{π/2} 1 dx = π/2, so I = π/4.",
        ["Try the substitution x → π/2 − x."], fmt="short_answer", competition_style="Putnam"))
    H.append(_h("GA-O-MA-006", "mathematics", 5, ["linear algebra", "idempotent matrices", "trace", "rank"],
        "Let A be a real n × n matrix with A² = A. Prove that trace(A) = rank(A).", "proof",
        "The polynomial x² − x = x(x − 1) annihilates A and has distinct roots, so the minimal polynomial of A splits into distinct linear factors and A is diagonalisable with eigenvalues in {0, 1}. In a diagonal form, the trace counts the 1s and so does the rank. Similar matrices share trace and rank, so trace(A) = rank(A).",
        ["What can the eigenvalues of A be?", "Why is A diagonalisable?"], competition_style="Putnam"))
    H.append(_h("GA-O-MA-007", "mathematics", 4, ["number theory", "primes", "proof by contradiction"],
        "Prove that there are infinitely many primes of the form 4k + 3.", "proof",
        "Suppose p₁, ..., p_k are all such primes and let N = 4p₁p₂…p_k − 1. N is odd and N ≡ 3 (mod 4). A product of primes that are all ≡ 1 (mod 4) is ≡ 1 (mod 4), so N has a prime factor q ≡ 3 (mod 4). But q cannot be any p_i, because each p_i divides N + 1. This contradicts the assumption.",
        ["Adapt Euclid's proof. Which numbers are ≡ 3 (mod 4)?"], competition_style="national olympiad"))
    H.append(_h("GA-O-PH-001", "physics", 3, ["rotational mechanics", "energy", "moment of inertia"],
        "A uniform rod of mass m and length L is pivoted without friction at one end. It is released from rest in a horizontal position. Find its angular speed and the speed of its free end when it hangs vertically.", "ω = √(3g/L), v = √(3gL)",
        "The centre of mass falls L/2, releasing mgL/2. About the pivot I = mL²/3. Energy: mgL/2 = ½(mL²/3)ω², so ω = √(3g/L). The free end moves at v = ωL = √(3gL), which is faster than a body falling freely through L would be (√(2gL)).",
        ["Use energy conservation about the pivot.", "I = mL²/3 for a rod about one end."], fmt="long_form", competition_style="IPhO"))
    H.append(_h("GA-O-PH-002", "physics", 3, ["gravitation", "circular orbits"],
        "Derive the period of a circular orbit of radius r around a body of mass M. Then find the radius of a geostationary orbit. Use GM_Earth = 3.986 × 10¹⁴ m³/s² and a sidereal day of 86 164 s.", "r ≈ 4.22 × 10⁷ m (about 42 200 km from Earth's centre)",
        "Gravity provides the centripetal force: GMm/r² = m(2π/T)²r, so T² = 4π²r³/(GM). For T = 86 164 s, r = (GM T²/4π²)^{1/3} = (3.986 × 10¹⁴ × 86 164² / 39.48)^{1/3} ≈ 4.22 × 10⁷ m, about 35 800 km above the surface.",
        ["Equate gravitational and centripetal force."], fmt="long_form", competition_style="IPhO"))
    H.append(_h("GA-O-PH-003", "physics", 3, ["electricity", "RC circuits", "energy"],
        "A capacitor C charged to V₀ discharges through a resistor R. How long until its voltage is V₀/2, and what fraction of the initial stored energy has the resistor dissipated by then?", "t = RC ln 2; 3/4",
        "V(t) = V₀e^{−t/RC}, so V = V₀/2 at t = RC ln 2. Stored energy is ½CV², which is a quarter of its initial value at half voltage. The other 3/4 has been dissipated in R.",
        ["Write V(t) for an exponential discharge.", "Energy scales as V²."], fmt="long_form", competition_style="IPhO"))
    H.append(_h("GA-O-CH-001", "chemistry", 3, ["acids and bases", "buffers", "Henderson-Hasselbalch"],
        "Find the pH of a solution that is 0.10 mol/L in acetic acid and 0.15 mol/L in sodium acetate (pKa = 4.76). Then find the pH after adding 0.010 mol of HCl to 1.00 L of it.", "4.94; then about 4.86",
        "pH = pKa + log([A⁻]/[HA]) = 4.76 + log(0.15/0.10) ≈ 4.94. HCl converts 0.010 mol of acetate into acetic acid: [A⁻] = 0.14, [HA] = 0.11, so pH = 4.76 + log(0.14/0.11) ≈ 4.86. The buffer holds the change to under 0.1 unit.",
        ["Strong acid reacts completely with the conjugate base first."], fmt="numeric", competition_style="IChO"))
    H.append(_h("GA-O-CH-002", "chemistry", 2, ["kinetics", "first-order reactions", "half-life"],
        "A first-order reaction is 75% complete after 40 minutes. What is its half-life, and how long until it is 87.5% complete?", "20 min; 60 min",
        "75% complete means 1/4 is left, which is two half-lives, so t½ = 20 min. 87.5% complete leaves 1/8, which is three half-lives: 60 min.",
        ["For first order, each half-life removes half of what is left."], fmt="numeric", competition_style="IChO"))
    H.append(_h("GA-O-BI-001", "biology", 3, ["genetics", "chi-square test", "statistics"],
        "A dihybrid F₂ cross gives 315, 108, 101 and 32 offspring in the four phenotype classes. Test the fit to a 9:3:3:1 ratio at the 5% level (critical χ² value for 3 degrees of freedom: 7.815).", "χ² ≈ 0.47; the data fit 9:3:3:1",
        "Total 556. Expected: 312.75, 104.25, 104.25, 34.75. χ² = 2.25²/312.75 + 3.75²/104.25 + 3.25²/104.25 + 2.75²/34.75 ≈ 0.016 + 0.135 + 0.101 + 0.218 ≈ 0.47. With 3 degrees of freedom, 0.47 < 7.815, so there is no evidence against 9:3:3:1.",
        ["Expected counts come from the total multiplied by 9/16, 3/16, 3/16, 1/16.", "Degrees of freedom = classes − 1."], fmt="data_analysis", competition_style="IBO"))
    H.append(_h("GA-O-BI-002", "biology", 2, ["biochemistry", "enzyme kinetics", "Michaelis-Menten"],
        "An enzyme follows Michaelis–Menten kinetics. At what substrate concentration, in multiples of Km, does it reach 90% of Vmax? What rate does it give at [S] = 3Km?", "[S] = 9Km; v = 0.75 Vmax",
        "v/Vmax = [S]/(Km + [S]). Setting this to 0.9 gives [S] = 0.9Km + 0.9[S], so [S] = 9Km. At [S] = 3Km, v/Vmax = 3/4.",
        ["Solve [S]/(Km + [S]) = 0.9 for [S]."], fmt="numeric", competition_style="IBO"))
    H.append(_h("GA-O-IN-001", "informatics", 4, ["prefix sums", "counting", "modular arithmetic"],
        "Given n ≤ 2·10⁵ integers and m ≤ 10⁹, count the contiguous subarrays whose sum is divisible by m. Give an O(n log n) or O(n) algorithm and prove it is correct.", "Σ C(c_r, 2) over residues r of prefix sums",
        "Let P₀ = 0 and P_i = a₁ + … + a_i. The subarray (i, j] has sum P_j − P_i, which is divisible by m exactly when P_i ≡ P_j (mod m). So count prefix sums (including P₀) by residue (use ((P mod m) + m) mod m for negatives) in a hash map; if residue r occurs c_r times, it contributes C(c_r, 2) pairs. Answer = Σ c_r(c_r − 1)/2. Use 64-bit integers: the answer can reach about 2·10¹⁰.",
        ["Rewrite a subarray sum as a difference of two prefix sums."], fmt="programming", competition_style="IOI"))
    H.append(_h("GA-O-IN-002", "informatics", 3, ["sweep line", "intervals", "greedy"],
        "n trains each occupy a platform from arrival a_i to departure d_i (a train arriving at the exact time another leaves can use the same platform). Find the minimum number of platforms, in O(n log n).", "maximum number of simultaneous trains",
        "The answer is the largest number of trains present at one moment: any schedule needs that many, and greedy assignment achieves it. Make events (a_i, +1) and (d_i, −1), sort by time with departures before arrivals at equal times, and track the running sum; its maximum is the answer.",
        ["Turn each interval into two events."], fmt="programming", competition_style="IOI"))
    H.append(_h("GA-O-IN-003", "informatics", 3, ["hashing", "two sum"],
        "Given n ≤ 2·10⁵ integers and a target K, count unordered pairs i < j with a_i + a_j = K in expected O(n).", "one pass with a hash map",
        "Scan left to right with a hash map of counts of values seen so far. For each a_j, add count[K − a_j] to the answer, then increment count[a_j]. Each pair is counted once, when its later element is scanned.",
        ["For each element, how many earlier elements complete it to K?"], fmt="programming", competition_style="IOI"))
    r = _h("GA-O-RE-001", "reasoning", 3, ["logic", "divisors", "perfect squares"],
        "A corridor has 100 closed lockers. Student 1 opens every locker. Student 2 toggles every 2nd locker, student 3 every 3rd, and so on up to student 100. How many lockers are open at the end?", 10,
        "Locker n is toggled once for each divisor of n. Divisors pair up as (d, n/d), except when d = n/d, so n has an odd number of divisors exactly when n is a perfect square. The open lockers are 1, 4, 9, ..., 100: 10 lockers.",
        ["How many times is locker 12 toggled? Locker 16?"], fmt="short_answer")
    r["reasoning_index"] = 95
    H.append(r)
    return H
