"""IBO Mock 1, Theory A: 21 original true/false questions, four statements each.
Every number used to decide a statement is computed here and asserted."""
import math
from common import save

Q = []
def tf(topic, stem, items, idea, steps, check, trap):
    assert len(items) == 4 and len(steps) == 4
    ans = "".join("T" if v else "F" for _, v in items)
    for (s, v), st in zip(items, steps):
        assert st.startswith(("True", "False")) and st.startswith("True") == v, (topic, st[:30])
    Q.append({"n": len(Q) + 1, "type": "tf", "topic": topic, "statement": stem, "items": [s for s, _ in items], "answer": ans,
              "solution": {"idea": idea, "steps": [f"{'ABCD'[i]}. {st}" for i, st in enumerate(steps)], "answer": " ".join(ans), "check": check, "trap": trap}})

tf("Membrane transport",
   "Ouabain is a drug that blocks the Na$^+$/K$^+$-ATPase of animal cells. Consider an intestinal epithelial cell treated with ouabain.",
   [("Each cycle of the working pump moves 3 Na$^+$ out of the cell and 2 K$^+$ into it, using one ATP.", True),
    ("Over the following minutes, the Na$^+$ concentration inside the treated cell rises.", True),
    ("Glucose uptake through the Na$^+$-glucose symporter (SGLT1) speeds up after the drug is added.", False),
    ("The pump moves no net charge across the membrane.", False)],
   "The pump builds the Na$^+$ gradient that other transporters spend. Block the pump and the gradient slowly runs down.",
   ["True. This 3:2 ratio per ATP is the standard stoichiometry.",
    "True. Na$^+$ keeps leaking in through channels and symporters but is no longer pumped out.",
    "False. SGLT1 uses the inward Na$^+$ gradient to drag glucose in. As the gradient shrinks, glucose uptake slows.",
    "False. Three positive charges leave for every two that enter, so the pump is electrogenic and adds a little to the negative resting potential."],
   "Every effect follows from one fact: the Na$^+$ gradient is the cell's battery, and ouabain stops it recharging.",
   "Thinking secondary active transport needs ATP directly. It needs the gradient, which only the pump builds.")

Vm, Km, I, Ki = 120.0, 4.0, 2.0, 1.0
v = lambda S, km=Km: Vm * S / (km + S)
Kapp = Km * (1 + I / Ki)
assert v(4) == 60 and Kapp == 12 and v(12, Kapp) == 60
tf("Enzyme kinetics",
   "An enzyme follows Michaelis–Menten kinetics with $V_{max} = 120\\ \\mu\\text{mol/min}$ and $K_m = 4\\ \\text{mM}$. A competitive inhibitor is added at $[I] = 2\\ \\text{mM}$; its inhibition constant is $K_i = 1\\ \\text{mM}$.",
   [("Without inhibitor, the rate at $[S] = 4\\ \\text{mM}$ is $60\\ \\mu\\text{mol/min}$.", True),
    ("With the inhibitor, $V_{max}$ falls to $40\\ \\mu\\text{mol/min}$.", False),
    ("With the inhibitor, the rate at $[S] = 12\\ \\text{mM}$ is $60\\ \\mu\\text{mol/min}$.", True),
    ("On a Lineweaver–Burk plot, the lines with and without the inhibitor cross the $1/v$ axis at different points.", False)],
   "A competitive inhibitor competes for the active site, so enough substrate can still outcompete it: $V_{max}$ stays the same and the apparent $K_m$ grows by the factor $1 + [I]/K_i$.",
   ["True. At $[S] = K_m$ the rate is half of $V_{max}$: $120 \\times 4/8 = 60$.",
    "False. Competitive inhibition leaves $V_{max}$ unchanged at 120.",
    f"True. Apparent $K_m = 4 \\times (1 + 2/1) = {Kapp:.0f}\\ \\text{{mM}}$, so at $[S] = 12$ the rate is again half of $V_{{max}}$, which is 60.",
    "False. The $1/v$ intercept is $1/V_{max}$, which is the same for both lines, so they meet on that axis."],
   "Statements A and C give the same rate, as they should: in each case $[S]$ equals the (apparent) $K_m$.",
   "Mixing up competitive inhibition (same $V_{max}$, larger $K_m$) with non-competitive inhibition (smaller $V_{max}$, same $K_m$).")

