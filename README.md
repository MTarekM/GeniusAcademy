# Genius Academy

**A mastery-first learning platform for the journey from foundational knowledge to advanced academic competition.**

Repository: https://github.com/MTarekM/GeniusAcademy  
Live site: https://mtarekm.github.io/GeniusAcademy/

## Current release

- Responsive public landing page and seven academy pathways: Mathematics, Physics, Biology, Informatics, Chemistry, Chess and Reasoning (IQ-style).
- A shared seven-level ladder (L0 Start to L6 Elite) with placement rules, milestones and per-track benchmarks. See `docs/level-framework.md`.
- A fast-track plan with hour estimates, mastery gates, mock exams benchmarked against official past papers and a pilot study protocol. See `docs/fast-track-and-evidence.md`.
- Chess runs from the rules of the game to master and grandmaster preparation. Reasoning trains pattern, spatial, logic and quantitative puzzles on a 0–200 difficulty index, which is a practice scale and not an IQ score.
- Separate Mathematics pathways for IMO and university-level Putnam preparation; separate Informatics pathways for IOI and ICPC.
- Searchable curriculum workspace, stage filters, unit prerequisites and browser-local progress.
- 51 starter unit lessons with explanations, worked examples and independent exercises.
- 51 diagnostic questions, one per authored unit. The 80% checkpoint threshold is provisional and is not a validated mastery examination.
- Thirteen original competition-bridge modules with 42 graduated problems, including top-level modules for IMO, Putnam, IPhO, IBO, IOI, IChO, chess calculation and reasoning invariants. The 22 newest problems are not yet in the problem archive below. Their content and solutions still require independent subject-expert review.
- A unified bank of 169 unique problems: 49 diagnostics, 100 lesson exercises and 20 advanced-module problems. Formats include single-choice, short-answer, proof, numerical, derivation, data interpretation, reasoning and algorithm tasks.
- A searchable problem archive with subject, difficulty and text filters; source, rights and academic-review metadata are retained.
- Guided tutor mode is available on all 169 bank problems. One item (M01-Q1) has a bespoke authored tutor guide. The other 168 use a transparent, subject-aware guided scaffold with staged prompts, progressive hints, a recorded solution, and a transfer exercise where one exists in the lesson data.
- Tutor responses and attempts are saved only in the current browser. The tutor does not automatically grade free-text work, provide adaptive AI dialogue, certify mastery or sync progress between devices.
- A resource registry maps official archives, syllabi and community/expert resources across IMO, Putnam, IPhO, IBO, IOI, ICPC and IChO. It is a curated research index, not a claim that every source has been ingested or licensed.
- Mock olympiads (`#/mocks`): Genius Academy versions of real competitions in their real format, timing and scoring, with our own problems and full worked solutions, a timer, automatic marking for answer papers, self-marking schemes for proof papers and comparison with recent real cut-offs. First papers: AMC 10, AMC 12, AIME and IMO. Answer keys are checked by `tools/mocks/build_all.py`; see `tools/validate-mocks.mjs`.
- GitHub Actions checks JavaScript syntax and curriculum/content integrity before publishing to GitHub Pages.

## Important limitations

This is a functional early release, not a complete gold-medal training curriculum.

- The 169 problems are a starter/migrated bank, not a comprehensive archive of official past papers. The records remain pending independent review.
- The generic tutor scaffolds teach a repeatable problem-solving process; they are not substitutes for expert-authored, problem-specific instruction or an AI tutor.
- No Google OAuth client ID has been configured. Google sign-in and student-owned Drive synchronisation are not active.
- There is no backend, trusted identity verification, server-side scoring, secure exam hall, anti-cheating service, programming judge or teacher dashboard. Static GitHub Pages cannot provide tamper-resistant examinations.
- Do not interpret local browser progress or practice scores as verified academic records.

## Run locally

Because curriculum and lesson data are loaded as JSON with `fetch`, serve the repository through a local web server rather than opening `index.html` as a `file://` URL.

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Deployment

The workflow in `.github/workflows/deploy.yml` deploys `main` to GitHub Pages after JavaScript syntax and content validation. Check the Actions tab for the latest run.

## Academic scope and content policy

The pathways are intended to progress from foundations toward advanced competition work, but no pathway should be labelled complete until its prerequisite map, full syllabus coverage, varied assessment formats, verified solutions, marking rubrics and independent expert review are in place. IMO proof writing, Putnam university mathematics, IPhO experimental work, IBO data/practical reasoning, IOI/ICPC executable programming tasks and IChO practical/theoretical work require distinct assessment designs.

Genius Academy must not promise medals. Copyrighted books, paid courses, proprietary problem banks and solutions must not be republished without permission. Where rights are unclear, link to authorised sources and create original instructional material.

See:
- `docs/level-framework.md`
- `docs/fast-track-and-evidence.md`
- `docs/academic-standards.md`
- `docs/problem-schema.md`
- `docs/problem-bank-architecture-v2.md`
- `docs/elite-olympiad-source-map.md`
- `docs/google-drive-setup.md`
- `docs/platform-roadmap.md`
