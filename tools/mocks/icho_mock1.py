"""IChO Mock 1, Theory: five original multi-part problems, 10 points each, marked by a point scheme."""
import math
from common import proof, save

Rg, F = 8.314, 96485.0
L10 = math.log10
def sc(x):
    e = math.floor(L10(abs(x))); return f"{x / 10 ** e:.{2 if abs(x / 10 ** e) < 9.995 else 1}f}".rstrip("0").rstrip(".") + f" \\times 10^{{{e}}}"
def sct(x):
    e = math.floor(L10(abs(x))); return f"{x / 10 ** e:.1f} × 10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))

# ---------------- Problem 1: acid-base titration ----------------
Ka = 10 ** -4.76; c0, V0, cb = 0.100, 25.0, 0.100
x = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * c0)) / 2; pH0 = -L10(x)
pH10 = 4.76 + L10(1.0 / 1.5)
cA = 2.5 / 50.0; Kb = 1e-14 / Ka; oh = math.sqrt(Kb * cA); pHeq = 14 + L10(oh)
r = 10 ** (5.00 - 4.76); A_ = 0.10 * r / (1 + r); HA_ = 0.10 - A_
assert abs(pH0 - 2.88) < 0.01 and abs(pH10 - 4.58) < 0.01 and abs(pHeq - 8.73) < 0.01
p1 = proof(1, "Acid-base equilibria: titrating a weak acid",
    "Acetic acid, CH$_3$COOH, is a weak acid with $\\text{p}K_a = 4.76$ at 25 °C. A student titrates $25.0\\ \\text{mL}$ of $0.100\\ \\text{mol/L}$ acetic acid with $0.100\\ \\text{mol/L}$ NaOH. Take $K_w = 1.0 \\times 10^{-14}$.\n\n"
    "**1.1** (2 points) Find the pH before any base is added.\n\n"
    "**1.2** (2 points) Find the pH after $10.0\\ \\text{mL}$ of NaOH has been added.\n\n"
    "**1.3** (3 points) Find the pH at the equivalence point. Explain in one sentence why it is not 7.\n\n"
    "**1.4** (3 points) A biochemist needs 1.00 L of acetate buffer at pH 5.00 in which the total concentration of acid plus acetate is $0.100\\ \\text{mol/L}$. Find the concentrations of CH$_3$COOH and CH$_3$COO$^-$ needed.",
    "Before the equivalence point the solution is a mixture of a weak acid and its conjugate base, so the Henderson–Hasselbalch equation gives the pH from the ratio of the two. At the start there is only the acid, and at equivalence only the base, so each of those points needs its own small equilibrium.",
    [f"1.1: $x^2/(0.100 - x) = K_a = 1.74 \\times 10^{{-5}}$. Solving gives $x = [\\text{{H}}^+] = {x * 1000:.2f} \\times 10^{{-3}}$, so pH = {pH0:.2f}. (Dropping $x$ in the denominator gives the same to two decimals.)",
     f"1.2: 10.0 mL of base turns 1.00 mmol of acid into acetate, leaving 1.50 mmol of acid. pH = p$K_a$ + log(1.00/1.50) = {pH10:.2f}.",
     f"1.3: all 2.50 mmol is now acetate in 50.0 mL, so $[\\text{{A}}^-] = 0.0500\\ \\text{{mol/L}}$. Acetate is a weak base with $K_b = K_w/K_a = {sc(Kb)}$. Then $[\\text{{OH}}^-] = \\sqrt{{K_b \\times 0.0500}} = {sc(oh)}$, pOH = {-L10(oh):.2f} and pH = {pHeq:.2f}. The pH is above 7 because acetate takes protons from water.",
     f"1.4: log([A$^-$]/[HA]) = 5.00 − 4.76 = 0.24, so the ratio is {r:.2f}. With [A$^-$] + [HA] = 0.100: [CH$_3$COO$^-$] = {A_:.4f} and [CH$_3$COOH] = {HA_:.4f} mol/L."],
    [(1, "1.1: correct equilibrium expression for the weak acid."),
     (1, f"1.1: pH ≈ {pH0:.2f}."),
     (1, "1.2: correct amounts of acid and acetate after the reaction (1.50 and 1.00 mmol)."),
     (1, f"1.2: pH ≈ {pH10:.2f}."),
     (1, "1.3: acetate concentration 0.0500 mol/L, with the volume doubled to 50.0 mL."),
     (1, "1.3: K_b = K_w/K_a used for acetate as a base."),
     (1, f"1.3: pH ≈ {pHeq:.2f}, above 7 because acetate is basic."),
     (1, f"1.4: ratio [A⁻]/[HA] = 10^0.24 ≈ {r:.2f}."),
     (2, f"1.4: [CH3COO⁻] ≈ {A_:.4f} mol/L and [CH3COOH] ≈ {HA_:.4f} mol/L.")],
    check=f"Halfway to equivalence (12.5 mL) the formula gives pH = p$K_a$ = 4.76, as it must. The answers rise in the right order: {pH0:.2f}, {pH10:.2f}, then {pHeq:.2f} at equivalence. In 1.4 the two concentrations add to 0.100 mol/L and the base is the larger, matching a pH above p$K_a$.",
    trap="Forgetting that the volume has doubled at equivalence, which gives 0.100 mol/L acetate and a pH that is 0.15 too high. Another trap is treating the equivalence point as neutral: that is only true for a strong acid with a strong base.",
    max_points=10)