tf("Cellular respiration",
   "Isolated mitochondria are respiring on succinate with ADP and phosphate present. Oligomycin blocks the proton channel of ATP synthase. 2,4-Dinitrophenol (DNP) carries protons across the inner membrane.",
   [("DNP lowers the number of ATP made per O$_2$ consumed.", True),
    ("Adding DNP to these mitochondria makes their O$_2$ consumption fall.", False),
    ("Adding oligomycin makes O$_2$ consumption fall.", True),
    ("If DNP is added after oligomycin, O$_2$ consumption stays low.", False)],
   "Electron transport and ATP synthesis are linked only through the proton gradient. Anything that stops protons flowing back slows the electron transport chain; anything that lets them leak back speeds it up.",
   ["True. Protons return through DNP instead of ATP synthase, so the energy is lost as heat.",
    "False. DNP drains the gradient, the chain is no longer held back by it, and O$_2$ use rises.",
    "True. With ATP synthase blocked the gradient builds up and pushes back on the pumps, so electron flow slows.",
    "False. DNP gives the protons another way back, so the gradient falls and O$_2$ consumption rises again, even with ATP synthase blocked."],
   "This oligomycin-then-uncoupler sequence is the classic test that shows respiration is controlled by the proton gradient.",
   "Thinking an uncoupler 'inhibits respiration'. It inhibits ATP synthesis but makes respiration run faster.")

tf("Photosynthesis",
   "Maize is a C$_4$ plant, wheat is a C$_3$ plant and pineapple is a CAM plant.",
   [("In maize, PEP carboxylase fixes CO$_2$ in the mesophyll cells.", True),
    ("In maize, most of the Rubisco is in the mesophyll cells.", False),
    ("Pineapple opens its stomata mainly at night.", True),
    ("On a hot day, photorespiration is greater in maize than in wheat.", False)],
   "C$_4$ and CAM plants both fix CO$_2$ first with PEP carboxylase and then release it to Rubisco. C$_4$ separates the two steps in space (two cell types), CAM in time (night and day).",
   ["True. PEP carboxylase makes a four-carbon acid in the mesophyll.",
    "False. Rubisco sits mainly in the bundle sheath cells, where the four-carbon acid releases CO$_2$.",
    "True. CAM plants take in CO$_2$ at night, when less water is lost, and store it as malic acid.",
    "False. The high CO$_2$ around Rubisco in maize keeps photorespiration low. Wheat suffers more in heat."],
   "The C$_4$ pathway is a CO$_2$ pump that exists to beat photorespiration, so D has to be false.",
   "Putting Rubisco in the mesophyll of C$_4$ plants, where it sits in C$_3$ plants.")

ys, yp, yo = -0.8, 0.3, -0.7
assert abs((ys + yp) + 0.5) < 1e-9 and abs((yo - ys) - 0.1) < 1e-9
tf("Plant water relations",
   "A plant cell has a solute potential of $-0.8\\ \\text{MPa}$ and a pressure potential of $+0.3\\ \\text{MPa}$. It is placed in a sucrose solution whose water potential is $-0.7\\ \\text{MPa}$.",
   [("The water potential of the cell is $-0.5\\ \\text{MPa}$.", True),
    ("Water moves into the cell.", False),
    ("If the solute potential of the cell stays at $-0.8\\ \\text{MPa}$, the cell reaches equilibrium when its pressure potential is $+0.1\\ \\text{MPa}$.", True),
    ("Pure water at atmospheric pressure has a water potential of $-0.1\\ \\text{MPa}$.", False)],
   "Water potential is solute potential plus pressure potential, and water always moves toward the lower (more negative) water potential.",
   ["True. $-0.8 + 0.3 = -0.5\\ \\text{MPa}$.",
    "False. The solution ($-0.7$) is lower than the cell ($-0.5$), so water leaves the cell.",
    "True. Equilibrium needs $-0.8 + \\psi_p = -0.7$, so $\\psi_p = +0.1\\ \\text{MPa}$: the cell loses some turgor but does not plasmolyse.",
    "False. Pure water at atmospheric pressure is defined as $0\\ \\text{MPa}$."],
   "In C the cell's water potential equals the solution's, $-0.7\\ \\text{MPa}$, so nothing more moves.",
   "Comparing solute potentials only and forgetting the pressure potential of the wall.")

