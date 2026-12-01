# AI-DLP Guard

An early development foundation for an authorized enterprise data protection platform.
This first increment is **not a production security product**: it has no authentication,
database integration, file scanning, endpoint monitoring, or blocking enforcement.
See [DEVELOPMENT_STATUS.md](DEVELOPMENT_STATUS.md) and
[SECURITY_LIMITATIONS.md](SECURITY_LIMITATIONS.md).

## What works in this increment

A React interface sends text to a FastAPI service for local, rule-based detection of
email addresses, Indian PANs and IFSCs, and Luhn-valid payment card numbers. Results
contain positions and masked previews, not full matches. The scanner is not a
substitute for a comprehensive DLP system; it can miss sensitive data and produce
false positives.

## Windows setup: local development

1. Install [Python 3.12](https://www.python.org/downloads/), a supported
   [Node.js LTS release](https://nodejs.org/), and Git. The project was developed
   with Python 3.12; see the Vite version's Node requirement in `frontend/package.json`.
2. Open PowerShell in the repository root. Create an isolated Python environment:

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements-dev.txt
   ```

   A virtual environment keeps this project's Python packages separate from others.
3. In the same PowerShell window, start the API:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
   ```

4. Open a second PowerShell window at the repository root and start the interface:

   ```powershell
   Set-Location .\frontend
   npm.cmd ci
   npm.cmd run dev
   ```

   Open `http://127.0.0.1:5173`. The development server forwards `/api` requests
   to the local API. Interactive API documentation is at `http://127.0.0.1:8000/docs`.
   `npm.cmd` avoids PowerShell execution-policy restrictions on `npm.ps1`.
5. To run backend tests, from the repository root:

   ```powershell
   .\.venv\Scripts\python.exe -m pytest backend\tests
   ```

## Docker Compose

Install Docker Desktop and start its Linux container engine. From the repository root:

```powershell
docker compose up --build
```

Open `http://127.0.0.1:5173`. Both published ports bind only to localhost.
To start the **optional, currently unused** development PostgreSQL container, copy
`.env.example` to `.env`, replace its placeholder with a unique development password,
then run `docker compose --profile database up --build`. Do not reuse a production
password. Compose reads `.env` automatically. The application does not yet connect
to this database; no schema or migrations are applied.

To stop the containers, run `docker compose down`. The named database volume is
preserved. Never expose this development configuration to an untrusted network.

## Design and next steps

See [docs/FOUNDATION.md](docs/FOUNDATION.md) for the requirements, planned architecture,
data flow, database design, intended project structure, and dependency references.
Later steps must add authentication, tenant isolation, migrations, safe file
processing, policies, and durable incidents before describing the system as an MVP.
Do not submit real sensitive information to this development build.