# ---------------- Problem 2: kinetics ----------------
k1, T1, k2, T2 = 6.2e-4, 318.0, 2.0e-3, 328.0
th = math.log(2) / k1; frac = math.exp(-k1 * 3600)
Ea = Rg * math.log(k2 / k1) / (1 / T1 - 1 / T2)
k298 = k1 * math.exp(-Ea / Rg * (1 / 298 - 1 / T1))
th298 = math.log(2) / k298
assert abs(Ea / 1000 - 101.6) < 0.3
p2 = proof(2, "Chemical kinetics: rate laws and the Arrhenius equation",
    "Dinitrogen pentoxide decomposes in the gas phase: $2\\,\\text{N}_2\\text{O}_5 \\rightarrow 4\\,\\text{NO}_2 + \\text{O}_2$. The rate is first order in N$_2$O$_5$. "
    f"The rate constant (for the loss of N$_2$O$_5$) is $k = {k1} \\times 10^{{-4}}\\ \\text{{s}}^{{-1}}$ at {T1:.0f} K and $k = 2.0 \\times 10^{{-3}}\\ \\text{{s}}^{{-1}}$ at {T2:.0f} K. Take $R = 8.314\\ \\text{{J mol}}^{{-1}}\\text{{K}}^{{-1}}$.\n\n".replace("0.00062", "6.2")
    + "**2.1** (2 points) Find the half-life of N$_2$O$_5$ at 318 K, in minutes.\n\n"
    "**2.2** (2 points) What fraction of the N$_2$O$_5$ is left after one hour at 318 K?\n\n"
    "**2.3** (3 points) Find the activation energy.\n\n"
    "**2.4** (3 points) Estimate the rate constant and the half-life at 298 K. Then explain briefly why a first-order rate law does not mean the reaction happens in one step.",
    "For a first-order reaction the amount falls by the same fraction in each equal time interval, so the half-life does not depend on how much you start with: $t_{1/2} = \\ln 2/k$. Two rate constants at two temperatures fix the Arrhenius line and so the activation energy.",
    [f"2.1: $t_{{1/2}} = \\ln 2/k = 0.693/(6.2 \\times 10^{{-4}}) = {th:.0f}\\ \\text{{s}} = {th / 60:.1f}\\ \\text{{min}}$.",
     f"2.2: $[\\text{{A}}]/[\\text{{A}}]_0 = e^{{-kt}} = e^{{-{k1 * 3600:.3f}}} = {frac:.3f}$, so about {frac * 100:.0f}% is left.",
     f"2.3: $\\ln(k_2/k_1) = \\dfrac{{E_a}}{{R}}\\left(\\dfrac{{1}}{{T_1}} - \\dfrac{{1}}{{T_2}}\\right)$. Here $\\ln(3.23) = {math.log(k2 / k1):.3f}$ and $1/318 - 1/328 = {sc(1 / T1 - 1 / T2)}\\ \\text{{K}}^{{-1}}$, so $E_a = {Ea / 1000:.0f}\\ \\text{{kJ/mol}}$.",
     f"2.4: $\\ln(k_{{298}}/k_{{318}}) = -\\dfrac{{E_a}}{{R}}\\left(\\dfrac{{1}}{{298}} - \\dfrac{{1}}{{318}}\\right) = {math.log(k298 / k1):.2f}$, so $k_{{298}} = {sc(k298)}\\ \\text{{s}}^{{-1}}$ and $t_{{1/2}} = {th298 / 3600:.1f}\\ \\text{{h}}$.",
     "The rate law shows only the slowest step and what comes before it. Here the slow step is believed to be N$_2$O$_5$ splitting into NO$_2$ and NO$_3$, followed by fast steps, so the overall equation with its coefficient 2 says nothing about the order."],
    [(1, "2.1: t½ = ln 2/k."),
     (1, f"2.1: t½ ≈ {th / 60:.1f} min."),
     (2, f"2.2: fraction left e^(−kt) ≈ {frac:.2f}."),
     (1, "2.3: correct two-point Arrhenius equation."),
     (2, f"2.3: E_a ≈ {Ea / 1000:.0f} kJ/mol (accept 100 to 103)."),
     (2, f"2.4: k(298 K) ≈ {sct(k298)} s⁻¹ and t½ ≈ {th298 / 3600:.0f} h."),
     (1, "2.4: the order comes from the slowest step, not from the overall equation.")],
    check=f"A 10 K rise roughly tripled the rate here, which is typical for $E_a$ near 100 kJ/mol. Going 20 K down from 318 K should then slow it by roughly $3^2$ to $4^2$ times; the computed factor is {k1 / k298:.0f}, so the answer is reasonable.",
    trap="Using log base 10 instead of the natural log in the Arrhenius equation, which gives an activation energy 2.3 times too small. Another trap is reading the 2 in the equation as second order.",
    max_points=10)

