"""Genius Academy USNCO Local Mock 1: 60 original chemistry questions, four choices each.
Numerical answers are recomputed here from the data table; word answers are checked by
small calculations or tables where possible."""
import math
from common import mc, mct, save

# Data table given to students (same numbers used in the checks below).
M = dict(H=1.008, He=4.003, C=12.01, N=14.01, O=16.00, Na=22.99, Mg=24.31, Cl=35.45, Ca=40.08, Cu=63.55)
R_J, R_L, FARADAY, h, c = 8.314, 0.08206, 96485, 6.626e-34, 2.998e8
def mm(**f): return sum(M[e] * k for e, k in f.items())

P = []
def num(topic, st, values, fmt, truth, *rest, unit=""):
    ch = [f"${fmt(v)}${unit}" for v in values]
    P.append(mc(len(P) + 1, topic, st, ch, values, truth, *rest))
def word(topic, st, choices, correct, *rest):
    P.append(mct(len(P) + 1, topic, st, choices, correct, *rest))
def r(x, d): return round(x, d)
f2 = lambda v: f"{v:.2f}"; f1 = lambda v: f"{v:.1f}"; f3 = lambda v: f"{v:.3f}"; f0 = lambda v: f"{v:.0f}"

# ---------- 1-6 Lab and descriptive chemistry ----------
word("Gas tests", r"A colourless gas turns limewater (aqueous calcium hydroxide) milky. Which gas is it?",
 [r"$\mathrm{O_2}$", r"$\mathrm{H_2}$", r"$\mathrm{N_2}$", r"$\mathrm{CO_2}$"], "D",
 r"Milky limewater means a white solid formed in the solution.",
 [r"$\mathrm{CO_2}$ reacts with calcium hydroxide: $\mathrm{Ca(OH)_2 + CO_2 \to CaCO_3(s) + H_2O}$.", r"Calcium carbonate is insoluble, so the liquid turns cloudy white.", r"$\mathrm{O_2}$, $\mathrm{H_2}$ and $\mathrm{N_2}$ do not react with limewater."],
 r"$\mathrm{CO_2}$", r"The other tests: $\mathrm{O_2}$ relights a glowing splint, $\mathrm{H_2}$ burns with a squeaky pop. ✓", r"Mixing up the limewater test with the glowing-splint test for oxygen.")
word("Flame tests", r"Which ion gives a strong yellow-orange colour in a flame test?",
 [r"$\mathrm{Li^+}$", r"$\mathrm{K^+}$", r"$\mathrm{Cu^{2+}}$", r"$\mathrm{Na^+}$"], "D",
 r"Each metal ion emits light of its own colours when its electrons fall back from excited states.",
 [r"Sodium's strongest emission is near $589\ \text{nm}$, which we see as yellow-orange.", r"Lithium is crimson, potassium lilac and copper(II) blue-green."],
 r"$\mathrm{Na^+}$", r"Street lamps that use sodium glow the same yellow-orange. ✓", r"Choosing lithium: its flame is red, not yellow.")
word("Laboratory equipment", r"In a titration, which piece of glassware delivers a variable volume of solution most precisely?",
 ["a beaker", "a graduated cylinder", "an Erlenmeyer flask", "a burette"], "D",
 r"Precision comes from a narrow tube with fine markings and a tap.",
 [r"A burette is read to about $\pm 0.02\ \text{mL}$ and lets you add titrant drop by drop.", r"Beakers and flasks have rough volume marks, and a graduated cylinder cannot deliver part of its contents precisely."],
 "a burette", r"A volumetric pipette is also precise, but it delivers only one fixed volume. ✓", r"Picking the graduated cylinder because it has a scale: its scale is much coarser.")
word("Precipitation", r"Aqueous silver nitrate is added to separate solutions of each salt below. Which gives a white precipitate?",
 [r"$\mathrm{NaCl}$", r"$\mathrm{NaNO_3}$", r"$\mathrm{NaF}$", r"$\mathrm{KNO_3}$"], "A",
 r"Silver forms insoluble halides except the fluoride.",
 [r"$\mathrm{Ag^+(aq) + Cl^-(aq) \to AgCl(s)}$, a white solid.", r"All nitrates are soluble, and silver fluoride is soluble too, so the others stay clear."],
 r"$\mathrm{NaCl}$", r"$K_{sp}(\mathrm{AgCl}) \approx 1.8\times10^{-10}$, so even dilute chloride precipitates. ✓", r"Assuming all silver halides are insoluble and getting stuck between NaCl and NaF.")
word("Laboratory safety", r"What is the safe way to dilute concentrated sulfuric acid?",
 ["Add the acid slowly to the water, stirring.", "Add the water slowly to the acid, stirring.", "Pour both into an empty beaker at the same time.", "Heat the acid first, then add water."], "A",
 r"Mixing sulfuric acid with water releases a lot of heat.",
 [r"If water is added to the acid, the first small amount of water boils at once and can spray acid.", r"Adding acid to a large amount of water spreads the heat through the water, so nothing boils."],
 "Add the acid slowly to the water, stirring.", r"The usual memory aid is 'do as you oughta, add acid to water'. ✓", r"Thinking the order does not matter because the final mixture is the same.")
word("Oxides", r"Which oxide dissolves in water to give an acidic solution?",
 [r"$\mathrm{Na_2O}$", r"$\mathrm{CaO}$", r"$\mathrm{MgO}$", r"$\mathrm{SO_2}$"], "D",
 r"Non-metal oxides are usually acidic; metal oxides are usually basic.",
 [r"$\mathrm{SO_2 + H_2O \rightleftharpoons H_2SO_3}$, sulfurous acid.", r"$\mathrm{Na_2O}$, $\mathrm{CaO}$ and $\mathrm{MgO}$ give hydroxides, which are basic."],
 r"$\mathrm{SO_2}$", r"This is why sulfur dioxide from burning fuels causes acid rain. ✓", r"Thinking every oxide behaves the same way in water.")

# ---------- 7-12 Stoichiometry ----------
caco3 = mm(Ca=1, C=1, O=3); t = r(10.0 * 3 * M["O"] / caco3, 2)
num("Mass composition", r"What mass of oxygen is in $10.0\ \text{g}$ of calcium carbonate, $\mathrm{CaCO_3}$?", [1.60, 3.20, 4.80, 6.00], f2, t,
 r"Find the fraction of the compound's mass that is oxygen.",
 [rf"Molar mass: $40.08 + 12.01 + 3(16.00) = {caco3:.2f}\ \text{{g/mol}}$.", r"Oxygen fraction: $48.00 / 100.09 = 0.4796$.", r"$10.0 \times 0.4796 = 4.80\ \text{g}$."],
 r"$4.80\ \text{g}$", r"Calcium is $40\%$ of the mass, carbon $12\%$, oxygen $48\%$: they add to $100\%$. ✓", r"Using one oxygen atom instead of three gives $1.60\ \text{g}$.", unit=r" g")
