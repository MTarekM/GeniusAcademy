# Secure exam mode: backend proposal

Status: proposal, with a worker skeleton in `backend/exam-worker/`. Nothing is deployed, and the site works without it.

## Why a backend is needed

The site is static. Anything sent to the browser can be read by the student, including answer keys, and any timer in the browser can be changed. A trusted exam needs four things the browser cannot provide:

1. **Verified identity.** The server checks the student's Google ID token, so results belong to a real account.
2. **Hidden answer keys.** Exam questions are sent without answers; grading happens on the server.
3. **A server clock.** The server records the start time and refuses answers after the deadline.
4. **Tamper-resistant results.** Scores are written by the server, not by the student's browser.

Even with this, an online exam is not invigilated. A student can still get outside help. Results should be labelled "server-timed online exam", not "proctored".

## Recommended hosting: Cloudflare Workers with D1

| Option | Cost at small scale | Notes |
| --- | --- | --- |
| **Cloudflare Workers + D1 (recommended)** | Free: 100,000 requests a day, D1 with 5 GB, 5 million row reads and 100,000 row writes a day | Paid plan from $5 a month for 10 million requests. No server to manage. Works with a GitHub Pages front end. |
| Firebase (Firestore + Cloud Functions) | Functions need the pay-as-you-go plan | Good tooling, but needs a billing account from the start for functions. |
| Supabase free tier | Free | Free projects pause after a period without activity, which is risky for exam days. |
| A small VPS | Monthly fee | Needs updates, backups and security work. |

Figures are from Cloudflare's pricing page as read on 13 December 2026: https://developers.cloudflare.com/workers/platform/pricing/

For a few hundred students taking a few exams each, the free tier is enough: one exam is about 3 requests per student.

## Design

- **Front end:** the existing site. An exam page signs the student in with Google (the same client ID as Drive sync), then calls the worker.
- **Worker endpoints:**
  - `POST /exam/start` with `{paperId}`: verifies the ID token, creates an attempt with the server start time and deadline, returns the questions without answers.
  - `POST /exam/submit` with `{attemptId, answers}`: refuses late or repeated submissions, grades against the server-held key, stores the score.
  - `GET /exam/result/{attemptId}`: returns the student's own result, and solutions only after the paper's release time.
- **Database (D1):** tables `papers`, `questions` (with keys), `attempts` and `responses`. Schema in `backend/exam-worker/schema.sql`.
- **Answer keys:** exam questions must not appear in the public repository, because `content/problem-bank.v1.json` publishes solutions. Exam papers are loaded into D1 from a private file.
- **Identity:** the worker checks the token's audience equals the academy's client ID and uses Google's stable `sub` as the student key.

## What is built and what the operator must do

Built (free, no account needed): this proposal, the D1 schema and a worker skeleton with the three endpoints and server-side timing and grading.

The operator must:

1. Create a Cloudflare account (free) and install the `wrangler` command-line tool.
2. Create a D1 database and apply `schema.sql`.
3. Set `GOOGLE_CLIENT_ID` and `ALLOWED_ORIGIN` in `wrangler.toml`, then deploy with `wrangler deploy`.
4. Write private exam papers and load them into D1.
5. Add an exam page on the site that calls the worker (planned next once the worker exists).