# ---------------- Problem 3: electrochemistry ----------------
E0 = 1.10; dG = -2 * F * E0; K = math.exp(2 * F * E0 / (Rg * 298.15))
E = E0 - 0.05916 / 2 * L10(1.0 / 0.010)
Q = 2.00 * 30 * 60; ncu = Q / (2 * F); mcu = ncu * 63.55
assert abs(E - 1.041) < 0.001 and abs(mcu - 1.186) < 0.002
p3 = proof(3, "Electrochemistry: cells, free energy and electrolysis",
    "A Daniell cell is built from a zinc electrode in Zn$^{2+}$ solution and a copper electrode in Cu$^{2+}$ solution, joined by a salt bridge. The standard cell potential is $E^\\circ = 1.10\\ \\text{V}$ at 25 °C. "
    "Take $F = 96\\,485\\ \\text{C/mol}$, $R = 8.314\\ \\text{J mol}^{-1}\\text{K}^{-1}$, $T = 298.15\\ \\text{K}$ and the molar mass of copper as $63.55\\ \\text{g/mol}$.\n\n"
    "**3.1** (2 points) Write the cell reaction and identify the anode.\n\n"
    "**3.2** (3 points) Find $\\Delta G^\\circ$ and the equilibrium constant $K$ of the cell reaction.\n\n"
    "**3.3** (2 points) Find the cell voltage when $[\\text{Zn}^{2+}] = 1.0\\ \\text{mol/L}$ and $[\\text{Cu}^{2+}] = 0.010\\ \\text{mol/L}$.\n\n"
    "**3.4** (3 points) A separate copper sulfate cell is electrolysed with a steady current of $2.00\\ \\text{A}$ for $30.0\\ \\text{min}$. What mass of copper is deposited on the cathode?",
    "A cell's voltage measures the free energy of its reaction: $\\Delta G = -nFE$. The same link, at equilibrium, gives $K$ from $E^\\circ$, and the Nernst equation gives the voltage away from standard conditions. Electrolysis is counting: charge divided by $F$ gives moles of electrons.",
    ["3.1: Zn(s) + Cu$^{2+}$(aq) → Zn$^{2+}$(aq) + Cu(s). Zinc is oxidised, so the zinc electrode is the anode (the negative terminal of this cell).",
     f"3.2: $\\Delta G^\\circ = -nFE^\\circ = -2 \\times 96\\,485 \\times 1.10 = {dG / 1000:.0f}\\ \\text{{kJ/mol}}$. Then $\\ln K = nFE^\\circ/(RT) = {2 * F * E0 / (Rg * 298.15):.1f}$, so $K \\approx {K / 10 ** math.floor(L10(K)):.1f} \\times 10^{{{math.floor(L10(K))}}}$: the reaction goes essentially to completion.",
     f"3.3: Nernst: $E = E^\\circ - \\dfrac{{0.05916}}{{2}}\\log\\dfrac{{[\\text{{Zn}}^{{2+}}]}}{{[\\text{{Cu}}^{{2+}}]}} = 1.10 - 0.02958 \\times 2 = {E:.3f}\\ \\text{{V}}$.",
     f"3.4: charge $Q = It = 2.00 \\times 1800 = {Q:.0f}\\ \\text{{C}}$. Moles of electrons $= Q/F = {Q / F:.4f}$. Each Cu$^{{2+}}$ takes 2 electrons, so {ncu:.5f} mol of copper, or {mcu:.3f} g."],
    [(1, "3.1: correct cell reaction."),
     (1, "3.1: zinc is the anode."),
     (1, f"3.2: ΔG° = −nFE° ≈ −{-dG / 1000:.0f} kJ/mol (n = 2)."),
     (2, f"3.2: K ≈ {sct(K)} from ln K = nFE°/RT."),
     (1, "3.3: correct Nernst equation with the quotient [Zn²⁺]/[Cu²⁺]."),
     (1, f"3.3: E ≈ {E:.3f} V."),
     (1, f"3.4: charge {Q:.0f} C and {Q / F:.4f} mol of electrons."),
     (2, f"3.4: mass of copper ≈ {mcu:.2f} g.")],
    check="Lowering [Cu$^{2+}$] lowers the voltage, as Le Chatelier predicts for a product-favouring reaction that loses some of its reactant. A huge $K$ goes with a strongly negative $\\Delta G^\\circ$, and both agree with zinc metal dissolving in copper sulfate solution in the lab.",
    trap="Putting the copper term on top of the Nernst quotient, which raises the voltage instead of lowering it. Another trap is forgetting that each copper ion needs two electrons, which doubles the mass.",
    max_points=10)