mol = [40.0 / M["C"], 6.7 / M["H"], 53.3 / M["O"]]; small = min(mol); ratio = [round(x / small) for x in mol]; assert ratio == [1, 2, 1], ratio
word("Empirical formulas", r"A compound contains $40.0\%$ carbon, $6.7\%$ hydrogen and $53.3\%$ oxygen by mass. What is its empirical formula?",
 [r"$\mathrm{CHO}$", r"$\mathrm{CH_2O}$", r"$\mathrm{C_2H_4O}$", r"$\mathrm{CH_4O}$"], "B",
 r"Take $100\ \text{g}$, turn masses into moles, then divide by the smallest.",
 [r"C: $40.0/12.01 = 3.33$ mol. H: $6.7/1.008 = 6.65$ mol. O: $53.3/16.00 = 3.33$ mol.", r"Divide by $3.33$: C $1$, H $2$, O $1$."],
 r"$\mathrm{CH_2O}$", r"$\mathrm{CH_2O}$ is $12.01/30.03 = 40.0\%$ carbon. ✓", r"Dividing the percentages directly without converting to moles.")
nH2, nO2 = 4.0 / mm(H=2), 16.0 / mm(O=2); w = r(min(nH2, 2 * nO2) * mm(H=2, O=1), 1); assert 2 * nO2 < nH2
num("Limiting reactant", r"$4.0\ \text{g}$ of hydrogen and $16.0\ \text{g}$ of oxygen react to form water: $\mathrm{2H_2 + O_2 \to 2H_2O}$. What is the greatest mass of water that can form?", [9.0, 18.0, 20.0, 36.0], f1, w,
 r"Find which reactant runs out first.",
 [r"$\mathrm{H_2}$: $4.0/2.016 = 1.98$ mol. $\mathrm{O_2}$: $16.0/32.00 = 0.500$ mol.", r"$0.500$ mol $\mathrm{O_2}$ needs only $1.00$ mol $\mathrm{H_2}$, so oxygen is limiting.", r"It makes $1.00$ mol water: $18.0\ \text{g}$."],
 r"$18.0\ \text{g}$", r"Mass check: $16.0\ \text{g}$ oxygen plus $2.0\ \text{g}$ of hydrogen used gives $18.0\ \text{g}$. ✓", r"Adding the masses ($20.0\ \text{g}$), which ignores the leftover hydrogen.", unit=" g")
vol = r(2 * 0.0200 * 0.150 / 0.250 * 1000, 1)
num("Titration", r"What volume of $0.250\ \text{M}$ $\mathrm{NaOH}$ neutralises $20.0\ \text{mL}$ of $0.150\ \text{M}$ $\mathrm{H_2SO_4}$?", [6.0, 12.0, 24.0, 48.0], f1, vol,
 r"Sulfuric acid gives two $\mathrm{H^+}$ per formula unit.",
 [r"$\mathrm{H_2SO_4}$: $0.0200 \times 0.150 = 3.00\times10^{-3}$ mol.", r"$\mathrm{NaOH}$ needed: $6.00\times10^{-3}$ mol.", r"Volume: $6.00\times10^{-3} / 0.250 = 0.0240\ \text{L} = 24.0\ \text{mL}$."],
 r"$24.0\ \text{mL}$", r"Twice as many moles of base at $5/3$ the concentration: $20.0 \times 2 \times 0.150/0.250 = 24.0$. ✓", r"Forgetting the 2 in $\mathrm{H_2SO_4}$ gives $12.0\ \text{mL}$.", unit=" mL")
V = r(2.00 / M["He"] * R_L * 273.15 / 1.00, 1)
num("Gas stoichiometry", r"What volume does $2.00\ \text{g}$ of helium occupy at $0\,^\circ\text{C}$ and $1.00\ \text{atm}$?", [5.6, 11.2, 22.4, 44.8], f1, V,
 r"Moles first, then the ideal gas law.",
 [r"$n = 2.00 / 4.003 = 0.500$ mol.", r"$V = nRT/P = 0.500 \times 0.08206 \times 273.15 / 1.00 = 11.2\ \text{L}$."],
 r"$11.2\ \text{L}$", r"One mole of gas at these conditions is about $22.4\ \text{L}$, and this is half a mole. ✓", r"Treating helium as $\mathrm{He_2}$ gives $5.6\ \text{L}$.", unit=" L")
theo = 5.00 / M["Mg"] * mm(Mg=1, O=1); y = r(100 * 7.50 / theo, 1)
num("Percent yield", r"Burning $5.00\ \text{g}$ of magnesium in air gives $7.50\ \text{g}$ of magnesium oxide. What is the percent yield?", [66.7, 76.0, 90.5, 150.0], f1, y,
 r"Percent yield $=$ actual $\div$ theoretical $\times 100\%$.",
 [r"$\mathrm{2Mg + O_2 \to 2MgO}$: one mole of MgO per mole of Mg.", rf"Theoretical: $5.00/24.31 \times 40.31 = {theo:.2f}\ \text{{g}}$.", rf"Yield: $7.50 / {theo:.2f} = 90.5\%$."],
 r"$90.5\%$", r"The yield is below $100\%$, as it must be. ✓", r"Dividing $7.50$ by $5.00$ (the masses of different substances) gives $150\%$.", unit="")
P[-1]["choices"] = [f"${v:.1f}\\%$" for v in [66.7, 76.0, 90.5, 150.0]]

# ---------- 13-18 Gases, liquids and solutions ----------
p2 = r(2.00 * 450 / 300, 2)
num("Gas laws", r"A sealed rigid container holds a gas at $2.00\ \text{atm}$ and $300\ \text{K}$. It is heated to $450\ \text{K}$. What is the new pressure?", [3.00, 4.00, 4.50, 6.00], f2, p2,
 r"At constant volume and amount, pressure is proportional to kelvin temperature.",
 [r"$P_2 = P_1 \times T_2/T_1 = 2.00 \times 450/300 = 3.00\ \text{atm}$."],
 r"$3.00\ \text{atm}$", r"The temperature rose by a factor $1.5$, and so did the pressure. ✓", r"Scaling by the change in temperature ($150$) instead of the ratio.", unit=" atm")
