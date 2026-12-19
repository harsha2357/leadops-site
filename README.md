# LeadOps

LeadOps explores tools for organizing leads and customer operations. This repository currently includes a static landing page and an independent, local-only lead-tracking demo.

## What's here

- `index.html` — public landing page
- `privacy-policy.html` — existing privacy policy page
- `demo/` — small Python, SQLite, and browser-based lead tracker
- `docs/ARCHITECTURE.md` — current architecture and possible next steps
- `docs/DEMO.md` — instructions for running the demo

## Try the demo

With Python 3 installed, run `python demo/server.py`, then visit http://127.0.0.1:8000. Add sample leads and refresh to see them persist in a local SQLite database. Press Ctrl+C to stop.

The demo has no login, AI, messaging integration, or production security. It is designed for local use with sample data only; do not deploy it publicly or use real customer information. The static landing page is separate from the demo.
