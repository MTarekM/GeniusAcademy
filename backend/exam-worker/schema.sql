CREATE TABLE IF NOT EXISTS papers (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  duration_seconds INTEGER NOT NULL,
  opens_at TEXT,
  closes_at TEXT,
  solutions_release_at TEXT
);
CREATE TABLE IF NOT EXISTS questions (
  paper_id TEXT NOT NULL REFERENCES papers(id),
  position INTEGER NOT NULL,
  prompt TEXT NOT NULL,
  choices TEXT,              -- JSON array, or NULL for a numeric or short answer
  answer TEXT NOT NULL,      -- never sent to the browser before release
  marks INTEGER NOT NULL DEFAULT 1,
  solution TEXT,
  PRIMARY KEY (paper_id, position)
);
CREATE TABLE IF NOT EXISTS attempts (
  id TEXT PRIMARY KEY,
  paper_id TEXT NOT NULL REFERENCES papers(id),
  student_sub TEXT NOT NULL,
  started_at TEXT NOT NULL,
  deadline_at TEXT NOT NULL,
  submitted_at TEXT,
  score INTEGER,
  max_score INTEGER,
  UNIQUE (paper_id, student_sub)
);
CREATE TABLE IF NOT EXISTS responses (
  attempt_id TEXT NOT NULL REFERENCES attempts(id),
  position INTEGER NOT NULL,
  response TEXT,
  correct INTEGER,
  PRIMARY KEY (attempt_id, position)
);