bp = {"HF": 19.5, "H2O": 100.0, "NH3": -33.3, "CH4": -161.5}; assert max(bp, key=bp.get) == "H2O"
word("Intermolecular forces", r"Which substance has the highest normal boiling point?",
 [r"$\mathrm{HF}$", r"$\mathrm{NH_3}$", r"$\mathrm{CH_4}$", r"$\mathrm{H_2O}$"], "D",
 r"Count the hydrogen bonds each molecule can make.",
 [r"$\mathrm{CH_4}$ has only weak dispersion forces.", r"$\mathrm{HF}$ and $\mathrm{NH_3}$ form hydrogen bonds, but each molecule makes about two.", r"Each water molecule has two H atoms and two lone pairs, so it can make about four hydrogen bonds: water boils highest, at $100\,^\circ\text{C}$."],
 r"$\mathrm{H_2O}$", r"Boiling points: $\mathrm{H_2O}$ $100\,^\circ\text{C}$, $\mathrm{HF}$ $20\,^\circ\text{C}$, $\mathrm{NH_3}$ $-33\,^\circ\text{C}$, $\mathrm{CH_4}$ $-162\,^\circ\text{C}$. ✓", r"Choosing HF because its single H bond is the strongest.")
mol_ = r(10.0 / mm(Na=1, O=1, H=1) / 0.250, 2)
num("Concentration", r"$10.0\ \text{g}$ of $\mathrm{NaOH}$ is dissolved in $250\ \text{g}$ of water. What is the molality?", [1.00, 2.50, 4.00, 40.0], lambda v: f"{v:.2f}" if v < 10 else f"{v:.1f}", mol_,
 r"Molality is moles of solute per kilogram of solvent.",
 [r"$n = 10.0 / 40.00 = 0.250$ mol.", r"Solvent: $0.250\ \text{kg}$.", r"$m = 0.250 / 0.250 = 1.00\ \text{mol/kg}$."],
 r"$1.00\ m$", r"$40\ \text{g}$ (one mole) in $1\ \text{kg}$ is the same concentration. ✓", r"Dividing by $250$ instead of $0.250$, or by grams of NaOH instead of moles ($40.0$).", unit=r" $m$")
dT = r(-3 * 1.86 * 0.100, 3)
num("Colligative properties", r"$0.100$ mol of $\mathrm{CaCl_2}$ dissolves in $1.00\ \text{kg}$ of water. Assuming complete dissociation, what is the freezing point? ($K_f = 1.86\ ^\circ\text{C kg/mol}$)", [-0.744, -0.558, -0.372, -0.186], f3, dT,
 r"Freezing-point lowering counts all dissolved particles.",
 [r"$\mathrm{CaCl_2 \to Ca^{2+} + 2Cl^-}$: $i = 3$.", r"$\Delta T_f = i K_f m = 3 \times 1.86 \times 0.100 = 0.558\ ^\circ\text{C}$.", r"Freezing point $-0.558\ ^\circ\text{C}$."],
 r"$-0.558\ ^\circ\text{C}$", r"Real solutions dissociate a little less than this, so a real reading would be slightly above $-0.558$. ✓", r"Ignoring dissociation gives $-0.186\ ^\circ\text{C}$.", unit=r" $^\circ$C")
ratio_ = math.sqrt(mm(O=2) / mm(H=2)); assert abs(ratio_ - 4) < 0.02
num("Effusion", r"At the same temperature and pressure, about how many times faster does hydrogen effuse than oxygen?", [16, 4, 0.25, 0.0625], lambda v: {16: "16", 4: "4", 0.25: r"\tfrac14", 0.0625: r"\tfrac1{16}"}[v], 4,
 r"Graham's law: rate is proportional to $1/\sqrt{M}$.",
 [r"$\dfrac{\text{rate}(\mathrm{H_2})}{\text{rate}(\mathrm{O_2})} = \sqrt{\dfrac{32.00}{2.016}} = \sqrt{15.9} \approx 4$."],
 r"$4$ times", r"Lighter molecules move faster at the same temperature, so the answer must be above 1. ✓", r"Forgetting the square root and answering 16.", unit=" times")
vp = r(0.900 * 23.8, 1)
num("Vapour pressure", r"Pure water has vapour pressure $23.8\ \text{torr}$ at $25\,^\circ\text{C}$. What is the vapour pressure of a solution of a non-volatile solute in which the mole fraction of water is $0.900$?", [2.4, 21.4, 23.8, 26.2], f1, vp,
 r"Raoult's law: $P = x_{\text{solvent}} P^\circ$.",
 [r"$P = 0.900 \times 23.8 = 21.4\ \text{torr}$."],
 r"$21.4\ \text{torr}$", r"A solute lowers the vapour pressure, so the answer must be below $23.8$. ✓", r"Using the solute's mole fraction ($0.100$) gives $2.4$.", unit=" torr")

# ---------- 19-24 Thermodynamics ----------
q = r(50.0 * 4.184 * 25.0 / 1000, 2)
num("Calorimetry", r"How much heat raises $50.0\ \text{g}$ of water from $20.0\,^\circ\text{C}$ to $45.0\,^\circ\text{C}$? ($c = 4.184\ \text{J g}^{-1}\,^\circ\text{C}^{-1}$)", [0.21, 1.25, 5.23, 9.41], f2, q,
 r"$q = m c \Delta T$.",
 [r"$\Delta T = 25.0\ ^\circ\text{C}$.", r"$q = 50.0 \times 4.184 \times 25.0 = 5230\ \text{J} = 5.23\ \text{kJ}$."],
 r"$5.23\ \text{kJ}$", r"About $4.2\ \text{J}$ per gram per degree: $50 \times 25 \times 4.2 \approx 5250\ \text{J}$. ✓", r"Using the final temperature $45.0$ instead of the change gives $9.41\ \text{kJ}$.", unit=" kJ")
dh = -393.5 - (-283.0)
num("Hess's law", r"Given $\mathrm{C(s) + O_2(g) \to CO_2(g)}$, $\Delta H = -393.5\ \text{kJ}$ and $\mathrm{CO(g) + \tfrac12 O_2(g) \to CO_2(g)}$, $\Delta H = -283.0\ \text{kJ}$, what is $\Delta H$ for $\mathrm{C(s) + \tfrac12 O_2(g) \to CO(g)}$?", [-676.5, -110.5, 110.5, 676.5], f1, dh,
 r"Add equations so the unwanted species cancel.",
 [r"Keep the first equation. Reverse the second: $\mathrm{CO_2 \to CO + \tfrac12 O_2}$, $\Delta H = +283.0$.", r"Adding them cancels $\mathrm{CO_2}$ and half the $\mathrm{O_2}$: $\Delta H = -393.5 + 283.0 = -110.5\ \text{kJ}$."],
 r"$-110.5\ \text{kJ}$", r"Burning C to CO and then CO to $\mathrm{CO_2}$ must give the same total: $-110.5 - 283.0 = -393.5$. ✓", r"Adding without reversing gives $-676.5$.", unit=" kJ")
