"""Genius Academy USABO Open Mock 1: 50 original biology questions in 50 minutes.
Calculation answers (genetics, ecology, physiology) are recomputed here; word answers are
placed so the answer letters come out balanced."""
import itertools, random
from fractions import Fraction as F
from common import mct, save, LET

Q = []  # (kind, data)
def W(topic, st, correct, wrong, idea, steps, check, trap):
    assert len(wrong) == 4 and correct not in wrong
    Q.append(("w", (topic, st, correct, wrong, idea, steps, check, trap)))
def NUM(topic, st, choices, correct, idea, steps, check, trap):
    """choices in natural order; `correct` must be one of them (checked by computation)."""
    assert choices.count(correct) == 1
    Q.append(("n", (topic, st, choices, correct, idea, steps, check, trap)))
def frac(x): x = F(x); return "$0$" if x == 0 else "$1$" if x == 1 else f"$\\tfrac{{{x.numerator}}}{{{x.denominator}}}$"

# ---------- Cell and molecular biology (12) ----------
W("Cellular respiration", "Where in the cell does oxidative phosphorylation make most of the ATP from glucose?",
  "the inner mitochondrial membrane", ["the outer mitochondrial membrane", "the mitochondrial matrix", "the cytosol", "the rough endoplasmic reticulum"],
  "ATP synthase sits where the proton gradient is.",
  ["The electron transport chain pumps H⁺ from the matrix into the intermembrane space.", "H⁺ flows back through ATP synthase, which is embedded in the inner membrane, and drives ATP synthesis."],
  "The folds of the inner membrane (cristae) give it a large area for many ATP synthase molecules. ✓", "Choosing the matrix: the Krebs cycle runs there, but it makes only a little ATP directly.")
W("Translation", "Which molecule brings amino acids to the ribosome during translation?",
  "tRNA", ["mRNA", "rRNA", "DNA polymerase", "snRNA"],
  "Each amino acid needs an adaptor that also reads the code.",
  ["A tRNA carries one amino acid at one end and an anticodon at the other.", "The anticodon pairs with the codon on the mRNA, so the right amino acid is added."],
  "mRNA carries the message and rRNA forms the ribosome itself. ✓", "Choosing mRNA because it is also read at the ribosome.")
NUM("Glycolysis", "What is the net gain of ATP from glycolysis for each molecule of glucose?", ["$0$", "$2$", "$4$", "$32$", "$38$"], "$2$",
  "Count ATP made and ATP spent.",
  ["The first half spends 2 ATP to activate glucose.", "The second half makes 4 ATP (2 for each of the two 3-carbon molecules).", "Net: $4 - 2 = 2$."],
  "Glycolysis also makes 2 NADH, which yield more ATP later in the mitochondria. ✓", "Answering 4 by forgetting the 2 ATP spent at the start.")
W("Cell structure", "Which of these is found in eukaryotic cells but never in prokaryotic cells?",
  "a nucleus enclosed by a membrane", ["ribosomes", "a plasma membrane", "a cell wall", "DNA"],
  "Prokaryote means 'before the nucleus'.",
  ["All cells have DNA, ribosomes and a plasma membrane.", "Many prokaryotes have cell walls too.", "Only eukaryotes enclose their DNA in a nuclear envelope."],
  "Prokaryotic DNA lies in the nucleoid region with no membrane around it. ✓", "Choosing the cell wall, forgetting that bacteria have one.")
W("Enzymes", "A competitive inhibitor is added to an enzyme reaction. How do $V_{\\max}$ and $K_m$ change?",
  "$V_{\\max}$ stays the same and $K_m$ increases.", ["$V_{\\max}$ falls and $K_m$ stays the same.", "Both $V_{\\max}$ and $K_m$ fall.", "$V_{\\max}$ rises and $K_m$ stays the same.", "Both $V_{\\max}$ and $K_m$ rise."],
  "A competitive inhibitor competes with the substrate for the active site.",
  ["Enough substrate outcompetes the inhibitor, so the same top speed is still reached: $V_{\\max}$ unchanged.", "More substrate is needed to reach half that speed, so the apparent $K_m$ rises."],
  "On a Lineweaver–Burk plot the lines meet on the y-axis, which marks the same $V_{\\max}$. ✓", "Describing a non-competitive inhibitor, which lowers $V_{\\max}$.")
