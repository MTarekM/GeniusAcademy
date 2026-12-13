# Zero-to-hero level framework

Every Genius Academy track uses the same seven-level ladder, so a student, parent or coach can compare progress across subjects. Levels map onto the `stage` field already used in `content/curriculum.v1.json`.

| Level | Name | Curriculum stage | What it means |
|---|---|---|---|
| L0 | Start | Foundation (first unit) | No background assumed. |
| L1 | Foundation | Foundation | Fluent with the basic language and tools of the subject. |
| L2 | Core | Core | Strong school level; solves multi-step standard problems. |
| L3 | Advanced | Advanced | Ready for national first-round competitions. |
| L4 | Olympiad | Olympiad / Advanced | Competitive in national olympiad finals. |
| L5 | Competition | Competition | International team selection level. |
| L6 | Elite | Competition / University | International medal, Putnam or ICPC regional/finals level. |

## Benchmarks per track

These are reference points for coaches, not promises of results.

| Track | L3 | L4 | L5 | L6 |
|---|---|---|---|---|
| Mathematics (IMO) | National first round, AMC 10/12 style | National olympiad, AIME style | IMO team selection | IMO medal level |
| Mathematics (Putnam) | First-year university proofs | Undergraduate competitions | Putnam: solves A1 and B1 reliably | Putnam top 500 |
| Physics | National first round | National olympiad | IPhO / APhO / EuPhO selection | IPhO medal level |
| Chemistry | National first round | National olympiad | IChO selection | IChO medal level |
| Biology | National first round | National olympiad | IBO selection | IBO medal level |
| Informatics | Easy contest problems in C++ | National olympiad | IOI selection, ICPC regionals | IOI medal, ICPC finals |
| Chess | 1200–1600 rating | 1600–2000 | 2000–2300 (CM, FM) | 2300–2500+ (IM, GM norms) |
| Reasoning | Index 75–100 | 100–125 | 125–160 | 160–200 |

Chess ratings are approximate FIDE equivalents (L0 unrated, L1 under 800, L2 800–1200). The grandmaster title is awarded by FIDE and needs both a 2500 rating and norms from qualifying tournaments; the academy can prepare a player for that path but cannot award titles.

## The reasoning index (0–200)

The Reasoning track trains the skills that IQ-style tests sample: patterns, analogies, spatial, logic, matrices and quantitative reasoning. Each item carries a **difficulty index from 0 to 200**, and a student's index is the level at which they solve most items reliably. It is a practice scale, not an IQ score. It is not normed, not clinically valid, and must never be presented as a measurement of intelligence.

| Index | Level | Typical item |
|---|---|---|
| 0–25 | L0 | One-step sequences, simple shape matching |
| 25–50 | L1 | Arithmetic and geometric sequences, simple analogies |
| 50–75 | L2 | Two-rule sequences, cube nets, small logic grids |
| 75–100 | L3 | 3x3 matrices with two rules, larger logic grids |
| 100–125 | L4 | Multi-rule matrices, quantitative puzzles under time |
| 125–160 | L5 | Invariant and colouring puzzles, hard deduction |
| 160–200 | L6 | Olympiad-style combinatorial puzzles, timed mixed sets |

## Placement

1. The student takes the diagnostic for the first unit of each stage in a track, in order.
2. Placement is one level below the first stage where the student scores under the checkpoint (currently 80%, provisional).
3. Prerequisites are never skipped silently: a placed student still sees a short review of earlier units.

## Milestones

A level is complete when the student has:

- passed every unit checkpoint at that level,
- completed a mixed timed set drawn from the level's units,
- for proof subjects, written at least three full solutions marked against a rubric,
- for informatics, solved accepted tasks in a judge (once one is available),
- for chess, reached the rating band in rated or online play over at least 30 games.

## Status

The two newest tracks, Chess and Reasoning, have their full unit maps and one authored lesson each (`CH01`, `R01`). Mathematics level 0 (`M01`) is the reference example of a fully authored unit with a bespoke tutor guide.