be = (436 + 243) - 2 * 431
num("Bond enthalpies", r"Bond enthalpies: $\mathrm{H{-}H}$ $436$, $\mathrm{Cl{-}Cl}$ $243$, $\mathrm{H{-}Cl}$ $431\ \text{kJ/mol}$. Estimate $\Delta H$ for $\mathrm{H_2(g) + Cl_2(g) \to 2HCl(g)}$.", [-248, -183, 183, 248], f0, be,
 r"$\Delta H \approx$ bonds broken $-$ bonds made.",
 [r"Broken: $436 + 243 = 679\ \text{kJ}$.", r"Made: $2 \times 431 = 862\ \text{kJ}$.", r"$\Delta H = 679 - 862 = -183\ \text{kJ}$."],
 r"$-183\ \text{kJ}$", r"Forming strong H–Cl bonds releases more than breaking the reactants costs, so the reaction is exothermic. ✓", r"Counting only one H–Cl bond gives $+248$.", unit=" kJ")
word("Entropy", r"For which process is $\Delta S$ negative?",
 ["Ice melting", "Salt dissolving in water", "Water evaporating", "Water freezing"], "D",
 r"Entropy falls when particles become more ordered or more restricted.",
 [r"Freezing locks molecules into a crystal: the most ordered of the four.", r"Melting, evaporating and dissolving all spread particles out, so $\Delta S > 0$."],
 "Water freezing", r"Freezing is the reverse of melting, so their entropy changes have opposite signs. ✓", r"Confusing the sign of $\Delta S$ with the sign of $\Delta H$.")
T = r(40e3 / 100, 0)
num("Spontaneity", r"A reaction has $\Delta H = +40\ \text{kJ}$ and $\Delta S = +100\ \text{J/K}$. Above what temperature is it spontaneous?", [0.4, 40, 400, 4000], lambda v: f"{v:g}", T,
 r"$\Delta G = \Delta H - T\Delta S$ turns negative when $T > \Delta H / \Delta S$.",
 [r"Use the same energy units: $\Delta H = 40\,000\ \text{J}$.", r"$T = 40\,000 / 100 = 400\ \text{K}$."],
 r"$400\ \text{K}$", r"At $500\ \text{K}$: $\Delta G = 40\,000 - 50\,000 < 0$. ✓", r"Mixing kJ and J gives $0.4\ \text{K}$.", unit=" K")
g = r(-R_J * 298 * math.log(1.0e-5) / 1000, 1)
num("Free energy and equilibrium", r"For a reaction at $298\ \text{K}$, $K = 1.0\times10^{-5}$. What is $\Delta G^\circ$?", [-28.5, 12.4, 28.5, 65.6], f1, g,
 r"$\Delta G^\circ = -RT\ln K$.",
 [r"$\ln(1.0\times10^{-5}) = -11.51$.", r"$\Delta G^\circ = -8.314 \times 298 \times (-11.51) = +28\,500\ \text{J} = +28.5\ \text{kJ}$."],
 r"$+28.5\ \text{kJ}$", r"$K < 1$ means products are not favoured, so $\Delta G^\circ$ must be positive. ✓", r"Using $\log_{10}$ instead of $\ln$ gives $12.4$.", unit=" kJ")

# ---------- 25-30 Kinetics ----------
th = r(math.log(2) / 0.0231, 1)
num("First-order kinetics", r"A first-order reaction has $k = 0.0231\ \text{min}^{-1}$. What is its half-life?", [15.0, 30.0, 43.3, 60.0], f1, th,
 r"For first order, $t_{1/2} = \ln 2 / k$.",
 [r"$t_{1/2} = 0.693 / 0.0231 = 30.0\ \text{min}$."],
 r"$30.0\ \text{min}$", r"The half-life of a first-order reaction does not depend on the starting amount. ✓", r"Using $1/k$ gives $43.3$.", unit=" min")
num("Half-lives", r"What percentage of a radioactive sample remains after three half-lives?", [12.5, 25.0, 33.3, 37.5], f1, 100 / 8,
 r"Each half-life halves what is left.",
 [r"$100\% \to 50\% \to 25\% \to 12.5\%$."],
 r"$12.5\%$", r"$(1/2)^3 = 1/8$. ✓", r"Subtracting a third each time.", unit="")
P[-1]["choices"] = [f"${v:.1f}\\%$" for v in [12.5, 25.0, 33.3, 37.5]]
word("Rate laws", r"For $\mathrm{A + B \to C}$, doubling $[\mathrm{A}]$ makes the initial rate four times larger, and doubling $[\mathrm{B}]$ leaves it unchanged. What is the rate law?",
 [r"rate $= k[\mathrm{A}][\mathrm{B}]$", r"rate $= k[\mathrm{A}]^2[\mathrm{B}]$", r"rate $= k[\mathrm{A}]$", r"rate $= k[\mathrm{A}]^2$"], "D",
 r"Each order is read from how the rate changes when only that concentration changes.",
 [r"Doubling A multiplies the rate by $4 = 2^2$: second order in A.", r"Doubling B changes nothing: zero order in B."],
 r"rate $= k[\mathrm{A}]^2$", r"$2^2 \times 2^0 = 4$, matching both experiments. ✓", r"Writing the rate law from the balanced equation's coefficients.")
ea = r(R_J * math.log(2) / (1 / 300 - 1 / 310) / 1000, 1)
num("Activation energy", r"The rate constant of a reaction doubles when the temperature rises from $300\ \text{K}$ to $310\ \text{K}$. Estimate the activation energy.", [5.4, 23.3, 53.6, 536], lambda v: f"{v:g}", ea,
 r"Arrhenius: $\ln\dfrac{k_2}{k_1} = \dfrac{E_a}{R}\left(\dfrac1{T_1} - \dfrac1{T_2}\right)$.",
 [r"$\dfrac1{300} - \dfrac1{310} = 1.075\times10^{-4}\ \text{K}^{-1}$.", r"$E_a = \dfrac{8.314 \times \ln 2}{1.075\times10^{-4}} = 53\,600\ \text{J/mol} = 53.6\ \text{kJ/mol}$."],
 r"$53.6\ \text{kJ/mol}$", r"This matches the old rule that many reactions double in rate for a $10\ \text{K}$ rise near room temperature. ✓", r"Using $\log_{10} 2$ instead of $\ln 2$ gives $23.3$.", unit=" kJ/mol")
