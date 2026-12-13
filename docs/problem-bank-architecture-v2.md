# The Genius Academy problem bank: data architecture v2

## Design principle

The bank is a versioned academic content system, not a flat array of question text. Separate the canonical problem, provenance/rights, assessment rubric, pedagogical guide, and student attempt data. A record can be searched and counted without loading the full solution or tutor dialogue.

## Canonical entities

1. **Problem** — stable ID, statement, discipline, pathway(s), topic taxonomy, skill tags, difficulty calibration, estimated time, format, assets and curriculum links.
2. **Provenance and rights** — original / official / licensed / adapted / link-only origin; competition, year, round, problem number, canonical source, attribution and evidence of redistribution permission.
3. **Solution and assessment** — one or more methods, proof obligations, accepted answer variants, units/tolerances, mark allocation, partial-credit rubric and common errors.
4. **Tutor guide** — teacher brief, prerequisite activation, stepwise explanation, Socratic prompts, expected student evidence, branching remediation, progressive hints, solution debrief and independent mastery check.
5. **Attempt** — student response, timestamps, confidence, reasoning/work, hint exposure, rubric feedback, score, retry lineage and mastery evidence. Student attempts must never be stored in the public problem bank.
6. **Review and version history** — editorial review, discipline review, solution verification, rights review, reviewer identity, dates and change log.

## Taxonomy and pathway rules

Disciplines are mathematics, physics, biology, informatics and chemistry. Pathways are explicit: IMO, Putnam, IPhO, IBO, IOI, ICPC and IChO. Shared-foundation material can be linked to more than one pathway, but an item is not labelled as an official competition problem merely because it is useful preparation. Preserve the original source classification until reviewed.

Difficulty uses a Genius Academy 0–10 scale with a separate human-readable band and confidence state (provisional, reviewed, calibrated). Never equate a numeric score with medal probability. Calibration should use expert panel ratings and observed student performance, not an arbitrary conversion from the old Foundation/Core labels.

Topic and skill taxonomies should be stable IDs, hierarchical and many-to-many. Keep topic (what knowledge area), skill (what the student must do), format (how the response is expressed), and difficulty (how demanding the task is) as separate dimensions. Support cross-topic problems.

## Tutor mode: mandatory behaviour

Tutor mode is problem-specific and evidence-driven. It must:

- Begin by asking the student to restate the task, identify knowns/unknowns, or explain the relevant concept.
- Teach one reasoning move at a time; do not dump the full solution.
- Ask a concrete question after each explanation and wait for the student's attempt.
- Use the student's actual response to choose the next prompt. Diagnose misconceptions rather than merely marking an answer wrong.
- Offer a graduated hint ladder. A hint should reduce search space without giving away the next complete step.
- Accept valid alternative methods and explicitly distinguish a different valid route from an invalid inference.
- For proof problems, assess logical dependencies, completeness, and justification; for physics/chemistry, assess model assumptions, units, diagrams and checks; for biology, assess mechanism, evidence and causal reasoning; for informatics, assess algorithm, correctness proof, complexity and edge cases.
- Reveal a complete worked solution only after the student requests it or has made a meaningful attempt, except where the teacher deliberately assigns worked-example mode.
- End with a fresh independent transfer problem. Reading the solution is not mastery.
- Record hint use and attempt evidence separately from correctness. A student who solves after hints has learned, but that is different evidence from unaided mastery.

## Suggested tutor state machine

`orientation -> concept_check -> student_plan -> guided_attempt -> misconception_remediation (loop) -> hint_ladder (as needed) -> independent_solution -> debrief -> transfer_check -> mastery_decision`

The tutor must not advance simply because the student clicks "continue". Each transition should have an expected evidence condition. If the student is stuck, step back to the prerequisite concept and return to the original step.

## Attempt and mastery model

Store append-only attempts with: attempt ID, student ID, problem ID and version, mode, started/submitted timestamps, response payload, work/justification, hint levels viewed, tutor turns, rubric scores by criterion, total score, confidence, feedback, and retry parent ID. Never overwrite an earlier attempt.

Mastery is per skill/concept, not merely per problem. Use at least one unaided fresh transfer item and delayed retrieval before declaring durable mastery. Maintain separate states such as unseen, introduced, practicing, provisional, mastered, and needs-review. Avoid a single 80% MCQ threshold as the universal mastery rule.

## Content publication gates

- **Draft:** internal authoring only.
- **Editorial review:** schema, clarity, language, formatting, duplication, and metadata.
- **Subject review:** factual/mathematical/scientific correctness and level appropriateness.
- **Solution review:** independent derivation, edge cases, alternative methods, rubric validity.
- **Rights review:** redistribution permission verified or item restricted to bibliographic metadata and official link.
- **Approved:** only after required gates pass.
- **Quarantined:** suspected error, rights complaint, or unresolved ambiguity.

An official past-paper item with unclear rights should be represented as bibliographic metadata plus the official source link; do not republish the statement, diagram, or solution without permission.

## Search and database implementation

Use a normalized logical model even if the first deployment stores JSON documents:
- problems
- problem_pathways
- topics and problem_topics
- skills and problem_skills
- problem_assets
- provenance and rights
- solution_methods
- marking_criteria
- tutor_guides and tutor_steps
- review_events
- student_attempts
- attempt_hint_events
- mastery_evidence

Index problem ID, discipline, pathway, topic ID, skill ID, difficulty, format, competition/year/round, review state, rights state and estimated time. Search should support filters and full-text query, plus facets and exact counts. Keep the content API independent from the UI so the archive can later migrate from JSON to PostgreSQL without rewriting tutor logic.

## Security boundary

The public GitHub Pages client is suitable for practice content only. If answer keys and tutor guides are shipped in the same public JSON, students can inspect them. High-stakes exam delivery requires a backend that separates statement delivery from answer keys, controls release timing, authenticates users, records attempts server-side and enforces scoring rules. Client-side timers and hidden HTML are not exam security.

## Current migration status

The existing 169 records remain a legacy seed. Do not silently claim that they satisfy this v2 schema. Migrate each item with explicit unknown/null states, preserve legacy IDs, and keep all items pending review until checked. The new JSON Schemas define the target records. The example tutor guide for M01-Q1 demonstrates the required teaching depth; it is not evidence that every legacy problem already has a tutor guide.