W("DNA replication", "Why is the lagging strand made as short Okazaki fragments?",
  "DNA polymerase can only add nucleotides to a 3′ end, so it builds new DNA only in the 5′ to 3′ direction.",
  ["Primase can only make very short primers.", "Helicase can only unwind short stretches at a time.", "The lagging strand is copied by RNA polymerase.", "The lagging strand is damaged more often."],
  "The two template strands run in opposite directions.",
  ["On one template, synthesis 5′ to 3′ follows the fork: one long leading strand.", "On the other, 5′ to 3′ points away from the fork, so the strand is made in pieces, each restarted as the fork opens."],
  "DNA ligase later joins the fragments into one strand. ✓", "Blaming primase: primers are short on both strands.")
a = F(30, 100); g = (1 - 2 * a) / 2
NUM("DNA structure", "A sample of double-stranded DNA is $30\\%$ adenine. What percentage is guanine?", ["$20\\%$", "$30\\%$", "$40\\%$", "$60\\%$", "$70\\%$"], f"${int(g * 100)}\\%$",
  "Base pairing: A = T and G = C.",
  ["A $30\\%$, so T $30\\%$.", "G + C $= 100 - 60 = 40\\%$, shared equally: G $20\\%$."],
  "$30 + 30 + 20 + 20 = 100$. ✓", "Answering $70\\%$ by subtracting adenine alone from $100\\%$.")
W("Membrane transport", "In each cycle, what does the sodium–potassium pump move across the plasma membrane?",
  "3 Na⁺ out and 2 K⁺ in", ["2 Na⁺ out and 3 K⁺ in", "3 Na⁺ in and 2 K⁺ out", "3 Na⁺ out and 3 K⁺ in", "1 Na⁺ out and 1 K⁺ in"],
  "The pump uses one ATP and makes the inside of the cell more negative.",
  ["It moves 3 sodium ions out and 2 potassium ions in per ATP.", "One more positive charge leaves than enters, which helps keep the inside negative."],
  "This explains why the cell has high K⁺ inside and high Na⁺ outside. ✓", "Swapping the two ions.")
W("Cell cycle", "In which phase of the cell cycle is DNA copied?", "S phase", ["G1 phase", "G2 phase", "prophase", "cytokinesis"],
  "S stands for synthesis.",
  ["G1: growth. S: DNA replication. G2: preparation for mitosis. M: mitosis and cytokinesis."],
  "After S phase each chromosome has two sister chromatids, which separate in mitosis. ✓", "Choosing prophase, when chromosomes condense and become visible.")
W("Photosynthesis", "Where in a chloroplast does the Calvin cycle take place?", "the stroma", ["the thylakoid lumen", "the thylakoid membrane", "the cytosol", "the mitochondrial matrix"],
  "The light reactions and the Calvin cycle happen in different parts of the chloroplast.",
  ["The light reactions run in the thylakoid membranes and make ATP and NADPH.", "The Calvin cycle uses them in the surrounding fluid, the stroma, where rubisco fixes CO₂."],
  "Rubisco is a soluble enzyme, so it sits in the stroma. ✓", "Placing everything in the thylakoids.")
NUM("Genetic code", "Of the $64$ codons, how many code for amino acids?", ["$3$", "$20$", "$60$", "$61$", "$64$"], f"${64 - 3}$",
  "Three codons are stop signals.",
  ["$4^3 = 64$ codons in total.", "UAA, UAG and UGA are stop codons.", "$64 - 3 = 61$ codons code for amino acids."],
  "61 codons share 20 amino acids, so the code is redundant. ✓", "Answering 20, the number of amino acids.")
W("Meiosis", "When does crossing over happen?", "prophase I of meiosis", ["prophase of mitosis", "metaphase I of meiosis", "anaphase II of meiosis", "telophase II of meiosis"],
  "Crossing over needs homologous chromosomes paired up.",
  ["Homologous chromosomes pair (synapsis) only in prophase I.", "Their non-sister chromatids swap segments at chiasmata."],
  "Mitosis never pairs homologues, so it has no crossing over. ✓", "Choosing metaphase I, when the pairs line up but have already crossed over.")