word("Catalysts", r"What does a catalyst change in a reaction?",
 ["It lowers the activation energy.", r"It makes $\Delta H$ more negative.", "It increases the equilibrium constant.", "It increases the amount of product at equilibrium."], "A",
 r"A catalyst offers a different route between the same reactants and products.",
 [r"The new route has a lower energy barrier, so forward and reverse reactions both speed up.", r"The start and end are unchanged, so $\Delta H$, $K$ and the equilibrium amounts stay the same."],
 "It lowers the activation energy.", r"Equilibrium is reached sooner, but at the same position. ✓", r"Thinking a catalyst pushes the equilibrium towards products.")
word("Rate constants", r"What are the units of the rate constant of a second-order reaction (concentration in $\text{mol/L}$, time in seconds)?",
 [r"$\text{s}^{-1}$", r"$\text{mol L}^{-1}\,\text{s}^{-1}$", r"$\text{L mol}^{-1}\,\text{s}^{-1}$", r"$\text{L}^2\,\text{mol}^{-2}\,\text{s}^{-1}$"], "C",
 r"The rate always has units $\text{mol L}^{-1}\text{s}^{-1}$.",
 [r"rate $= k[\mathrm{A}]^2$, so $k = \text{rate}/[\mathrm{A}]^2$.", r"Units: $\dfrac{\text{mol L}^{-1}\text{s}^{-1}}{\text{mol}^2\text{L}^{-2}} = \text{L mol}^{-1}\text{s}^{-1}$."],
 r"$\text{L mol}^{-1}\,\text{s}^{-1}$", r"First order gives $\text{s}^{-1}$ and third order $\text{L}^2\text{mol}^{-2}\text{s}^{-1}$, so the pattern fits. ✓", r"Giving the units of the rate itself.")

# ---------- 31-36 Equilibrium, acids and bases ----------
word("Equilibrium constants", r"What is the equilibrium expression $K_c$ for $\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}$?",
 [r"$\dfrac{[\mathrm{NH_3}]}{[\mathrm{N_2}][\mathrm{H_2}]}$", r"$\dfrac{2[\mathrm{NH_3}]}{[\mathrm{N_2}]\,3[\mathrm{H_2}]}$", r"$\dfrac{[\mathrm{N_2}][\mathrm{H_2}]^3}{[\mathrm{NH_3}]^2}$", r"$\dfrac{[\mathrm{NH_3}]^2}{[\mathrm{N_2}][\mathrm{H_2}]^3}$"], "D",
 r"Products over reactants, each raised to its coefficient.",
 [r"Product: $[\mathrm{NH_3}]^2$. Reactants: $[\mathrm{N_2}]^1[\mathrm{H_2}]^3$."],
 r"$\dfrac{[\mathrm{NH_3}]^2}{[\mathrm{N_2}][\mathrm{H_2}]^3}$", r"Choice C is the expression for the reverse reaction, $1/K_c$. ✓", r"Multiplying by the coefficients instead of using them as powers.")
num("pH of strong acids", r"What is the pH of $0.010\ \text{M}$ $\mathrm{HCl}$?", [1.00, 2.00, 12.00, 14.00], f2, r(-math.log10(0.010), 2),
 r"A strong acid ionises completely, so $[\mathrm{H^+}]$ equals the acid concentration.",
 [r"$[\mathrm{H^+}] = 1.0\times10^{-2}\ \text{M}$.", r"$\text{pH} = -\log(1.0\times10^{-2}) = 2.00$."],
 r"$2.00$", r"Acids have pH below 7. ✓", r"Giving the pOH-based value $12.00$.")
pha = r(-math.log10(math.sqrt(1.8e-5 * 0.10)), 2)
num("Weak acids", r"What is the pH of $0.10\ \text{M}$ acetic acid? ($K_a = 1.8\times10^{-5}$)", [1.00, 2.87, 4.74, 11.13], f2, pha,
 r"For a weak acid, $[\mathrm{H^+}] \approx \sqrt{K_a C}$ when only a little ionises.",
 [r"$[\mathrm{H^+}] = \sqrt{1.8\times10^{-5} \times 0.10} = 1.34\times10^{-3}\ \text{M}$.", r"$\text{pH} = 2.87$.", r"Check the shortcut: $1.34\times10^{-3}$ is $1.3\%$ of $0.10$, small enough."],
 r"$2.87$", r"Weaker than $0.10\ \text{M}$ HCl (pH 1), but still acidic. ✓", r"Treating it as a strong acid gives pH $1.00$; giving $\text{p}K_a$ gives $4.74$.")
pka = r(-math.log10(1.8e-5), 2)
num("Buffers", r"A solution contains $0.20\ \text{mol}$ of acetic acid and $0.20\ \text{mol}$ of sodium acetate in $1.0\ \text{L}$. What is its pH? ($K_a = 1.8\times10^{-5}$)", [2.37, 4.74, 7.00, 9.26], f2, pka,
 r"Henderson–Hasselbalch: $\text{pH} = \text{p}K_a + \log\dfrac{[\mathrm{A^-}]}{[\mathrm{HA}]}$.",
 [r"Equal amounts make the log term $\log 1 = 0$.", r"$\text{pH} = \text{p}K_a = -\log(1.8\times10^{-5}) = 4.74$."],
 r"$4.74$", r"A buffer with equal acid and base sits exactly at its $\text{p}K_a$. ✓", r"Thinking that equal acid and salt make the solution neutral (pH 7).")
word("Le Chatelier's principle", r"An exothermic reaction is at equilibrium. The temperature is raised. What happens?",
 ["$K$ decreases and the mixture shifts towards reactants.", "$K$ increases and the mixture shifts towards products.", "$K$ stays the same and the mixture shifts towards reactants.", "Nothing changes, because $K$ depends only on concentrations."], "A",
 r"For an exothermic reaction, heat is like a product.",
 [r"Adding heat pushes the equilibrium back towards reactants.", r"Unlike a change of concentration, a change of temperature changes the value of $K$ itself: here $K$ falls."],
 "$K$ decreases and the mixture shifts towards reactants.", r"Van 't Hoff: $\ln K$ falls with $T$ when $\Delta H < 0$. ✓", r"Thinking $K$ is fixed whatever the temperature.")
sol = math.sqrt(1.8e-10)
num("Solubility", r"What is the molar solubility of $\mathrm{AgCl}$ in pure water? ($K_{sp} = 1.8\times10^{-10}$)", [9.0e-11, 1.8e-10, 1.34e-5, 2.68e-5], lambda v: f"{v:.2g}".replace("e-", r"\times10^{-").replace("e", "") + ("}" if "e-" in f"{v:.2g}" else ""), r(sol, 7),
 r"$K_{sp} = [\mathrm{Ag^+}][\mathrm{Cl^-}] = s^2$.",
 [r"$s = \sqrt{1.8\times10^{-10}} = 1.3\times10^{-5}\ \text{M}$."],
 r"$1.3\times10^{-5}\ \text{M}$", r"$(1.34\times10^{-5})^2 = 1.8\times10^{-10}$. ✓", r"Giving $K_{sp}$ itself, or halving it.", unit=" M")
