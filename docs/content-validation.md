# Content validation

The GitHub Pages deployment runs `node tools/validate-content.mjs` before publishing.

The validator checks:

- Unique subject, unit, lesson and question identifiers.
- Required curriculum fields and supported stages.
- Prerequisite references, same-subject relationships and cycles.
- Diagnostic question references, choice arrays and answer indexes.
- Lesson references, estimated study time, sections, worked examples and exercises.

A failed check exits with a non-zero status and prevents deployment.

## Run locally

From the repository root, with Node.js installed:

```bash
node tools/validate-content.mjs
```

The current validator reports structural integrity, not academic correctness. Subject experts must still review the mathematical proofs, scientific explanations, problem difficulty, answer keys, source rights and competition-syllabus alignment. Passing validation is not an academic endorsement.