# ---------- Plant biology (8) ----------
W("Water transport", "What mainly moves water up the xylem of a tall tree?",
  "evaporation from the leaves pulling up a continuous column of water", ["root pressure alone", "active pumping by living xylem cells", "pressure flow in the phloem", "capillary action alone"],
  "This is the cohesion–tension mechanism.",
  ["Water evaporates from leaf cells and leaves through stomata (transpiration).", "Water molecules stick together (cohesion) and to the xylem walls (adhesion), so the column is pulled up."],
  "Xylem vessels are dead cells, so they cannot pump; root pressure and capillarity raise water only a few metres. ✓", "Choosing root pressure, which matters only in small plants or at night.")
W("Stomata", "What makes a stoma open?", "Guard cells take up K⁺ ions and water and swell.",
  ["Guard cells lose water and go limp.", "Guard cells take up carbon dioxide.", "Guard cells release abscisic acid.", "Guard cells divide."],
  "Opening depends on the guard cells' water pressure (turgor).",
  ["Guard cells pump in K⁺, which lowers their water potential.", "Water follows by osmosis, the cells swell and bend apart, and the pore opens."],
  "Abscisic acid does the opposite: it closes stomata in a drought. ✓", "Thinking limp guard cells open the pore.")
W("C4 photosynthesis", "In a C₄ plant, which enzyme first fixes carbon in the mesophyll cells?", "PEP carboxylase",
  ["rubisco", "ATP synthase", "nitrogenase", "hexokinase"],
  "C₄ plants fix carbon twice, in two kinds of cell.",
  ["In mesophyll cells PEP carboxylase adds carbon (as HCO₃⁻) to PEP, making a 4-carbon acid.", "The acid moves to bundle-sheath cells and releases CO₂ for rubisco and the Calvin cycle."],
  "PEP carboxylase does not react with O₂, which is why C₄ plants waste little to photorespiration. ✓", "Choosing rubisco, which acts second, in the bundle-sheath cells.")
W("Plant hormones", "Which plant hormone promotes the ripening of fruit?", "ethylene", ["auxin", "gibberellin", "cytokinin", "abscisic acid"],
  "This hormone is a gas.",
  ["Ethylene triggers softening, colour change and sugar build-up in fruits.", "Because it is a gas, one ripe fruit can speed the ripening of others nearby."],
  "This is why a ripe banana in a bag ripens an unripe avocado faster. ✓", "Choosing auxin, which mainly controls growth and tropisms.")
W("Tropisms", "A shoot is lit from one side and bends towards the light. Why?",
  "Auxin builds up on the shaded side, where the cells elongate more.", ["Auxin builds up on the lit side, where the cells elongate more.", "Cells on the lit side divide faster.", "Light destroys cells on the shaded side.", "Gibberellin moves to the lit side and stops growth there."],
  "The bend comes from uneven growth.",
  ["Auxin moves away from the light to the shaded side.", "There it makes cells elongate more, so the shaded side grows longer and the shoot curves towards the light."],
  "Darwin's coleoptile experiments showed the tip senses the light and sends the signal down. ✓", "Thinking the lit side grows more.")
NUM("Plant reproduction", "In a flowering plant, what is the ploidy of the endosperm?", ["$n$", "$2n$", "$3n$", "$4n$", "$5n$"], "$3n$",
  "Double fertilisation: one sperm makes the zygote, the other makes the endosperm.",
  ["The second sperm ($n$) fuses with the central cell, which has two polar nuclei ($n + n$).", "$n + n + n = 3n$."],
  "The zygote, from one sperm and the egg, is $2n$. ✓", "Answering $2n$ by thinking only of the zygote.")
W("Monocots and dicots", "Which feature is typical of monocots?", "parallel leaf veins",
  ["two seed leaves (cotyledons)", "net-like leaf veins", "vascular bundles arranged in a ring", "flower parts in fours or fives"],
  "Recall the standard monocot features.",
  ["Monocots: one cotyledon, parallel veins, scattered vascular bundles, flower parts in threes.", "The other choices are dicot features."],
  "Grasses and lilies, both monocots, have long leaves with parallel veins. ✓", "Mixing up the features of the two groups.")
