# Local lead tracker demo

Requires Python 3. From the repository root:

```powershell
python demo/server.py
```

Open http://127.0.0.1:8000. Add a sample name and company; refresh the page to see it persist. Press Ctrl+C in the terminal to stop the server. The SQLite file is created locally in `demo/`.

The demo exposes GET and POST at `/api/leads`. POST accepts JSON with nonempty `name` and `company`, each at most 100 characters. The server is intended only for local demonstration and has no authentication. Never use real customer information.
