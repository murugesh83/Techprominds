-- Front desk: one row per paying company, one row per job a homeowner submits.
CREATE TABLE desk_clients (
 id TEXT PRIMARY KEY,                 -- short slug used in the embed snippet
 company TEXT NOT NULL,
 phone TEXT NOT NULL DEFAULT '',
 city TEXT NOT NULL DEFAULT '',
 job_email TEXT NOT NULL,             -- where new jobs are emailed
 accent TEXT NOT NULL DEFAULT '#c2410c',
 services_json TEXT NOT NULL DEFAULT '[]',
 faq_json TEXT NOT NULL DEFAULT '[]',
 allowed_origins TEXT NOT NULL,       -- comma-separated, e.g. https://acmehvac.com,https://www.acmehvac.com
 active INTEGER NOT NULL DEFAULT 1,
 created_at INTEGER NOT NULL
);
CREATE TABLE desk_jobs (
 id TEXT PRIMARY KEY,
 client_id TEXT NOT NULL,
 payload TEXT NOT NULL,
 urgent INTEGER NOT NULL DEFAULT 0,
 created_at INTEGER NOT NULL,
 sent INTEGER NOT NULL DEFAULT 0,
 attempts INTEGER NOT NULL DEFAULT 0,
 lease_until INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX desk_jobs_pending ON desk_jobs(sent, attempts);
CREATE INDEX desk_jobs_client ON desk_jobs(client_id, created_at);