W("Phloem transport", "Which way does sugar move in the phloem?", "from sources, such as leaves, to sinks, such as roots and fruits",
  ["only upwards, from roots to leaves", "only downwards, from leaves to roots", "wherever water evaporates fastest", "through dead cells pulled by transpiration"],
  "Phloem follows supply and demand, not one direction.",
  ["Sugar is loaded at sources, which raises the pressure there.", "It flows to wherever it is used or stored (sinks), up or down, through living sieve tubes."],
  "In spring, sugar stored in roots flows upwards to new leaves. ✓", "Describing the xylem instead.")

# ---------- Animal anatomy and physiology (12) ----------
W("Circulation", "Which blood vessel carries oxygen-rich blood from the lungs to the heart?", "the pulmonary vein",
  ["the pulmonary artery", "the aorta", "the vena cava", "the hepatic portal vein"],
  "Veins carry blood to the heart, whatever its oxygen level.",
  ["Blood picks up oxygen in the lungs and returns to the left atrium in the pulmonary veins."],
  "The pulmonary artery is the other exception to 'arteries carry oxygen-rich blood': it carries oxygen-poor blood to the lungs. ✓", "Assuming arteries always carry oxygenated blood.")
W("Neurons", "What causes the rising phase (depolarisation) of an action potential?", "Na⁺ rushing in through voltage-gated channels",
  ["K⁺ rushing in", "K⁺ flowing out", "Cl⁻ flowing in", "Ca²⁺ flowing out"],
  "The inside becomes positive, so positive ions must enter.",
  ["At threshold, voltage-gated Na⁺ channels open.", "Na⁺ is more concentrated outside, so it flows in and the inside becomes positive."],
  "The falling phase is the opposite: K⁺ flows out. ✓", "Choosing K⁺ flowing out, which is repolarisation.")
W("Kidney", "How does antidiuretic hormone (ADH) save water?", "It makes the collecting ducts more permeable to water.",
  ["It makes the glomerulus filter less.", "It makes the collecting ducts less permeable to water.", "It makes Bowman's capsule leak water back into the blood.", "It stops the bladder from emptying."],
  "ADH acts at the last part of the nephron.",
  ["ADH puts water channels (aquaporins) into the walls of the collecting ducts.", "More water leaves the urine by osmosis into the salty medulla, so the urine is concentrated."],
  "Alcohol blocks ADH release, which is why it causes more urination. ✓", "Thinking ADH cuts filtration.")
W("Hormones", "Which hormone lowers the glucose level in the blood?", "insulin", ["glucagon", "adrenaline", "cortisol", "growth hormone"],
  "One pancreatic hormone lowers blood sugar; the others raise it.",
  ["Insulin from the beta cells makes muscle and fat cells take up glucose and the liver store it as glycogen."],
  "Glucagon, from the alpha cells, does the opposite. ✓", "Mixing up insulin and glucagon.")
W("Digestion", "Where does the chemical digestion of protein begin?", "the stomach", ["the mouth", "the small intestine", "the large intestine", "the oesophagus"],
  "Find the first protease.",
  ["Saliva contains amylase (for starch) but no protease.", "In the stomach, pepsin starts breaking proteins into peptides; it works best in acid."],
  "Digestion of protein is finished in the small intestine by trypsin and other proteases. ✓", "Choosing the mouth, which starts starch digestion.")
W("Immunity", "Which cells make antibodies?", "plasma cells", ["helper T cells", "macrophages", "neutrophils", "red blood cells"],
  "Antibody-makers come from B cells.",
  ["When a B cell meets its antigen (with help from T cells), it divides.", "Many of its daughters become plasma cells, which release large amounts of antibody."],
  "Plasma cells have a lot of rough ER, which fits a cell that exports protein. ✓", "Choosing helper T cells, which help B cells but make no antibodies.")
W("Oxygen transport", "During exercise, the oxygen dissociation curve of haemoglobin shifts to the right. How does this help?",
  "Haemoglobin releases more oxygen to the working muscles.", ["Haemoglobin picks up more oxygen in the muscles.", "Haemoglobin holds oxygen more tightly in the muscles.", "The blood carries more carbon monoxide.", "The lungs absorb less carbon dioxide."],
  "A right shift means lower affinity for oxygen (the Bohr effect).",
  ["Working muscle makes CO₂, acid and heat.", "These lower haemoglobin's affinity for O₂, so at the same oxygen pressure it gives up more oxygen where it is needed."],
  "In the lungs, with less CO₂, affinity is high again and haemoglobin still loads fully. ✓", "Reading a right shift as higher affinity.")