P[-1]["solution"]["steps"][0] = r"$s = \sqrt{1.8\times10^{-10}} = 1.34\times10^{-5}\ \text{M}$."
P[-1]["choices"] = [r"$9.0\times10^{-11}$ M", r"$1.8\times10^{-10}$ M", r"$1.34\times10^{-5}$ M", r"$2.68\times10^{-5}$ M"]

# ---------- 37-42 Redox and electrochemistry ----------
ox = (2 * 7 - 2 * 1) / 2; assert ox == 6
num("Oxidation numbers", r"What is the oxidation number of chromium in $\mathrm{K_2Cr_2O_7}$?", [3, 4, 6, 7], lambda v: f"+{v}", 6,
 r"The oxidation numbers in a neutral compound add to zero.",
 [r"K is $+1$ (two of them: $+2$) and O is $-2$ (seven: $-14$).", r"The two Cr atoms make up $+12$, so each is $+6$."],
 r"$+6$", r"$2(+1) + 2(+6) + 7(-2) = 0$. ✓", r"Leaving out the two potassium ions gives $+7$.")
word("Redox", r"In $\mathrm{Zn(s) + Cu^{2+}(aq) \to Zn^{2+}(aq) + Cu(s)}$, which species is oxidised?",
 [r"$\mathrm{Cu^{2+}}$", r"$\mathrm{Cu}$", r"$\mathrm{Zn^{2+}}$", r"$\mathrm{Zn}$"], "D",
 r"Oxidation is loss of electrons: the oxidation number goes up.",
 [r"Zn goes from $0$ to $+2$: it loses electrons, so it is oxidised.", r"$\mathrm{Cu^{2+}}$ goes from $+2$ to $0$: it is reduced."],
 r"$\mathrm{Zn}$", r"Zn is the reducing agent and $\mathrm{Cu^{2+}}$ the oxidising agent. ✓", r"Naming the oxidising agent instead of the species oxidised.")
num("Cell potentials", r"Given $E^\circ(\mathrm{Cu^{2+}/Cu}) = +0.34\ \text{V}$ and $E^\circ(\mathrm{Zn^{2+}/Zn}) = -0.76\ \text{V}$, what is $E^\circ$ for the zinc–copper cell?", [-1.10, -0.42, 0.42, 1.10], f2, r(0.34 - (-0.76), 2),
 r"$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$.",
 [r"Copper has the higher potential, so it is reduced (cathode); zinc is the anode.", r"$E^\circ = 0.34 - (-0.76) = 1.10\ \text{V}$."],
 r"$1.10\ \text{V}$", r"A working (galvanic) cell must have positive $E^\circ$. ✓", r"Adding the two values gives $-0.42$.", unit=" V")
cu = r(2.00 * 965 / FARADAY / 2 * M["Cu"], 3)
num("Electrolysis", r"A current of $2.00\ \text{A}$ passes through copper(II) sulfate solution for $965\ \text{s}$. What mass of copper is deposited?", [0.0636, 0.318, 0.636, 1.27], lambda v: f"{v:.3g}", cu,
 r"Charge gives moles of electrons; each $\mathrm{Cu^{2+}}$ needs two.",
 [r"$Q = It = 2.00 \times 965 = 1930\ \text{C}$.", r"Electrons: $1930/96\,485 = 0.0200$ mol, so copper: $0.0100$ mol.", r"Mass: $0.0100 \times 63.55 = 0.636\ \text{g}$."],
 r"$0.636\ \text{g}$", r"Working backwards: $0.636\ \text{g}$ is $0.0100$ mol of Cu, which needs $0.0200 \times 96\,485 = 1930\ \text{C}$. ✓", r"Forgetting the 2 electrons per ion gives $1.27\ \text{g}$.", unit=" g")
dg = r(-2 * FARADAY * 1.10 / 1000, 0)
num("Free energy of cells", r"What is $\Delta G^\circ$ for $\mathrm{Zn + Cu^{2+} \to Zn^{2+} + Cu}$, $E^\circ = 1.10\ \text{V}$?", [-212, -106, 106, 212], f0, dg,
 r"$\Delta G^\circ = -nFE^\circ$.",
 [r"Two electrons move: $n = 2$.", r"$\Delta G^\circ = -2 \times 96\,485 \times 1.10 = -212\,000\ \text{J} = -212\ \text{kJ}$."],
 r"$-212\ \text{kJ}$", r"Positive $E^\circ$ goes with negative $\Delta G^\circ$: spontaneous. ✓", r"Using $n = 1$ gives $-106$.", unit=" kJ")
# MnO4- + 8H+ + 5e- -> Mn2+ + 4H2O ; Fe2+ -> Fe3+ + e-
num("Balancing redox", r"In acid, permanganate oxidises iron(II): $\mathrm{MnO_4^- + Fe^{2+} \to Mn^{2+} + Fe^{3+}}$ (unbalanced). How many $\mathrm{Fe^{2+}}$ ions react with each $\mathrm{MnO_4^-}$?", [1, 2, 3, 5], f0, 7 - 2,
 r"Electrons lost must equal electrons gained.",
 [r"Mn goes from $+7$ to $+2$: it gains $5$ electrons.", r"Each $\mathrm{Fe^{2+}}$ loses $1$ electron, so $5$ are needed."],
 r"$5$", r"Balanced: $\mathrm{MnO_4^- + 5Fe^{2+} + 8H^+ \to Mn^{2+} + 5Fe^{3+} + 4H_2O}$; charge $+17$ on both sides. ✓", r"Balancing atoms only, which gives 1.")

# ---------- 43-48 Atomic structure and periodicity ----------
num("Ions", r"How many electrons does an $\mathrm{Fe^{3+}}$ ion have? (Fe has atomic number $26$.)", [23, 26, 29, 56], f0, 26 - 3,
 r"A positive charge means electrons were removed.",
 [r"Neutral Fe has $26$ electrons; a $3+$ ion has lost $3$: $23$."],
 r"$23$", r"Protons $26$, electrons $23$: charge $+3$. ✓", r"Adding the 3 electrons gives 29.")