# ---------------- Problem 4: identifying an ester ----------------
MC, MH, MO = 12.011, 1.008, 15.999
Mest = 4 * MC + 8 * MH + 2 * MO; mass = 0.500
mCO2 = mass / Mest * 4 * (MC + 2 * MO); mH2O = mass / Mest * 4 * (2 * MH + MO)
nC = mCO2 / (MC + 2 * MO); nH = 2 * mH2O / (2 * MH + MO); mOx = mass - nC * MC - nH * MH; nO = mOx / MO
assert abs(nC / nO - 2) < 1e-9 and abs(nH / nO - 4) < 1e-9
Vg = mass / Mest * Rg * 373.0 / 101325 * 1e6
Mfound = mass * Rg * 373.0 / (101325 * round(Vg, 1) * 1e-6)
assert abs(Mfound - Mest) < 0.2
p4 = proof(4, "Organic analysis: formula, isomers and NMR",
    f"A colourless liquid X contains only carbon, hydrogen and oxygen. Burning $0.500\\ \\text{{g}}$ of X in excess oxygen gives ${mCO2:.3f}\\ \\text{{g}}$ of CO$_2$ and ${mH2O:.3f}\\ \\text{{g}}$ of H$_2$O. "
    f"In a separate experiment, $0.500\\ \\text{{g}}$ of X is fully vaporised at $373\\ \\text{{K}}$ and $101.3\\ \\text{{kPa}}$ and occupies ${Vg:.1f}\\ \\text{{mL}}$. "
    "X does not react with sodium metal, has a fruity smell, and is hydrolysed by hot aqueous NaOH. Use C = 12.011, H = 1.008, O = 15.999 and $R = 8.314\\ \\text{J mol}^{-1}\\text{K}^{-1}$.\n\n"
    "**4.1** (3 points) Find the empirical formula of X.\n\n"
    "**4.2** (2 points) Find the molar mass and the molecular formula of X.\n\n"
    "**4.3** (2 points) Draw or name every ester with this molecular formula.\n\n"
    "**4.4** (3 points) The $^1$H NMR spectrum of X shows three signals: a singlet near 2.0 ppm (3H), a quartet near 4.1 ppm (2H) and a triplet near 1.2 ppm (3H). Identify X, and say which products its hydrolysis with NaOH gives.",
    "Combustion turns every carbon into CO$_2$ and every hydrogen into H$_2$O, so their masses count the atoms; oxygen is what is left over. The gas volume gives the molar mass, and the NMR splitting pattern tells the isomers apart.",
    [f"4.1: C: {mCO2:.3f}/44.01 = {nC:.5f} mol. H: 2 × {mH2O:.3f}/18.015 = {nH:.5f} mol. Mass of O = 0.500 − {nC * MC:.4f} − {nH * MH:.4f} = {mOx:.4f} g, which is {nO:.5f} mol. Dividing by the smallest gives C : H : O = 2 : 4 : 1, so the empirical formula is C$_2$H$_4$O.",
     f"4.2: $M = mRT/(pV) = 0.500 \\times 8.314 \\times 373/(101\\,300 \\times {Vg:.1f} \\times 10^{{-6}}) = {Mfound:.0f}\\ \\text{{g/mol}}$. C$_2$H$_4$O has mass 44.05, so the formula is doubled: C$_4$H$_8$O$_2$.",
     "4.3: the four esters are methyl propanoate (CH$_3$CH$_2$COOCH$_3$), ethyl ethanoate (CH$_3$COOCH$_2$CH$_3$), propyl methanoate (HCOOCH$_2$CH$_2$CH$_3$) and 1-methylethyl methanoate (HCOOCH(CH$_3$)$_2$).",
     "4.4: a quartet (2H) next to a triplet (3H) is an ethyl group; at 4.1 ppm the CH$_2$ sits on oxygen. The 3H singlet at 2.0 ppm is a CH$_3$ next to C=O. So X is ethyl ethanoate, CH$_3$COOCH$_2$CH$_3$. Methyl propanoate would have its singlet near 3.7 ppm (OCH$_3$) and its quartet near 2.3 ppm, and both methanoates show a 1H signal near 8 ppm.",
     "Hydrolysis with NaOH (saponification) gives sodium ethanoate and ethanol: CH$_3$COOCH$_2$CH$_3$ + NaOH → CH$_3$COONa + CH$_3$CH$_2$OH."],
    [(1, "4.1: correct moles of C and H from the CO₂ and water masses."),
     (1, "4.1: oxygen found by difference."),
     (1, "4.1: empirical formula C₂H₄O."),
     (1, f"4.2: molar mass ≈ {Mfound:.0f} g/mol from pV = nRT."),
     (1, "4.2: molecular formula C₄H₈O₂."),
     (2, "4.3: all four esters (1 point for two or three)."),
     (2, "4.4: X is ethyl ethanoate, with the NMR signals assigned."),
     (1, "4.4: products sodium ethanoate and ethanol.")],
    check="Ethyl ethanoate, C$_4$H$_8$O$_2$, has molar mass 88.1 g/mol and fits every clue: no O–H group (no reaction with sodium), fruity smell, hydrolysis by base. Its 3 + 2 + 3 = 8 hydrogens match the NMR integrals.",
    trap="Forgetting to double the hydrogen from water (each H$_2$O has two H atoms), which gives C$_2$H$_2$O. Another is mixing up the two ethyl-containing isomers: where the CH$_2$ quartet sits (4.1 ppm, on oxygen, or 2.3 ppm, next to C=O) decides it.",
    max_points=10)