tf("Plant hormones",
   "These statements are about plant hormones.",
   [("Auxin moves from the shoot tip toward the base, helped by PIN efflux carriers.", True),
    ("Abscisic acid makes stomata open when the soil is dry.", False),
    ("Gibberellin from the embryo makes the aleurone layer of barley grains produce α-amylase.", True),
    ("Ethylene delays the ripening of fruits such as bananas and tomatoes.", False)],
   "Match each hormone with its best-known job: auxin for polar growth signals, ABA for stress and closing stomata, gibberellin for germination and stem growth, ethylene for ripening.",
   ["True. This polar transport depends on where the PIN proteins sit in the cell membrane.",
    "False. ABA closes stomata to save water.",
    "True. The enzyme then breaks down starch in the endosperm to feed the seedling.",
    "False. Ethylene triggers ripening in these climacteric fruits, which is why one ripe banana speeds up the others."],
   "Each false statement reverses the hormone's real effect, a common way olympiad items are built.",
   "Remembering the hormone but not the direction of its effect.")

HR, EDV, ESV = 70, 120, 50
SV = EDV - ESV; CO = SV * HR / 1000; EF = SV / EDV
assert SV == 70 and abs(CO - 4.9) < 1e-9 and round(EF * 100) == 58
tf("Heart physiology",
   "A resting adult has a heart rate of 70 beats per minute. The left ventricle holds 120 mL at the end of filling (end-diastolic volume) and 50 mL at the end of ejection (end-systolic volume).",
   [("The stroke volume is 70 mL.", True),
    ("The cardiac output is 8.4 L/min.", False),
    ("The ejection fraction is about 58%.", True),
    ("During isovolumetric relaxation the aortic valve is open.", False)],
   "Stroke volume is what the ventricle pushes out per beat; cardiac output is stroke volume times heart rate.",
   ["True. $120 - 50 = 70\\ \\text{mL}$.",
    f"False. $70\\ \\text{{mL}} \\times 70\\ \\text{{/min}} = {CO:.1f}\\ \\text{{L/min}}$. The 8.4 comes from wrongly using the end-diastolic volume.",
    f"True. $70/120 = {EF:.2f}$, about 58%.",
    "False. 'Isovolumetric' means the volume does not change, so all four valves are closed."],
   "4.9 L/min is a normal resting cardiac output, which supports the numbers.",
   "Multiplying the end-diastolic volume by the heart rate instead of the stroke volume.")

EK = lambda o, i: 61.5 * math.log10(o / i)
assert round(EK(5, 140)) == -89 and round(EK(20, 140)) == -52
tf("Nerve physiology",
   "A neuron at 37 °C has 140 mM K$^+$ inside and 5 mM K$^+$ outside. At this temperature $E = 61.5\\ \\text{mV} \\times \\log_{10}(c_{out}/c_{in})$ for a monovalent cation.",
   [("The equilibrium potential for K$^+$ is about $-89\\ \\text{mV}$.", True),
    ("Raising the outside K$^+$ to 20 mM makes $E_K$ more negative.", False),
    ("During the rising phase of the action potential, voltage-gated Na$^+$ channels are open.", True),
    ("A myelinated axon conducts more slowly than an unmyelinated axon of the same diameter.", False)],
   "The Nernst equation gives the voltage that exactly balances a concentration gradient; the action potential is driven by Na$^+$ flowing in, then K$^+$ flowing out.",
   [f"True. $61.5 \\log_{{10}}(5/140) = {EK(5, 140):.0f}\\ \\text{{mV}}$.",
    f"False. $61.5 \\log_{{10}}(20/140) = {EK(20, 140):.0f}\\ \\text{{mV}}$, which is less negative: the cell depolarises.",
    "True. Na$^+$ rushes in through them and drives the membrane toward $E_{Na}$.",
    "False. Myelin makes conduction faster, because the signal jumps from node to node (saltatory conduction)."],
   "B explains why high blood K$^+$ is dangerous: it depolarises heart and nerve cells.",
   "Getting the ratio upside down in the Nernst equation, which flips the sign.")

