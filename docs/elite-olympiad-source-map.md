# Elite Olympiad source map and content acquisition plan

This is a working research map, not an endorsement list copied from generic search results. Sources are classified by authority and function. An official archive is authoritative for the contest record; an expert textbook is useful for instruction; a community handout collection is useful for discovery but is not an official syllabus.

## Source hierarchy

1. **Primary competition sources:** official syllabus, regulations, problem archive, preparatory problems, test data, marking schemes and solutions.
2. **National-team and university training:** training camp materials, university courses, specialist seminars and selection archives.
3. **Expert-authored teaching resources:** handouts, textbooks, proof seminars and algorithm references written by established instructors or problem setters.
4. **Competitor-community recommendations:** useful for prioritization and discovering what successful students actually use, but must be cross-checked before adoption.

## Discipline-specific acquisition strategy

### IMO

Build topic and skill coverage from the official IMO archive and released shortlists. Use AoPS as a cross-contest problem/solution discovery layer. Use Evan Chen, Yufei Zhao and Carl Joshua Quines handouts as expert teaching references. Core texts include Engel's *Problem-Solving Strategies*, Zeitz's *The Art and Craft of Problem Solving*, and specialist geometry/number theory/combinatorics texts. The student experience must train proof discovery, lemma construction, rigorous writing, alternative solutions and partial-credit awareness—not multiple-choice recognition.

### Putnam

Keep Putnam distinct from IMO. Start with the past-paper archive and Stanford's university preparation recommendations. Build a university mathematics knowledge graph covering real analysis, linear algebra, abstract algebra, combinatorics, number theory, probability, complex analysis, multivariable calculus and proof techniques. Use *Putnam and Beyond*, Engel, Zeitz and Cezar Lupu's public teaching/course structure as references. Teach full written solutions and grading against proof completeness and rigor.

### IPhO

Map every topic to the official syllabus and historical theoretical/experimental papers. The problem bank needs multi-part derivations, modelling assumptions, dimensional analysis, uncertainty propagation, graph interpretation, approximation, experimental apparatus, data reduction and evaluation of systematic errors. Do not reduce IPhO to formula-substitution MCQs. Core references can include Halliday/Resnick/Krane for broad foundations and Morin for deeper mechanics; calibrate level against actual IPhO papers.

### IBO

Use official IBO guidance and exams as the authority. The official guidance says the exam tests biological insight, practical skills and analysis, not simple factual reproduction. Use Campbell Biology for breadth, Alberts for cell/molecular depth, genetics and evolution texts for specialist areas, and training references such as IBioC's recommended list. The bank must include experimental design, microscopy/identification, data interpretation, graphs, statistics, phylogenetics, mechanisms, and practical stations in addition to knowledge questions.

### IOI

Use the official IOI syllabus, task archive, official test data and solutions as the benchmark. USACO Guide, CSES and CP-Algorithms provide structured teaching and practice; they do not replace authentic IOI task analysis. Every programming problem needs constraints, input/output, subtasks, test data, checker/judge specification, reference solution, correctness proof, complexity analysis and edge cases. Implement a sandboxed judge before claiming automated programming assessment.

### ICPC

Treat ICPC as a separate university/team pathway, not an IOI alias. Build coverage around algorithms and data structures, mathematical modelling, implementation reliability, team contest strategy and speed under multi-problem scoring. Use CSES, Codeforces/AtCoder contest archives, CP-Algorithms and the Competitive Programmer's Handbook as training references; include team-oriented regional and World Finals archives where rights permit.

### IChO

Use official IChO preparatory problems and past theoretical/practical examinations as the central source. Organize the syllabus into general, physical, inorganic, organic and analytical chemistry. Use standard references such as Atkins, Clayden, Harris and appropriate general/inorganic texts. Problem types must include multi-step calculations, mechanisms, equilibrium, kinetics, thermodynamics, spectroscopy, synthesis, laboratory procedure, safety, uncertainty and experimental data analysis.

## What to ingest into the database

Do not scrape and republish everything. For each source item, first capture:
- source organization/author, source URL, publication/competition year and edition;
- problem identifier, round, paper, task number, language and official source;
- rights and reuse status, evidence URL and attribution;
- discipline, pathway, topics, skills, format and estimated time;
- original source file checksum and retrieval date where permitted;
- whether a statement, figure, solution, tests or marking scheme may be redistributed.

If rights are unclear, retain bibliographic metadata and an official link only. For open or licensed material, record the exact license and preserve attribution. For all other topics, create original problems inspired by the underlying concept, not copied statements.

## Database quality gates

Each imported problem must pass: source verification; rights review; transcription fidelity; duplicate detection; discipline review; independent solution verification; rubric review; tutor-guide review; difficulty calibration. A problem is not "gold medal level" because it came from an IMO/IOI/IPhO archive; difficulty and learning purpose must be tagged and reviewed.

## Community recommendation policy

Competitor recommendations are valuable but anecdotal. The Reddit mathematics resource thread and USAMO Guide resource map are discovery signals, not proof of universal use. Record community signal, author credentials when verifiable, date, and corroboration. Do not market any book as "used by all top students".

## Initial research references

See `content/resource-registry.v1.json` for structured records and source URLs. Key verified sources include:
- IBO official preparation guidance: https://www.ibo-info.org/en/contest/participation.html
- IPhO official syllabus and archive: https://www.ipho-new.org/statutes-syllabus/ and https://www.ipho-new.org/documentations/
- IOI official syllabus and task archive: https://ioinformatics.org/page/syllabus and https://ioinformatics.org/page/contests/10
- IChO preparatory archive: https://icho.sk/preparatory-problems/
- Putnam university preparation guidance: https://web.stanford.edu/~cm5/putnam.html
- Putnam and Cezar Lupu teaching references: https://kskedlaya.org/putnam-archive/ and https://lupucezar.wordpress.com/teaching/
- USACO Guide: https://usaco.guide/
- IBO training problems: https://ibioc.org/en/training