word("Electron configurations", r"What is the ground-state electron configuration of chromium (Z = 24)?",
 [r"$[\mathrm{Ar}]\,3d^4 4s^2$", r"$[\mathrm{Ar}]\,3d^6$", r"$[\mathrm{Ar}]\,4s^2 4p^4$", r"$[\mathrm{Ar}]\,3d^5 4s^1$"], "D",
 r"A half-filled d subshell is especially stable.",
 [r"The simple filling rule predicts $3d^4 4s^2$.", r"Moving one 4s electron into 3d gives six unpaired electrons and a half-filled $3d^5$, which is lower in energy."],
 r"$[\mathrm{Ar}]\,3d^5 4s^1$", r"Copper is the other famous exception: $[\mathrm{Ar}]\,3d^{10}4s^1$. ✓", r"Trusting the simple filling order for Cr.")
rad = {"Na": 186, "Mg": 160, "Cl": 99, "K": 227}; assert max(rad, key=rad.get) == "K"
word("Periodic trends", r"Which atom has the largest radius?", ["Na", "Mg", "K", "Cl"], "C",
 r"Radius grows down a group and shrinks across a period.",
 [r"K is below Na, with an extra electron shell.", r"Across period 3, Na > Mg > Cl as the nuclear charge pulls harder."],
 "K", r"Metallic radii: K $227$, Na $186$, Mg $160$ pm; Cl about $99$ pm. ✓", r"Choosing Cl because it has the most electrons in period 3.")
ie = {"B": 801, "C": 1086, "N": 1402, "O": 1314}; assert max(ie, key=ie.get) == "N"
word("Ionisation energy", r"Which atom has the highest first ionisation energy?", ["B", "C", "O", "N"], "D",
 r"Ionisation energy rises across a period, with two small dips.",
 [r"From B to N the rise is steady.", r"O is lower than N: oxygen's fourth p electron is paired, and the repulsion makes it easier to remove."],
 "N", r"First ionisation energies (kJ/mol): B $801$, C $1086$, N $1402$, O $1314$. ✓", r"Following the general trend and picking O.")
num("Hund's rule", r"How many unpaired electrons does a ground-state oxygen atom have?", [0, 2, 4, 6], f0, 2,
 r"Fill degenerate orbitals singly before pairing.",
 [r"O: $1s^2 2s^2 2p^4$.", r"Three 2p orbitals take one electron each, then the fourth pairs up: $\uparrow\downarrow\ \uparrow\ \uparrow$.", r"Two unpaired electrons."],
 r"$2$", r"This is why oxygen atoms are paramagnetic. ✓", r"Counting all four 2p electrons.")
E = h * c / 500e-9; assert abs(E - 3.97e-19) < 0.01e-19
num("Photons", r"What is the energy of one photon of light with wavelength $500\ \text{nm}$? ($h = 6.626\times10^{-34}\ \text{J s}$, $c = 2.998\times10^8\ \text{m/s}$)", [3.97e-9, 1.99, 3.97, 7.95], lambda v: "", r(E * 1e19, 2),
 r"$E = hc/\lambda$, with $\lambda$ in metres.",
 [r"$\lambda = 500\ \text{nm} = 5.00\times10^{-7}\ \text{m}$.", r"$E = \dfrac{6.626\times10^{-34} \times 2.998\times10^8}{5.00\times10^{-7}} = 3.97\times10^{-19}\ \text{J}$."],
 r"$3.97\times10^{-19}\ \text{J}$", r"Visible photons carry a few times $10^{-19}\ \text{J}$, about $2.5\ \text{eV}$. ✓", r"Leaving the wavelength in nanometres gives $3.97\times10^{-28}$.")
P[-1]["choices"] = [r"$3.97\times10^{-28}$ J", r"$1.99\times10^{-19}$ J", r"$3.97\times10^{-19}$ J", r"$7.95\times10^{-19}$ J"]

# ---------- 49-54 Bonding and structure ----------
word("Molecular shape", r"What is the shape of an ammonia molecule, $\mathrm{NH_3}$?", ["trigonal pyramidal", "trigonal planar", "T-shaped", "tetrahedral"], "A",
 r"Count electron domains, then look only at the atoms.",
 [r"N has three bonds and one lone pair: four domains, arranged tetrahedrally.", r"The atoms sit at three corners of the tetrahedron with N on top: a trigonal pyramid."],
 "trigonal pyramidal", r"The H–N–H angle is about $107^\circ$, a little under $109.5^\circ$ because the lone pair pushes harder. ✓", r"Naming the electron-domain shape (tetrahedral) instead of the molecular shape.")
word("Hybridisation", r"What is the hybridisation of the carbon atom in $\mathrm{CO_2}$?", [r"$sp$", r"$sp^2$", r"$sp^3$", r"$sp^3d$"], "A",
 r"Count σ-bonded atoms plus lone pairs on carbon.",
 [r"O=C=O: carbon makes two σ bonds and has no lone pairs: two domains.", r"Two domains need two hybrid orbitals: $sp$. The two π bonds use the leftover p orbitals."],
 r"$sp$", r"Two domains means a linear molecule, and $\mathrm{CO_2}$ is linear. ✓", r"Counting the double bonds as two domains each.")
word("Polarity", r"Which molecule is polar?", [r"$\mathrm{H_2O}$", r"$\mathrm{CO_2}$", r"$\mathrm{CH_4}$", r"$\mathrm{BF_3}$"], "A",
 r"A molecule is polar if its bond dipoles do not cancel.",
 [r"$\mathrm{CO_2}$ (linear), $\mathrm{CH_4}$ (tetrahedral) and $\mathrm{BF_3}$ (trigonal planar) are symmetric, so their dipoles cancel.", r"$\mathrm{H_2O}$ is bent, so its two O–H dipoles add up."],
 r"$\mathrm{H_2O}$", r"Water's dipole moment is about $1.85\ \text{D}$. ✓", r"Picking $\mathrm{CO_2}$ because its C=O bonds are polar.")
sig = 4 + 3; pi = 2 + 1
word("σ and π bonds", r"How many σ bonds and π bonds are in $\mathrm{HC{\equiv}C{-}CH{=}CH_2}$?",
 [r"$4\ \sigma,\ 3\ \pi$", r"$7\ \sigma,\ 3\ \pi$", r"$7\ \sigma,\ 2\ \pi$", r"$10\ \sigma,\ 3\ \pi$"], "B" if (sig, pi) == (7, 3) else "X",
 r"Every bond has one σ; a double bond adds one π, a triple bond adds two.",
 [r"C–H bonds: $1 + 1 + 2 = 4$ σ.", r"C–C bonds: triple, single and double: $3$ σ, plus $2 + 1 = 3$ π.", r"Total: $7$ σ and $3$ π."],
 r"$7\ \sigma,\ 3\ \pi$", r"$\mathrm{C_4H_4}$ has $8$ atoms joined in a tree, so $7$ σ bonds. ✓", r"Counting a triple bond as three σ bonds.")
