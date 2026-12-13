# Genius Academy

**A mastery-first learning platform for the journey from foundational knowledge to advanced academic competition.**

Repository: https://github.com/MTarekM/GeniusAcademy

## What is implemented in v0.1

- Responsive public landing page and five academy pathways.
- Structured curriculum data for Mathematics, Physics, Biology, Informatics and Chemistry.
- Separate Mathematics tracks for IMO and university-level Putnam preparation.
- Separate Informatics tracks for IOI and ICPC.
- Searchable curriculum workspace with stage filtering.
- Unit detail views showing prerequisites and learning objectives.
- 49 starter unit lessons across the five subject pathways, each with explanations, worked examples and independent practice.
- Five additional original national-to-international bridge modules, with 20 graduated original problems (Foundation, National, Olympiad), worked reasoning, hints and local solution-note storage. These modules are not yet expert-reviewed.
- 49 starter diagnostic questions (one per unit) with immediate feedback and an 80% initial checkpoint-pass threshold. This is not a validated mastery examination.
- Searchable global resource library covering US, Chinese and international training ecosystems across all five subjects (21 curated links at launch).
- Resource metadata labels official vs community sources, language, access model and competition level; protected materials are linked rather than republished.
- Browser-local progress tracking.

- A unified problem-bank draft has been added on the virtual-classroom feature branch: 169 migrated unique problems (49 diagnostics, 100 independent lesson exercises and 20 advanced-module problems), with generated subject/difficulty counts and provenance/review metadata. These records are not yet wired into the student interface, and all migrated items remain pending independent review.
- GitHub Actions workflow for GitHub Pages deployment.

## Run locally

Because the curriculum and lesson data are loaded as JSON with `fetch`, serve the repository through a local web server rather than opening `index.html` as a `file://` URL.

For example, with Python installed:

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Deployment

The workflow in `.github/workflows/deploy.yml` deploys the repository to GitHub Pages on pushes to `main`. In repository Settings → Pages, select **GitHub Actions** as the build and deployment source if it is not already selected.

Expected URL: https://mtarekm.github.io/GeniusAcademy/

Check the Actions tab for the actual deployment status.

## Academic scope and content policy

The current release is an early functional foundation. All 49 curriculum units now have a starter lesson and diagnostic question, but lesson depth, question volume, expert verification and competition-specific coverage remain incomplete. The five new advanced modules are original teaching material aligned to US, Chinese and international competition topics, but have not yet been independently reviewed and are not a complete gold-medal curriculum. The resource library is a curated starting index, not an exhaustive national-team syllabus; every link and its access conditions should be periodically rechecked. The roadmap documents the work still required: multi-level practice sets, validated solutions, richer assessment formats, student accounts, adaptive review and AI-assisted tutoring.

Genius Academy must not promise medals. Copyrighted books, paid courses, proprietary problem banks and solutions must not be republished without permission. Where rights are unclear, link to authorised sources and create original instructional material.

Content integrity checks run automatically before every Pages deployment. See `docs/content-validation.md` for the checks and local command.

See:
- `docs/academic-standards.md`
- `docs/problem-schema.md`
- `docs/platform-roadmap.md`
