# Problem bank data dictionary

The core problem bank is `content/problem-bank.v1.json`: problems tied to curriculum units (diagnostics, lesson exercises and advanced-module problems, 191 in total). The large competition archive across all tracks is described in `docs/problem-bank-archive.md`.

## Initial inventory

- **169 unique problems** in the migrated archive.
- 49 diagnostic questions.
- 100 independent lesson exercises.
- 20 graduated advanced-module problems.
- Worked examples are deliberately excluded from the independent-problem count.
- All migrated items remain pending independent subject review.

The generated subject counts are in `content/problem-bank-coverage.v1.json`. They are derived from unique problem IDs and should be regenerated from the bank whenever content changes.

## Record fields

- `id`: stable unique identifier.
- `subject`, `pathway`, `unit`: classification and curriculum relationship. Existing mathematics and informatics units are not automatically assigned to IMO/Putnam or IOI/ICPC-specific tracks where the source curriculum does not distinguish them; they remain on the shared subject pathway.
- `topic`, `subtopic`, `skills`: searchable skill taxonomy.
- `format`, `statement`, `choices`, `correct_choice_index`: response format and question content.
- `difficulty`: provisional numeric scale; `difficulty_label` records the original curriculum level where available.
- `source` and `rights`: provenance and reuse permission. A public URL is not permission to republish.
- `hints`, `solution`: practice support. Solutions must not be shipped to the browser as trusted exam answer keys.
- `marking`: marks and partial-credit scheme. Null means not yet defined; do not invent an official score.
- `review`: publication quality gate.
- `visibility`: intended display timing, not a security boundary.

## Current counts

Counts describe the migrated archive only. They are not evidence of complete past-paper coverage or medal-level breadth. Official past-paper records must be added with verified competition/year/question metadata and rights status. Where reproduction rights are unclear, store bibliographic metadata and an official link rather than copying protected statements or solutions.

## Pathway separation

The top-level bank supports distinct pathway identifiers. Current migrated items inherit their existing subject ID. They must not be relabelled as IMO, Putnam, IOI or ICPC-specific unless the curriculum and problem have been reviewed for that pathway.

## Examination security

The present GitHub Pages application downloads JSON into the browser. Any included answer or solution can be inspected by a student. This archive is suitable for practice and content migration, not secure high-stakes exams. A future exam API must serve exam statements separately from marking keys and validate sessions and submissions server-side.

## Review and publication

Only publish elite-arena or official-past-paper claims after checking correctness, difficulty, provenance and reuse rights. The current records are draft content pending independent review.