tf("Kidney",
   "These statements are about the human nephron.",
   [("Most of the filtered Na$^+$ is reabsorbed in the proximal tubule.", True),
    ("ADH makes the urine more dilute by putting aquaporins into the collecting duct.", False),
    ("Glucose appears in the urine when the filtered load exceeds the transport maximum of the proximal tubule.", True),
    ("Aldosterone increases Na$^+$ reabsorption and K$^+$ secretion in the distal nephron.", True)],
   "The proximal tubule does the bulk work; hormones fine-tune the end of the nephron.",
   ["True. About two thirds of filtered Na$^+$ and water are taken back there.",
    "False. Aquaporins let water leave the collecting duct, so the urine becomes more concentrated.",
    "True. This is why untreated diabetes causes glucose in the urine.",
    "True. Aldosterone acts on principal cells of the distal tubule and collecting duct."],
   "In B the mechanism (aquaporins) is right but the result is reversed.",
   "Accepting a statement because one half of it is right. Check every part.")

tf("Immunology",
   "These statements are about adaptive immunity.",
   [("MHC class I molecules present peptides to CD8$^+$ T cells.", True),
    ("Plasma cells carry large amounts of antibody on their surface and are the main antigen-presenting cells.", False),
    ("Memory B cells make a second response to the same antigen faster and larger.", True),
    ("Class switching changes the variable region of an antibody.", False)],
   "Class I goes with CD8 (killer T cells), class II with CD4 (helper T cells). Class switching swaps the constant region and keeps the antigen-binding site.",
   ["True. Nearly all nucleated cells show class I, so killer T cells can check any of them.",
    "False. Plasma cells secrete antibody and have little on their surface. Dendritic cells are the main antigen-presenting cells.",
    "True. This is the basis of vaccine boosters.",
    "False. Only the constant (heavy chain) region changes, for example IgM to IgG, so the antibody still binds the same antigen."],
   "The rule of 8: CD8 × class I = 8, CD4 × class II = 8.",
   "Thinking class switching changes what the antibody recognises.")

n_tot = 1000; rec = 85 + 85
assert rec / n_tot == 0.17
tf("Linkage",
   "A plant heterozygous for two genes (A/a and B/b) is crossed with an aabb plant. The 1000 offspring are: AB 420, ab 410, Ab 85, aB 85 (letters show the alleles received from the heterozygous parent).",
   [("The two genes are linked.", True),
    ("The genes are about 17 map units (cM) apart.", True),
    ("In the heterozygous parent the alleles were arranged Ab/aB (repulsion).", False),
    ("If the genes were unlinked, about 250 offspring of each class would be expected.", True)],
   "In a testcross the two largest classes show the parental chromosomes; the two smallest are recombinants.",
   ["True. Independent assortment would give four equal classes; here two classes dominate.",
    "True. Recombinants $= (85 + 85)/1000 = 17\\%$, so 17 cM.",
    "False. The common classes are AB and ab, so the parent carried AB/ab (coupling).",
    "True. Unlinked genes give 1:1:1:1, which is 250 each out of 1000."],
   "The recombinant frequency, 17%, is below 50%, as it must be for linked genes.",
   "Reading the parental arrangement from the rare classes instead of the common ones.")