num("Molecular orbitals", r"What is the bond order of the superoxide ion, $\mathrm{O_2^-}$?", [1, 1.5, 2, 2.5], lambda v: f"{v:g}", (8 - 5) / 2,
 r"Bond order $= \tfrac12$(bonding $-$ antibonding electrons) in the valence MOs.",
 [r"$\mathrm{O_2}$ has $8$ bonding and $4$ antibonding valence electrons: order $2$.", r"The extra electron in $\mathrm{O_2^-}$ goes into a $\pi^*$ orbital: $\tfrac12(8 - 5) = 1.5$."],
 r"$1.5$", r"$\mathrm{O_2^-}$ has a longer bond than $\mathrm{O_2}$ and shorter than peroxide (order 1). ✓", r"Adding the electron to a bonding orbital gives $2.5$.")
num("Formal charge", r"In any Lewis structure of the nitrate ion, $\mathrm{NO_3^-}$, what is the formal charge on nitrogen?", [-1, 0, 1, 2], lambda v: f"{v:+d}" if v else "0", 5 - 0 - 4,
 r"Formal charge $=$ valence electrons $-$ non-bonding electrons $-$ bonds.",
 [r"N has one double bond and two single bonds: $4$ bonds, no lone pairs.", r"$5 - 0 - 4 = +1$."],
 r"$+1$", r"O charges: $0, -1, -1$; with N's $+1$ the total is $-1$, the ion's charge. ✓", r"Giving the ion's overall charge to nitrogen.")

# ---------- 55-60 Organic and biochemistry ----------
num("Isomers", r"How many structural isomers have the formula $\mathrm{C_5H_{12}}$?", [3, 4, 5, 6], f0, 3,
 r"List the longest chain first, then shorten it by one carbon at a time.",
 [r"Five in a row: pentane.", r"Four in a row with one branch: 2-methylbutane (a branch on C3 is the same molecule).", r"Three in a row with two branches: 2,2-dimethylpropane."],
 r"$3$", r"No other arrangement is new: each is a redrawing of one of these. ✓", r"Counting 3-methylbutane as new: it is 2-methylbutane numbered from the other end.")
word("Naming organic compounds", r"What is the systematic name of $\mathrm{CH_3CH(CH_3)CH_2OH}$?",
 ["butan-1-ol", "butan-2-ol", "2-methylpropan-1-ol", "2-methylpropan-2-ol"], "C",
 r"Find the longest chain that holds the OH group, and give OH the lowest number.",
 [r"The chain with OH has three carbons: propanol, with OH on C1.", r"A methyl group sits on C2: 2-methylpropan-1-ol."],
 "2-methylpropan-1-ol", r"Its formula is $\mathrm{C_4H_{10}O}$, an isomer of the butanols. ✓", r"Counting four carbons in a row through the branch.")
word("Functional groups", r"A carboxylic acid reacts with an alcohol, with an acid catalyst. What kind of compound forms?",
 ["an ester", "an ether", "an amide", "an aldehyde"], "A",
 r"This is a condensation: water is lost between the acid and the alcohol.",
 [r"$\mathrm{RCOOH + R'OH \rightleftharpoons RCOOR' + H_2O}$.", r"The $-\mathrm{COO}-$ link is the ester group."],
 "an ester", r"Esters give many fruits their smell. ✓", r"Choosing an ether, which has no C=O group.")
word("Chirality", r"Which molecule is chiral?", ["butan-2-ol", "propan-2-ol", "2-methylpropan-2-ol", "ethanol"], "A",
 r"Look for a carbon with four different groups.",
 [r"In butan-2-ol, C2 carries H, OH, $\mathrm{CH_3}$ and $\mathrm{C_2H_5}$: four different groups.", r"The others have no such carbon (propan-2-ol's C2 has two methyl groups)."],
 "butan-2-ol", r"Butan-2-ol has two mirror-image forms. ✓", r"Choosing propan-2-ol because its OH is on a middle carbon.")
word("Addition reactions", r"What is the main product when HBr adds to propene, $\mathrm{CH_3CH{=}CH_2}$?",
 ["1-bromopropane", "1,2-dibromopropane", "propan-2-ol", "2-bromopropane"], "D",
 r"Markovnikov's rule: H adds to the carbon that already has more H atoms.",
 [r"$\mathrm{H^+}$ adds to the end carbon, giving the more stable secondary carbocation on C2.", r"$\mathrm{Br^-}$ then bonds to C2: 2-bromopropane."],
 "2-bromopropane", r"A secondary carbocation is more stable than a primary one, which explains the rule. ✓", r"Adding H to the middle carbon gives the minor product, 1-bromopropane.")
import itertools
trip = len(set(itertools.permutations(["Gly", "Ala", "Ser"]))); assert trip == 6
num("Biochemistry", r"How many different tripeptides can be made from glycine, alanine and serine if each is used exactly once?", [1, 3, 6, 9], f0, trip,
 r"A peptide has a direction (from the N-terminus to the C-terminus), so order matters.",
 [r"Choose the first residue (3 ways), the second (2), the third (1).", r"$3 \times 2 \times 1 = 6$."],
 r"$6$", r"Gly-Ala-Ser and Ser-Ala-Gly are different molecules: their free amino and carboxyl ends differ. ✓", r"Treating the chain as having no direction gives 3.")

assert len(P) == 60, len(P)
letters = "".join(p["answer"] for p in P)
paper = {
 "id": "usnco-mock-1", "competition": "usnco", "title": "USNCO Local Mock 1",
 "description": "60 original chemistry questions in 110 minutes, covering the ten areas of the local exam, from lab work to organic chemistry.",
 "minutes": 110,
 "instructions": [
  "60 questions, 110 minutes. Each has four choices and one correct or best answer.",
  "1 point for each correct answer, no penalty for a wrong one, so answer every question.",
  "A non-programmable calculator is allowed.",
  r"Data: molar masses (g/mol) H $1.008$, He $4.003$, C $12.01$, N $14.01$, O $16.00$, Na $22.99$, Mg $24.31$, Cl $35.45$, Ca $40.08$, Cu $63.55$.",
  r"Constants: $R = 8.314\ \text{J mol}^{-1}\text{K}^{-1} = 0.08206\ \text{L atm mol}^{-1}\text{K}^{-1}$, $F = 96\,485\ \text{C/mol}$, $0\,^\circ\text{C} = 273.15\ \text{K}$, $c_{\text{water}} = 4.184\ \text{J g}^{-1}\,^\circ\text{C}^{-1}$.",
 ],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
save("content/mocks/chemistry/usnco-mock-1.json", paper)
print("USNCO letters", letters, {L: letters.count(L) for L in "ABCD"})
