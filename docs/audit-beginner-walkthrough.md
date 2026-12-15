# Beginner walk-through of the maths pathway

Checked 15 December 2026 against the repository at commit a687033.

The reviewer played a student who knows only what the pathway has taught so far, starting at MPR01 and following the units in the order the subject page lists them (`content/curriculum.v1.json`). Two methods were used:

1. Reading the opening lessons and the step from primary maths into the core units in full.
2. A scan of all 119 maths lessons for 45 terms and notations, flagging each place a term is used before the lesson that teaches it. Mentions that only preview a later lesson ("you will meet this later") were ignored.

## The biggest problem: the old broad units sit in the beginner path

The pathway goes MPR01 to MPR16 (gentle, well paced), then straight into M01, M02 and M03. Those three are the original broad units. They are written as dense olympiad notes: lists of formulas with no derivations and few steps. A 12-year-old who has just finished MPR16 meets:

- **M01, section 1:** "a divides b, written a | b", "for all integers x, y", "|a| ≤ |b|", "unique integers q and r". Integers, negative numbers and absolute value have not been taught.
- **M02, section 1:** seven identities in one list, including cubes, the n-th power factorisation and Sophie Germain, with no derivation and no worked example before them.
- **M02, sections 3 and 6:** completing the square, the quadratic formula, Vieta and absolute-value inequalities, all in under 300 words. Square roots (MPA09) and quadratics (MIA14) come later in the path.
- **M03, sections 6 and 7:** the laws of sines and cosines and power of a point, before Pythagoras (MPA12), basic trigonometry (MIG22) or circles.

The gentle versions of these topics are planned in the pre-algebra and intro-algebra blocks, but several are only "touched" by M01 to M03 and have no lesson of their own: properties of arithmetic, primes and factors for beginners, fractions, first equations, ratios and percents, angles, first linear equations, graphing lines, factoring quadratics, the quadratic formula, functions and polynomials (curriculum map, Pre-algebra 1, 3, 4, 5, 7, 8, 10 and Intro Algebra 1, 2, 3, 5, 8, 9, 10, 11, 13, 16, 17, 18, 21).

**Fix:** write those gentle lessons next, then move M01 to M10 out of the beginner path. Relabel them "olympiad review" units that open only after the matching gentle lessons, for example M01 after MIN-level number theory, M02 after MIA13, M03 after MIG22.

## Order problems in the pathway

These units come before a unit they list as a prerequisite:

| Unit | Needs | Problem |
|---|---|---|
| M06 congruences | M05 proof methods | M05 is listed later |
| M07 counting | M05 | same |
| M08 inequalities and polynomials | M05 | same; M08 also uses induction |
| M09 circle geometry | M05 | same |
| P03 Putnam problem solving | P02 linear algebra | P02 is listed after P03 |

Other order problems found by the scan:

| Used in | Before it is taught in | What |
|---|---|---|
| MPR15, MPA02, M02 | (nowhere yet) | Negative numbers and integer arithmetic. No lesson teaches them. |
| MPR11, M01, M02 | MPA09 | Square roots (MPR11 estimates √240) |
| MPR09 | MPA06 | Percent increase ("sides grow by 20%", 1.2²) |
| MPR09 | MPA11 | Circles and π |
| MPR09 to MPR13 | M02 | The symbols ≥ and ≤ are used without being introduced |
| MPR01 challenge example | MPR15 | Solving 4c + 1 = 17 with a letter |
| MPR03, MPR05 | MPA02 | "squared" and powers |
| MIA23, MIC12, MIC14, MIN02 | M06 | "mod" notation |
| M02, M04 | MIA20 | Absolute value |
| M02 goals | M08 | Vieta's formulas |
| M03, MPA11 | MPA12 | Pythagoras |
| M04, M08 | M05 | Induction |
| M04, M08, MIA19 | MXA16 | Logarithms |
| MIG07, MIG08, MIG19 to MIG21 | P02 (and unwritten Precalculus vectors) | Vectors in solutions |
| MXC15 | P01 | Derivatives (to get expected values from generating functions) |

## Small fixes in the lessons read in full

- **MPR01, section 5:** "999 − 100 + 1 = 900" uses the "+1" without saying why. Add one line: counting from 100 to 999 is like counting 1 to 900, so we add 1 because both ends count.
- **MPR01, challenge example:** solves with algebra (2c + (c + 1) + c = 17). Replace with a try-each-digit table (c = 1, 2, 3, 4), which a primary student can do, and mention that letters come in MPR15.
- **M01, section 1:** the rule "d | ax + by" renders as "$d \mid ax +$ by" because the closing $ is in the wrong place. Fix the LaTeX.
- **M02, section 1:** "½$[...]$" mixes a plain-text half with LaTeX. Use `\tfrac12` inside the maths.
- **M02, section 1:** give one worked use of each identity before the list, or split the list over the sections where each identity is first needed.
- **M03, section 6:** state Pythagoras and define sine and cosine (or link to MIG22) before the laws of sines and cosines.

## Physics, briefly

The physics lessons are being rewritten by another thread, so only one check was made. PH02 opens with v = dr/dt and "area under v(t)", but no lesson in any track teaches derivatives or integrals yet (the maths Calculus block is unwritten). A short "calculus you need for physics" lesson, or a plain-words version of PH02's first section without calculus, would fix this. PH02 also uses sine and cosine for projectiles, which maths teaches in MIG22; list MIG22 as a prerequisite.

## Top fixes, in order

1. Write the gentle pre-algebra and intro-algebra lessons that M01 to M03 only touch, then move M01 to M10 out of the beginner path.
2. Add a beginner lesson on negative numbers and integer arithmetic, before MPR15.
3. Reorder M05 (proof methods) to come before M06, M07, M08 and M09, and P02 before P03.
4. Write the Precalculus block, starting with trigonometry and vectors, since geometry lessons already use both.
5. Add a calculus bridge for physics before PH02.
6. Make the small fixes listed above in MPR01, M01, M02 and M03.