tf("Pedigree genetics",
   "Haemophilia A is X-linked recessive. A woman who is a carrier has children with an unaffected man.",
   [("The chance that a son is affected is 1/2.", True),
    ("The chance that a daughter is affected is 1/4.", False),
    ("The chance that their first child is a carrier daughter is 1/4.", True),
    ("If a man is affected, all his sons inherit the allele from him.", False)],
   "A son gets his only X from his mother; a daughter gets one X from each parent.",
   ["True. A son gets either the mother's normal or her mutant X, with equal chance.",
    "False. A daughter always gets the father's normal X, so she cannot be affected (she is a carrier with chance 1/2).",
    "True. $P(\\text{girl}) \\times P(\\text{carrier} \\mid \\text{girl}) = 1/2 \\times 1/2 = 1/4$.",
    "False. A father gives his sons his Y chromosome, never his X."],
   "C and B together: half of daughters are carriers, none are affected.",
   "Confusing 'probability a son is affected' (1/2) with 'probability a child is an affected son' (1/4).")

q2, N = 0.09, 10000
q = math.sqrt(q2); p = 1 - q; het = 2 * p * q * N; q1 = q / (1 + q)
assert abs(q - 0.3) < 1e-9 and round(het) == 4200 and abs(q1 - 0.2308) < 1e-3
tf("Population genetics",
   "In a population of 10,000 in Hardy–Weinberg equilibrium, 9% of individuals show a recessive phenotype (genotype aa).",
   [("The frequency of allele a is 0.3.", True),
    ("About 4200 individuals are expected to be heterozygous.", True),
    ("If every aa individual fails to reproduce for one generation, the frequency of a in the next generation is about 0.23.", True),
    ("Hardy–Weinberg equilibrium needs a small population, so that chance can act.", False)],
   "The recessive phenotype gives $q^2$ directly. Everything else follows from $p + q = 1$.",
   ["True. $q = \\sqrt{0.09} = 0.3$.",
    f"True. $2pq \\times 10\\,000 = 2 \\times 0.7 \\times 0.3 \\times 10\\,000 = {het:.0f}$.",
    f"True. Removing aa leaves a alleles only in heterozygotes: $q' = q/(1 + q) = 0.3/1.3 = {q1:.3f}$.",
    "False. It needs a very large population, so that random drift does not change allele frequencies."],
   "In C the frequency falls only from 0.3 to 0.23: selection against a recessive allele is slow because most copies hide in heterozygotes.",
   "Taking 0.09 as $q$ instead of $q^2$.")

obs = [330, 98, 97, 35]; tot = sum(obs); exp = [tot * r / 16 for r in (9, 3, 3, 1)]
chi = sum((o - e) ** 2 / e for o, e in zip(obs, exp))
assert exp == [315, 105, 105, 35] and abs(chi - 1.79) < 0.01
tf("Statistics in genetics",
   "A dihybrid F$_2$ gives 560 plants: 330 with both dominant traits, 98 and 97 in the two mixed classes and 35 with both recessive traits. A χ² test is used against the ratio 9:3:3:1. The 5% critical value for 3 degrees of freedom is 7.81.",
   [("The expected number with both dominant traits is 315.", True),
    ("The χ² value is greater than 5.", False),
    ("The test has 3 degrees of freedom.", True),
    ("At the 5% level, the data are significantly different from 9:3:3:1.", False)],
   "χ² adds up (observed − expected)² / expected over all classes; degrees of freedom are classes minus one.",
   ["True. $560 \\times 9/16 = 315$.",
    f"False. $15^2/315 + 7^2/105 + 8^2/105 + 0 = {chi:.2f}$.",
    "True. Four classes minus one.",
    f"False. {chi:.2f} is well below 7.81, so the deviation is small enough to be chance."],
   "Expected values: 315, 105, 105 and 35 add to 560.",
   "Using percentages instead of counts in χ², or comparing with the wrong degrees of freedom.")