W("Muscle", "When a skeletal muscle contracts, which part of the sarcomere keeps the same length?", "the A band",
  ["the I band", "the H zone", "the distance between Z lines", "the whole sarcomere"],
  "Sliding filaments: the filaments slide, they do not shorten.",
  ["The A band is the length of the thick (myosin) filaments, which do not change length.", "The I band and H zone are regions where only one kind of filament lies; they shrink as the filaments overlap more."],
  "The Z lines move closer, so the sarcomere shortens while the A band stays the same. ✓", "Choosing the H zone, which shrinks.")
co = 70 * 70 / 1000
NUM("Heart", "A heart beats $70$ times a minute and pumps $70\\ \\text{mL}$ per beat. What is the cardiac output?",
    ["$0.14\\ \\text{L/min}$", "$1.0\\ \\text{L/min}$", "$4.9\\ \\text{L/min}$", "$49\\ \\text{L/min}$", "$490\\ \\text{L/min}$"], f"${co:.1f}\\ \\text{{L/min}}$",
  "Cardiac output $=$ heart rate $\\times$ stroke volume.",
  ["$70 \\times 70 = 4900\\ \\text{mL/min} = 4.9\\ \\text{L/min}$."],
  "About $5\\ \\text{L/min}$, a typical resting value: the body's whole blood volume each minute. ✓", "Converting mL to L wrongly gives $49$ or $490$.")
W("Gas exchange", "Why do fish gills take up oxygen so efficiently?", "Blood flows through the gill plates in the opposite direction to the water.",
  ["Blood flows in the same direction as the water.", "Water is pumped through the gills only once a minute.", "Gills store oxygen in special sacs.", "Fish blood carries no haemoglobin."],
  "This is countercurrent exchange.",
  ["Flowing in opposite directions, blood always meets water with a little more oxygen than itself.", "So oxygen diffuses into the blood along the whole length of the gill plate."],
  "With flows in the same direction, the two would just reach a 50:50 balance. ✓", "Thinking parallel flow works just as well.")
W("Synapses", "Which neurotransmitter acts at the junction between a motor neuron and a skeletal muscle?", "acetylcholine",
  ["dopamine", "serotonin", "GABA", "noradrenaline"],
  "This is the neuromuscular junction.",
  ["Motor neurons release acetylcholine, which opens channels on the muscle fibre and starts its action potential.", "Acetylcholinesterase then breaks it down so the signal stops."],
  "Some nerve agents block acetylcholinesterase and cause uncontrolled contraction. ✓", "Choosing noradrenaline, used by many sympathetic nerves.")
W("Development", "From which germ layer does the nervous system develop?", "ectoderm", ["mesoderm", "endoderm", "trophoblast", "yolk sac"],
  "The outer layer gives skin and nerves.",
  ["Ectoderm folds in to form the neural tube, which becomes the brain and spinal cord.", "Mesoderm gives muscle, bone and blood; endoderm gives the gut lining and its glands."],
  "Skin epidermis also comes from ectoderm. ✓", "Choosing mesoderm because the spinal cord sits among muscle and bone.")

# ---------- Ethology (2) ----------
W("Learning", "Goslings follow the first moving object they see during a short time after hatching. What is this behaviour called?", "imprinting",
  ["habituation", "classical conditioning", "operant conditioning", "insight learning"],
  "Learning tied to a short sensitive period early in life.",
  ["Imprinting happens in a critical period and is hard to reverse.", "Konrad Lorenz showed goslings would follow him if he was the first moving thing they saw."],
  "Habituation is the opposite kind of learning: ceasing to respond to a harmless repeated stimulus. ✓", "Choosing classical conditioning, which needs repeated pairing with a reward or stimulus.")
