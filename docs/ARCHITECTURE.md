# LeadOps architecture

## Current public repository

The public landing page (`index.html`) and privacy policy are static HTML. They do not implement lead capture or AI. The separate `demo/` directory contains an intentionally small, local-only full-stack lead tracker.

```text
Browser (demo/index.html)
        | GET /api/leads, POST /api/leads
        v
Python HTTP server (demo/server.py, localhost only)
        |
        v
SQLite database (demo/leads.sqlite3, created locally)
```

The browser sends JSON to the Python API. The API validates the name and company and stores records using parameterized SQL. The browser renders text as text, not HTML.

## Boundaries and next steps

This demo has no authentication, authorization, multi-user separation, AI, messaging integration, deployment configuration, or production security controls. Do not expose it to the internet or enter real customer data. A production version would need an authenticated API, per-tenant authorization, managed storage, security review, monitoring, backups, and a reviewed privacy policy. These are future considerations, not implemented features.