tf("Gene regulation",
   "These statements are about the lac operon of E. coli.",
   [("With lactose present and glucose absent, the operon is transcribed strongly.", True),
    ("Allolactose binds the repressor and makes it bind the operator more tightly.", False),
    ("The cAMP–CAP complex increases transcription of the operon.", True),
    ("A mutation that destroys the lacI repressor gene makes the operon be transcribed all the time.", True)],
   "Two controls act together: the repressor (switched off by lactose) and CAP (switched on by low glucose, through cAMP).",
   ["True. The repressor is off and cAMP–CAP is bound, so both controls favour transcription.",
    "False. Allolactose changes the repressor's shape so that it lets go of the operator.",
    "True. CAP helps RNA polymerase bind the promoter.",
    "True. With no repressor, nothing blocks the operator: this is constitutive expression."],
   "The best case for transcription (A) is exactly lactose on, glucose off.",
   "Thinking the inducer strengthens the repressor. Inducers inactivate it.")

assert 2 ** 30 == 1073741824
tf("Molecular biology",
   "These statements are about DNA replication and PCR.",
   [("In an ideal PCR, 30 cycles turn one double-stranded template into about $10^9$ copies.", True),
    ("Taq polymerase adds nucleotides to the 5′ end of the growing strand.", False),
    ("Each primer pairs with the 3′ end of the template strand it copies.", True),
    ("In a cell, the leading strand is made as many short Okazaki fragments.", False)],
   "Every DNA polymerase builds 5′ to 3′, adding to the free 3′-OH. That one rule explains primers and Okazaki fragments.",
   ["True. Each cycle doubles the amount: $2^{30} \\approx 1.07 \\times 10^9$.",
    "False. It adds to the 3′ end, so the strand grows 5′ to 3′.",
    "True. The primer gives a 3′-OH, and synthesis runs toward the 5′ end of the template.",
    "False. The leading strand is made continuously. Okazaki fragments belong to the lagging strand."],
   "$2^{10} \\approx 10^3$, so $2^{30} \\approx 10^9$, a quick way to check A.",
   "Swapping leading and lagging strands.")

tf("Evolution and phylogeny",
   "These statements are about evolutionary relationships.",
   [("Homologous structures come from a common ancestor, even when their functions differ.", True),
    ("As wings, the wings of birds and bats are homologous.", False),
    ("A paraphyletic group contains an ancestor and all of its descendants.", False),
    ("'Reptiles' in the traditional sense, which leaves out birds, are a paraphyletic group.", True)],
   "A monophyletic group (clade) is an ancestor and every descendant; leave out some descendants and the group is paraphyletic.",
   ["True. A human arm and a whale flipper are an example.",
    "False. The forelimb bones are homologous, but flight evolved separately, so the wings as wings are analogous (convergent).",
    "False. That describes a monophyletic group.",
    "True. Birds descend from reptile ancestors, so leaving them out makes the group paraphyletic."],
   "B and D both depend on the same idea: what counts as 'the same' depends on the level you look at.",
   "Calling bird and bat wings homologous because the bones inside are.")

r_, K_ = 0.4, 1000
g = lambda N: r_ * N * (1 - N / K_)
assert g(500) == 100 and abs(g(900) - 36) < 1e-9
tf("Population ecology",
   "A population grows logistically: $dN/dt = rN(1 - N/K)$ with $r = 0.4$ per year and $K = 1000$.",
   [("The population grows fastest when $N = 500$.", True),
    ("The fastest growth is 100 individuals per year.", True),
    ("At $N = 900$ the population grows by 36 individuals per year.", True),
    ("r-selected species usually live long and have few offspring.", False)],
   "$rN(1 - N/K)$ is a downward parabola in $N$, highest at $N = K/2$.",
   ["True. The peak of the parabola is at $K/2 = 500$.",
    "True. $0.4 \\times 500 \\times 0.5 = 100$.",
    "True. $0.4 \\times 900 \\times 0.1 = 36$.",
    "False. That describes K-selected species. r-selected species live short lives and have many offspring."],
   "Growth at $N = 900$ is much lower than at 500, as it should be close to the carrying capacity.",
   "Thinking growth is fastest near $K$, where the population is biggest.")