# ---------------- Problem 5: ammonia equilibrium ----------------
dH, dS = -92.2e3, -198.7
dG298 = dH - 298 * dS; K298 = math.exp(-dG298 / (Rg * 298)); Tk = dH / dS
dG700 = dH - 700 * dS; K700 = math.exp(-dG700 / (Rg * 700))
assert abs(dG298 / 1000 + 33.0) < 0.1 and abs(Tk - 464) < 1
p5 = proof(5, "Thermodynamics and equilibrium: making ammonia",
    "Ammonia is made by the reaction $\\text{N}_2(g) + 3\\,\\text{H}_2(g) \\rightleftharpoons 2\\,\\text{NH}_3(g)$, with $\\Delta H^\\circ = -92.2\\ \\text{kJ/mol}$ and $\\Delta S^\\circ = -198.7\\ \\text{J mol}^{-1}\\text{K}^{-1}$. "
    "Assume both stay constant with temperature, and take $R = 8.314\\ \\text{J mol}^{-1}\\text{K}^{-1}$ and a standard pressure of 1 bar.\n\n"
    "**5.1** (3 points) Find $\\Delta G^\\circ$ and $K$ at 298 K.\n\n"
    "**5.2** (2 points) Above what temperature does $K$ fall below 1? Explain the sign of $\\Delta S^\\circ$.\n\n"
    "**5.3** (2 points) Find $K$ at 700 K.\n\n"
    "**5.4** (3 points) Industrial plants run near 700 K and 200 bar with an iron catalyst. Explain why the temperature is high even though it lowers $K$, and why the pressure is high.",
    "$\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$ decides the equilibrium constant through $\\Delta G^\\circ = -RT\\ln K$. Here both terms are negative, so heat helps the reaction only at low temperature; the industrial choice is a balance between a good yield and a useful speed.",
    [f"5.1: $\\Delta G^\\circ = -92\\,200 - 298 \\times (-198.7) = {dG298 / 1000:.1f}\\ \\text{{kJ/mol}}$. Then $\\ln K = -\\Delta G^\\circ/(RT) = {-dG298 / (Rg * 298):.2f}$, so $K = {sc(K298)}$.",
     f"5.2: $K < 1$ when $\\Delta G^\\circ > 0$, that is above $T = \\Delta H^\\circ/\\Delta S^\\circ = {Tk:.0f}\\ \\text{{K}}$. The entropy falls because 4 moles of gas become 2.",
     f"5.3: $\\Delta G^\\circ = -92\\,200 + 700 \\times 198.7 = +{dG700 / 1000:.1f}\\ \\text{{kJ/mol}}$, so $K = e^{{-{dG700 / (Rg * 700):.2f}}} = {sc(K700)}$.",
     "5.4: at room temperature the equilibrium is favourable but the reaction is far too slow, because the N≡N triple bond is very strong. A high temperature and a catalyst give a useful rate, at the cost of a smaller $K$. High pressure pushes the equilibrium towards the side with fewer gas molecules (2 instead of 4), which wins back much of the yield. Ammonia is also removed by cooling and the unreacted gases are recycled."],
    [(1, f"5.1: ΔG° ≈ −{-dG298 / 1000:.0f} kJ/mol."),
     (2, f"5.1: K(298 K) ≈ {sct(K298)}."),
     (1, f"5.2: K < 1 above about {Tk:.0f} K."),
     (1, "5.2: entropy falls because 4 mol of gas become 2."),
     (2, f"5.3: K(700 K) ≈ {sct(K700)}."),
     (2, "5.4: high temperature (with a catalyst) is needed for a useful rate despite the smaller K."),
     (1, "5.4: high pressure favours the side with fewer gas molecules.")],
    check="The temperature at which $K = 1$ lies between 298 K and 700 K, and $K$ falls across it from about $10^6$ to about $10^{-4}$, as an exothermic reaction should. The van 't Hoff equation with the same $\\Delta H^\\circ$ gives the same ratio $K_{700}/K_{298}$.",
    trap="Mixing kJ and J: writing $-92.2 - 298 \\times (-198.7)$ gives nonsense. Another is concluding that a negative $\\Delta G^\\circ$ means the reaction is fast; thermodynamics says where it ends, not how quickly.",
    max_points=10)
