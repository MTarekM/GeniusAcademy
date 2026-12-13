# Genius Academy — Virtual Classroom Product Specification

**Status:** Product/technical specification, not yet implemented.
**Target:** Transform the current static curriculum site into a student-centred virtual classroom.
**Principle:** Evidence of learning, not clicks or time-on-page, determines mastery.

## 1. Product experience

The public landing page remains viewable without an account. Entering the classroom, saving progress, taking exams and accessing a personal dashboard requires Google sign-in.

After authentication, every student lands on a dashboard with:
- Student identity and profile.
- Seven independent pathways: IMO, Putnam, IPhO, IBO, IOI, ICPC and IChO.
- Continue-learning card and next recommended task.
- Subject-level mastery, solved-problem counts, accuracy and points.
- Upcoming/recommended exam simulations.
- Recent attempts, achievements and revision queue.

The student profile should include a display name, Google account subject identifier (stable ID, not email as the database key), optional avatar, selected pathways, current self-assessed level, goals, preferred language, created/last-active timestamps and settings. Do not collect unnecessary personal data.

## 2. Google authentication and Drive persistence

### Sign-in
- Use Google Identity Services and an OAuth 2.0 flow appropriate for a browser-based public client.
- The Google OAuth client ID is public configuration; never embed a client secret in JavaScript or commit secrets.
- Require a valid Google identity before entering the classroom.
- Request Drive authorization only when the student enables cloud saving or first saves progress; explain the requested access.
- Keep access tokens in memory, not localStorage. Support sign-out, token expiry and re-consent.
- Validate identity and authorization state; do not trust a client-supplied email or profile object as proof of identity.

### Drive storage
- Create a clearly named `Genius Academy` folder and a per-student profile/progress JSON file using the narrow `drive.file` scope.
- The file is owned by the student in their Drive and remains under their control. Provide “Sync now”, last-synced status, export/download and disconnect instructions.
- Use a version/revision field and updatedAt timestamp. Detect conflicting edits rather than silently overwriting newer data.
- Keep a small local cache for resilience, but treat Drive as the durable student-owned copy after successful sync.
- Do not store exam answer keys or private authoring data in a student profile file.
- Document what happens if the student revokes Drive access, deletes the file or signs in with a different Google account.

### Architecture warning
GitHub Pages is static hosting. It can host the browser client, but it is not a secure place for OAuth client secrets, trusted score validation, protected answer keys or authoritative multi-device synchronization. For a robust production system, add a small backend/serverless API for identity-token verification, exam-session validation, score integrity, rate limiting and optional teacher/admin functions. If the first release remains backend-free, clearly label scoring and local/browser-side records as client-generated and do not claim strong anti-cheating or tamper resistance.

## 3. Virtual classroom

Each pathway has a classroom with:
- Curriculum map and prerequisite graph.
- Lesson room with concept explanation, worked examples, diagrams/media, guided practice and independent practice.
- Assignment lists and due dates when a teacher/classroom feature is introduced.
- Mastery checks and remediation when a checkpoint is failed.
- Revision queue based on weak skills and spaced retrieval.
- Problem-solving workspace supporting typed answers, mathematical notation, code and file/image uploads where relevant.

Progress must be recorded at the level of pathway, unit, lesson, skill and problem attempt. A lesson marked “read” is not equivalent to mastered.

## 4. Examination hall — authentic simulation

Provide both full-paper simulation and topic-specific timed tests.

Each exam definition must specify:
- Competition/pathway and year or original-paper designation.
- Paper/session name, duration, total marks, sections and question selection rules.
- Permitted materials, calculator policy, language and any discipline-specific instructions.
- Marking scheme, partial-credit rubric, negative marking only where the authentic rules require it.
- Start/end time, accommodations if configured, and whether navigation between questions is permitted.

During an exam:
- Show a visible countdown and clear exam instructions.
- Start the clock only after explicit confirmation.
- Autosave responses locally and sync when possible.
- Support unanswered/answered/flagged states and a question navigator.
- Disable hints, worked solutions and ordinary practice feedback.
- Warn before final submission; handle expiry consistently.
- Randomize only when the source exam permits it. Preserve original order for past-paper simulations.
- Provide an accessible interface and avoid claiming that a browser can prevent all cheating.

After submission:
- Show raw score, percentage, section breakdown, time used and unanswered questions.
- Give question-level review and explanations only after the exam closes.
- For proof-based mathematics and other constructed responses, support rubric-based manual review; do not pretend an exact-match answer key can grade proofs reliably.
- Separate official historical scoring from Genius Academy practice scoring.

## 5. Problem bank and past-problem archive

Create one normalized problem bank across all pathways. Every problem should carry:
- Stable ID, pathway, discipline, topic, subtopic and skill tags.
- Difficulty level: Foundation, National, Olympiad, International Olympiad, and University/advanced where relevant.
- Source type: original academy problem, official past paper, authorised licensed source or external link.
- Competition, year, round, paper and question number when applicable.
- Statement, figures/assets, language, answer format, marks, suggested time, hints, worked solution and marking rubric.
- Rights/provenance metadata: creator, source URL, licence/permission status and attribution requirements.
- Review status, reviewer and last-reviewed date.

Past problems must be searchable and filterable by discipline, competition, year, topic, difficulty and format. Keep source text and solutions only where reuse is permitted. Otherwise store metadata and a link to the authorised source, and create a separately labelled original companion problem. Do not scrape or republish copyrighted books, paid courses or proprietary question banks without permission.