W("Altruism", "By Hamilton's rule, when can a gene for helping a full sibling spread?", "when the benefit to the sibling is more than twice the cost to the helper",
  ["whenever the sibling gains any benefit", "when the benefit equals the cost", "when the benefit is more than half the cost", "only when the benefit is more than four times the cost"],
  "Hamilton's rule: $rB > C$.",
  ["Full siblings share half their genes by descent: $r = \\tfrac12$.", "$\\tfrac12 B > C$ means $B > 2C$."],
  "For a cousin ($r = \\tfrac18$) the benefit would need to be more than 8 times the cost. ✓", "Forgetting $r$, so any benefit seems to be enough.")

# ---------- Genetics and evolution (10) ----------
def cross(p1, p2):
    out = []
    for a in itertools.product(*[[x, y] for x, y in zip(p1[::2], p1[1::2])]):
        for b in itertools.product(*[[x, y] for x, y in zip(p2[::2], p2[1::2])]):
            out.append(tuple(sorted(i + j) for i, j in zip(a, b)))
    return out
off = cross("Aa", "Aa"); rec = F(sum(1 for o in off if o[0] == ["a", "a"]), len(off))
NUM("Mendelian genetics", "Two plants that are both heterozygous ($Aa$) are crossed. What fraction of offspring show the recessive phenotype?", [frac(x) for x in [0, F(1, 4), F(1, 2), F(3, 4), 1]], frac(rec),
  "Draw the Punnett square.",
  ["Each parent gives $A$ or $a$ with probability $\\tfrac12$.", "$aa$ needs $a$ from both: $\\tfrac12 \\times \\tfrac12 = \\tfrac14$."],
  "Genotypes $1 AA : 2 Aa : 1 aa$, phenotypes $3 : 1$. ✓", "Answering $\\tfrac34$, the dominant fraction.")
off = cross("AaBb", "AaBb"); both = F(sum(1 for o in off if "A" in o[0] and "B" in o[1]), len(off))
NUM("Dihybrid crosses", "$AaBb \\times AaBb$, with the two genes on different chromosomes. What fraction of offspring show both dominant traits?", [frac(x) for x in [F(1, 16), F(3, 16), F(3, 8), F(9, 16), F(3, 4)]], frac(both),
  "Treat the genes separately and multiply.",
  ["Dominant for A: $\\tfrac34$. Dominant for B: $\\tfrac34$.", "Both: $\\tfrac34 \\times \\tfrac34 = \\tfrac9{16}$."],
  "This is the 9 of the classic $9:3:3:1$ ratio. ✓", "Answering $\\tfrac34$, which is the chance for one gene only.")
sons = [m + "Y" for m in ["XH", "Xh"]]; p_aff = F(sum(1 for s in sons if "Xh" in s), len(sons))
NUM("Sex linkage", "A woman who carries an X-linked recessive disorder has children with an unaffected man. What is the probability that a son is affected?", [frac(x) for x in [0, F(1, 4), F(1, 2), F(3, 4), 1]], frac(p_aff),
  "A son gets his X from his mother and his Y from his father.",
  ["The mother is $X^H X^h$; she passes $X^h$ with probability $\\tfrac12$.", "A son with $X^h$ is affected, because his Y has no second copy."],
  "Daughters are never affected here (they get the father's $X^H$), but half are carriers. ✓", "Answering $\\tfrac14$, the chance for any child rather than for a son.")
q = F(3, 10); p = 1 - q; assert q * q == F(9, 100)
NUM("Hardy–Weinberg", "In a population in Hardy–Weinberg equilibrium, $9\\%$ of people show a recessive trait. What fraction are carriers (heterozygotes)?", ["$0.09$", "$0.21$", "$0.30$", "$0.42$", "$0.49$"], f"${float(2 * p * q):.2f}$",
  "$q^2$ is the recessive fraction; carriers are $2pq$.",
  ["$q^2 = 0.09$, so $q = 0.3$ and $p = 0.7$.", "$2pq = 2 \\times 0.7 \\times 0.3 = 0.42$."],
  "$p^2 + 2pq + q^2 = 0.49 + 0.42 + 0.09 = 1$. ✓", "Answering $0.21$ by forgetting the factor 2.")