assert abs(math.log(K700 / K298) - (-dH / Rg) * (1 / 700 - 1 / 298)) < 1e-9

problems = [p1, p2, p3, p4, p5]
for q, lab in zip(problems, ["Buffers", "Kinetics", "Cells", "Ester", "Ammonia"]): q["label"] = lab
save("content/mocks/icho/icho-mock-1-theory.json", {
    "id": "icho-mock-1-theory", "competition": "icho", "title": "IChO Mock 1, Theory",
    "description": "Five original multi-part problems in the IChO theory format: acid-base titration, kinetics, electrochemistry, identifying an organic compound, and the ammonia equilibrium. 5 hours, 10 points per problem, marked part by part.",
    "minutes": 300,
    "instructions": [
        "5 problems, 5 hours, 10 points each (50 in all). The real IChO theory exam has more problems of different weights; this mock keeps its style of long problems built from short parts.",
        "Write your working on paper or in the notes box. At the IChO, graders give points for each correct step and answer.",
        "After the time is up, each problem shows a full solution and an official-style point scheme. Tick the items your work really contains to mark yourself.",
        "A non-programmable calculator is allowed. Give numbers to 2 or 3 significant figures, with units.",
        "The practical exam is a separate 5-hour day at the real IChO and is not part of this mock.",
    ],
    "scoring": {"mode": "rubric", "max_per_problem": 10,
                "rubric_hint": "Tick each item your written working really contains: the right method or equation, or a final answer within a few percent with the correct units. Be strict.",
                "notes_label": "Your working (only you see this; mark it after the time is up)"},
    "problems": problems})