PP = 20000; sec = PP * 0.1 * 0.1
assert sec == 200
tf("Ecosystems",
   "Net primary production in a grassland is $20\\,000\\ \\text{kJ m}^{-2}\\text{ yr}^{-1}$. Assume 10% of the energy passes from each trophic level to the next.",
   [("Secondary consumers receive about $200\\ \\text{kJ m}^{-2}\\text{ yr}^{-1}$.", True),
    ("Most of the energy that does not pass to the next level is lost as heat from respiration.", True),
    ("A pyramid of biomass can be upside down, for example in the open ocean.", True),
    ("A pyramid of energy can be upside down.", False)],
   "Energy flows one way and is lost at each step; biomass is a snapshot and can be small at the base if that level reproduces fast.",
   ["True. $20\\,000 \\to 2000$ (primary consumers) $\\to 200$ (secondary consumers).",
    "True. Some is also lost in faeces and dead bodies, but respiration is the largest loss.",
    "True. Phytoplankton have little standing biomass but turn over very quickly, so they can feed a larger mass of zooplankton.",
    "False. Each level cannot have more energy flowing through it than the level below it supplies."],
   "C and D look alike; the difference is snapshot (biomass) versus flow (energy).",
   "Treating biomass pyramids and energy pyramids as the same thing.")

tf("Animal behaviour",
   "These statements are about animal behaviour.",
   [("Imprinting in goslings happens during a short sensitive period after hatching.", True),
    ("In classical conditioning an animal learns to link its own behaviour with a reward or punishment.", False),
    ("By Hamilton's rule, altruism toward relatives is favoured when $rB > C$.", True),
    ("In the honeybee waggle dance, the angle of the run from vertical shows the direction of food relative to the sun.", True)],
   "Classical conditioning links two stimuli; operant conditioning links a behaviour with its result.",
   ["True. Outside that window imprinting does not happen or is much weaker.",
    "False. That is operant conditioning. Classical conditioning links a neutral stimulus with one that already causes a response.",
    "True. Here $r$ is relatedness, $B$ the benefit to the relative and $C$ the cost to the helper.",
    "True. Straight up the comb stands for the direction of the sun."],
   "Pavlov's dogs (classical) salivated at a bell; Skinner's rats (operant) pressed a lever for food.",
   "Mixing up classical and operant conditioning.")

tf("Systematics",
   "These statements are about the diversity of life.",
   [("Fungi are more closely related to animals than to plants.", True),
    ("Prokaryotes include two domains, Bacteria and Archaea.", True),
    ("The cell walls of mushrooms are made mainly of cellulose.", False),
    ("All protists together form one monophyletic group.", False)],
   "Molecular phylogenies place fungi and animals together (opisthokonts), and show that 'protist' is a grade, not a clade.",
   ["True. Fungi and animals share a common ancestor that plants do not.",
    "True. Both lack a nucleus, but they are separate domains.",
    "False. Fungal walls are made mainly of chitin, the same polymer as insect exoskeletons.",
    "False. 'Protist' means every eukaryote that is not an animal, plant or fungus, so it is paraphyletic."],
   "C fits A: chitin links fungi with animals, not with plants.",
   "Assuming all cell walls are cellulose.")

ts = "".join(x["answer"] for x in Q)
print(len(Q), "questions,", ts.count("T"), "true,", ts.count("F"), "false")
save("content/mocks/ibo/ibo-mock-1-theory.json", {
    "id": "ibo-mock-1-theory", "competition": "ibo", "title": "IBO Mock 1, Theory A",
    "description": "21 original theory questions in the true/false style of recent IBO papers: cells, plants, animals, genetics and evolution, ecology, behaviour and systematics.",
    "minutes": 80,
    "instructions": ["21 questions, 80 minutes. Each question has four statements; mark each one True or False.",
                     "Our marking: 1 point for all four right, 0.6 for three, 0.2 for two and nothing for fewer, so random guessing earns very little.",
                     "A basic calculator is allowed. Some questions need a short calculation."],
    "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0, "tf_scale": [0, 0, 0.2, 0.6, 1]},
    "problems": Q})
