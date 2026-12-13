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
- Authored foundational lessons for an initial unit in each subject, with worked examples and independent practice.
- Starter diagnostic questions with immediate feedback and an 80% mastery threshold for assessed units.
- Browser-local progress tracking.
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

The current release is an early functional foundation, not a complete curriculum or competition archive. The roadmap documents the work still required: full lesson coverage, verified solutions, richer assessment formats, student accounts, adaptive review and AI-assisted tutoring.

Genius Academy must not promise medals. Copyrighted books, paid courses, proprietary problem banks and solutions must not be republished without permission. Where rights are unclear, link to authorised sources and create original instructional material.

Content integrity checks run automatically before every Pages deployment. See `docs/content-validation.md` for the checks and local command.

See:
- `docs/academic-standards.md`
- `docs/problem-schema.md`
- `docs/platform-roadmap.md`