rf = (5 + 5) / 100 * 100
NUM("Linkage", "A test cross of $AaBb$ with $aabb$ gives $45$ AB, $45$ ab, $5$ Ab and $5$ aB offspring. How far apart are the two genes?", ["$5$ map units", "$10$ map units", "$20$ map units", "$45$ map units", "$90$ map units"], f"${rf:.0f}$ map units",
  "Recombinant offspring are the rare classes.",
  ["Recombinants: $5 + 5 = 10$ of $100$.", "Recombination frequency $10\\%$ $=$ $10$ map units."],
  "If the genes were unlinked, all four classes would be equal, about 25 each. ✓", "Counting only one recombinant class gives 5.")
kids = [x + y for x in "Ai" for y in "Bi"]; pO = F(kids.count("ii"), 4)
NUM("Blood groups", "Two parents have blood types A ($I^A i$) and B ($I^B i$). What is the probability that their child has type O?", [frac(x) for x in [0, F(1, 4), F(1, 2), F(3, 4), 1]], frac(pO),
  "Type O needs $ii$.",
  ["Each parent passes $i$ with probability $\\tfrac12$.", "$\\tfrac12 \\times \\tfrac12 = \\tfrac14$."],
  "Their children can have all four types, A, B, AB and O, each with probability $\\tfrac14$. ✓", "Answering 0, thinking two parents without type O cannot have an O child.")
W("Mutations", "A single base change turns a codon for an amino acid into a stop codon. What kind of mutation is this?", "a nonsense mutation",
  ["a missense mutation", "a silent mutation", "a frameshift mutation", "an inversion"],
  "Name it by its effect on the protein.",
  ["Missense: a different amino acid. Silent: the same amino acid. Nonsense: a stop codon, so the protein is cut short."],
  "Frameshifts need an insertion or deletion, not a substitution. ✓", "Calling every substitution missense.")
W("Natural selection", "Selection that favours both extremes of a trait over the middle is called…", "disruptive selection",
  ["directional selection", "stabilising selection", "sexual selection", "genetic drift"],
  "Name the pattern by which phenotypes survive best.",
  ["Directional favours one extreme; stabilising favours the middle; disruptive favours both ends.", "Disruptive selection can split a population in two."],
  "Example: seed-eating finches where only very small or very large beaks can handle the seeds available. ✓", "Choosing stabilising, which is the opposite.")
W("Evolution", "A bird's wing and an insect's wing both allow flight but develop from different structures. They are…", "analogous structures",
  ["homologous structures", "vestigial structures", "the same organ", "proof of a recent common ancestor"],
  "Similar job, different origin.",
  ["Homologous: same origin, perhaps a different job (a bat wing and a human arm).", "Analogous: same job, different origin, a result of convergent evolution."],
  "Insect wings are outgrowths of the body wall; bird wings are modified forelimbs with bones. ✓", "Calling them homologous because both are wings.")
W("Genetic drift", "Which population is most affected by genetic drift?", "a small, isolated population",
  ["a large population with much migration", "a population under strong directional selection", "a large population that mates at random", "any population, equally"],
  "Drift is random sampling error between generations.",
  ["In a small population, chance events change allele frequencies a lot.", "In a large one, chance effects average out."],
  "Bottlenecks and founder effects are drift acting on very small groups. ✓", "Thinking drift and selection are the same thing.")

# ---------- Ecology (5) ----------
e = 10000 * F(1, 10) ** 3
NUM("Energy flow", "Producers in an ecosystem capture $10\\,000\\ \\text{kJ}$, and about $10\\%$ passes to each next level. About how much reaches the tertiary consumers?", ["$1\\ \\text{kJ}$", "$10\\ \\text{kJ}$", "$100\\ \\text{kJ}$", "$1000\\ \\text{kJ}$", "$3000\\ \\text{kJ}$"], f"${int(e)}\\ \\text{{kJ}}$",
  "Count the steps: producers → primary → secondary → tertiary.",
  ["Three transfers: $10\\,000 \\to 1000 \\to 100 \\to 10\\ \\text{kJ}$."],
  "$10\\,000 \\times 0.1^3 = 10$. ✓", "Taking only two steps and answering 100.")
W("Population growth", "In logistic growth, at what population size does the population grow fastest?", "half the carrying capacity, $K/2$",
  ["a quarter of the carrying capacity, $K/4$", "at the carrying capacity, $K$", "at twice the carrying capacity", "when the population is very small"],
  "Growth rate $= rN(1 - N/K)$.",
  ["The rate is the product of $N$ (more individuals breeding) and $1 - N/K$ (room left).", "$N(K - N)$ is largest when $N = K/2$."],
  "At $N = K$ growth stops, and near $N = 0$ there are too few to breed. ✓", "Thinking the fastest growth is at the carrying capacity.")