### Coverage counts
Display live counts computed from the actual bank, not manually typed claims:
- Total problems per discipline.
- Total per pathway (IMO and Putnam separate; IOI and ICPC separate).
- Counts by difficulty and topic.
- Past-paper questions versus original academy questions.
- Questions with reviewed solutions versus draft/unreviewed content.

Counts must use unique active problem IDs and disclose whether linked-only records are included. Do not count duplicate variants as separate questions unless substantively distinct.

## 6. Student progress, points and mastery

Record an immutable attempt history with student ID, problem ID, timestamp, response, outcome, earned marks, maximum marks, duration, hints used, exam/practice mode and rubric/reviewer metadata.

Dashboard metrics:
- Problems attempted and solved, with unique-problem and total-attempt counts distinguished.
- Accuracy overall and by pathway/topic/difficulty.
- Earned points and available points.
- Mastery by skill/unit and recent trend.
- Time-on-task as a secondary metric, never a mastery substitute.
- Exam history and score trends.
- Weak areas and recommended next practice.

### Points model
- Each problem has a published maximum mark and rubric.
- Award marks for demonstrated reasoning and partial credit where the format permits.
- Keep raw marks separate from XP/achievement points.
- XP may reward consistent effort, completion and challenge level, but must not distort exam scores.
- Repeated attempts on the same problem do not inflate unique-solved counts. Any XP diminishing rule must be transparent.
- Proofs, essays, lab reasoning and complex code require rubrics or human review when automated marking is not dependable.

Mastery should require performance on fresh problems across more than one attempt, not simply accumulated points. A possible starting rule is at least 80% on a fresh skill checkpoint plus a later retrieval check; calibrate thresholds per discipline and assessment type.

## 7. Olympiad arena — the hardest problems

Create a distinct high-challenge arena with the hardest verified problems across all seven pathways:
- IMO and Putnam: separate collections; Putnam is university-level and must not be blended into the IMO ladder.
- IPhO: advanced theoretical and experimental problems.
- IBO: integrated multi-topic reasoning, data interpretation and experimental analysis.
- IOI: high-constraint algorithmic problems with complexity analysis and executable test cases.
- ICPC: university-level multi-problem sets, implementation and contest strategy.
- IChO: advanced physical, inorganic, organic and analytical chemistry, including quantitative and mechanism-based tasks.

Use explicit difficulty labels and expert review. “Hardest” should be a curated, evidence-based designation, not an unverified marketing label. Include a challenge set only when the statement, solution, scoring rubric and source rights have been checked. Separate official past questions from original academy problems.

## 8. Teacher/admin and content quality

A later teacher/admin role should support class cohorts, assignments, review of constructed responses, announcements and progress reports with role-based access. Do not expose one student's private records to another student.

Every content item needs provenance and a review state: draft, mathematically/scientifically checked, independently reviewed, published. Maintain version history and correction notes. Automated validation should check IDs, schema, source metadata, duplicate problems, answer completeness and pathway references.

## 9. Core data entities

Suggested records:
- `StudentProfile`
- `PathwayEnrollment`
- `CurriculumUnit`, `Lesson`, `Skill`
- `Problem`, `ProblemSource`, `ProblemAsset`, `Solution`, `MarkingRubric`
- `Attempt`, `MasteryRecord`, `Achievement`
- `ExamDefinition`, `ExamSession`, `ExamResponse`, `ExamResult`
- `DriveSyncState`

Use stable IDs and schema versions. Keep problem content separate from student attempts and profile data.

## 10. Delivery roadmap

### Phase 1 — Identity and student persistence
1. Configure Google Cloud OAuth consent screen and web client ID.
2. Implement sign-in/sign-out and classroom route guard.
3. Create Drive folder and profile/progress JSON file with `drive.file`.
4. Add sync state, conflict handling and export/import recovery.

### Phase 2 — Unified problem bank and counts
1. Define and validate the normalized problem schema.
2. Migrate current diagnostics, lesson exercises and advanced modules.
3. Add pathway/topic/difficulty/source filters.
4. Compute live counts and publish coverage dashboard.

### Phase 3 — Progress and points
1. Record each attempt and score.
2. Build student dashboard and topic analytics.
3. Add transparent marks, partial credit and XP separation.
4. Add mastery checks and revision recommendations.

### Phase 4 — Examination hall
1. Build exam definitions and paper assembly.
2. Implement timed sessions, autosave, navigation and submission.
3. Add authentic marking rules and post-exam review.
4. Test interruptions, expiry, reloads, mobile layout and accessibility.

### Phase 5 — Past papers and elite challenge arena
1. Build a rights-cleared past-problem catalogue.
2. Add original high-difficulty problems across every discipline.
3. Commission independent subject-expert review.
4. Publish only reviewed questions with solutions and rubrics.

## 11. Acceptance criteria

The virtual classroom is not complete until:
- A student can sign in with Google and sign out safely.
- The student can open their own Drive profile file and verify it is saved.
- Progress survives browser changes by restoring from Drive.
- Every practice attempt is recorded with marks and metadata.
- Dashboard counts match the unique active problem bank.
- Every discipline and pathway has its own problem counts and coverage view.
- An exam can be started, timed, autosaved, submitted and reviewed reliably.
- Past-paper provenance and reuse rights are visible.
- The elite arena contains reviewed, genuinely challenging material across all seven pathways.
- The interface distinguishes curriculum progress, mastery, XP and examination performance.

## Current-state note

The existing website is a static GitHub Pages application with browser-local progress. Its current diagnostic bank is a small starter set, not a full exam system or comprehensive past-problem archive. This specification describes the required next architecture; none of the Google sign-in, Drive sync, exam hall or full problem-bank capabilities should be described as implemented until they pass the acceptance criteria above.