W("Nutrient cycles", "Which process turns nitrogen gas (N₂) into ammonia?", "nitrogen fixation",
  ["nitrification", "denitrification", "ammonification", "assimilation"],
  "Breaking the strong N≡N triple bond needs special enzymes.",
  ["Bacteria such as Rhizobium use nitrogenase to make ammonia from N₂.", "Nitrification turns ammonia into nitrate; denitrification returns nitrate to N₂."],
  "Legumes host Rhizobium in root nodules, which is why they enrich the soil. ✓", "Confusing nitrification with fixation.")
N = 50 * 40 // 10
NUM("Population size", "Ecologists mark $50$ beetles and release them. Later they catch $40$ beetles, of which $10$ are marked. Estimate the population size.", ["$80$", "$100$", "$200$", "$400$", "$2000$"], f"${N}$",
  "Mark–recapture: the marked fraction in the second catch equals the marked fraction in the whole population.",
  ["$\\dfrac{10}{40} = \\dfrac{50}{N}$.", "$N = \\dfrac{50 \\times 40}{10} = 200$."],
  "A quarter of the second catch was marked, and 50 is a quarter of 200. ✓", "Adding the catches gives 80 or 100.")
W("Symbiosis", "Barnacles live on a whale's skin: they gain a place to live, and the whale is neither helped nor harmed. What kind of relationship is this?", "commensalism",
  ["mutualism", "parasitism", "predation", "competition"],
  "Name the relationship by who gains and who loses.",
  ["Mutualism $(+,+)$, parasitism $(+,-)$, commensalism $(+,0)$."],
  "The whale's score is 0, so this is commensalism. ✓", "Calling it parasitism because the barnacles live on the whale.")

# ---------- Biosystematics (1) ----------
W("Classification", "Ribosomal RNA sequences divide life into three domains. Which statement do they support?", "Archaea are more closely related to Eukarya than to Bacteria.",
  ["Bacteria are more closely related to Eukarya than to Archaea.", "Archaea are a kind of bacteria.", "Eukarya is the oldest domain.", "Viruses form a fourth domain."],
  "Compare features of transcription and translation.",
  ["Archaea share many details with eukaryotes: similar RNA polymerases, histone-like proteins, and translation that starts with methionine, not formyl-methionine.", "On rRNA trees, Archaea and Eukarya share a more recent common ancestor."],
  "Viruses have no ribosomes, so they are not placed on the rRNA tree at all. ✓", "Thinking archaea are bacteria because both lack a nucleus.")

assert len(Q) == 50, len(Q)
# Place word answers so the letters come out balanced (deterministic).
counts = {L: 0 for L in LET}
for k, d in Q:
    if k == "n": counts[LET[d[2].index(d[3])]] += 1
need = []
for L in LET: need += [L] * (10 - counts[L])
random.Random(2026).shuffle(need)
P = []
for k, d in Q:
    n = len(P) + 1
    if k == "n":
        topic, st, ch, corr, idea, steps, check, trap = d
        P.append(mct(n, topic, st, ch, LET[ch.index(corr)], idea, steps, corr, check, trap))
    else:
        topic, st, corr, wrong, idea, steps, check, trap = d
        L = need.pop(); i = LET.index(L); ch = wrong[:i] + [corr] + wrong[i:]
        P.append(mct(n, topic, st, ch, L, idea, steps, corr, check, trap))
letters = "".join(p["answer"] for p in P)
paper = {
 "id": "usabo-mock-1", "competition": "usabo", "title": "USABO Open Mock 1",
 "description": "50 original biology questions in 50 minutes: cell biology, plants, animals, behaviour, genetics and evolution, ecology and classification.",
 "minutes": 50,
 "instructions": ["50 questions, 50 minutes. Each has five choices and one correct answer.", "1 point for each correct answer, no penalty for a wrong one, so answer every question.", "No calculator is needed."],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
save("content/mocks/biology/usabo-mock-1.json", paper)
print("USABO letters", letters, {L: letters.count(L) for L in LET})
