# Phase 1 foundation

## Software requirements

The eventual system should serve authorized organizations with tenant-isolated users,
scanning, deterministic policies, incident review, and auditable access. Later phases
may add explicitly authorized browser and endpoint integrations and forensic workflows.
Security, privacy, accessibility, maintainability, and offline behavior must be
specified and validated before production. Human investigators review alerts; a
detection is not evidence of malicious intent or legal compliance.

**This increment:** accept at most 100,000 characters, scan four rule-based categories,
return masked results with zero-based, end-exclusive Unicode character offsets, and
display them in a local interface. A scan does not persist text, trigger an incident,
or block a transfer. The API rejects malformed and oversized input.

## Architecture

```mermaid
flowchart LR
  U[Authorized user with fictional text] --> UI[React development UI]
  UI -->|same-origin development proxy| API[FastAPI scan API]
  API --> D[Local pattern and checksum detector]
  API -->|masked findings| UI
  DB[(PostgreSQL: planned, disconnected)]
```

The planned production architecture adds an authenticated API, tenant-scoped
PostgreSQL, isolated file workers, a queue, protected object storage, audit logging,
and agent and integration gateways. None are implied by this prototype.

## Data flow

Text is entered in the browser, sent over local HTTP to `/api/v1/scans/text`, checked
in process, and returned as masked findings. Input is not intentionally written to
storage. The browser retains the input until edited, cleared, or closed. Operational
logs and diagnostics must be reviewed before handling real data.

## Intended structure

```text
backend/             API and detection code; tests
frontend/            React application
docs/                specifications and deployment guidance
agents/windows/      planned Windows agent
extensions/browser/  planned browser extension
infra/               planned production deployment assets
```

Only existing directories are implemented. Additional modules should be introduced
when their requirements, integrations, and tests are ready.

## Proposed relational database design

No schema or migrations exist yet. The initial proposed PostgreSQL model is:

```mermaid
erDiagram
  ORGANIZATION ||--o{ USER : contains
  ORGANIZATION ||--o{ POLICY : owns
  ORGANIZATION ||--o{ ENDPOINT : registers
  ORGANIZATION ||--o{ INCIDENT : owns
  INCIDENT ||--o{ DETECTION : includes
  INCIDENT ||--o{ AUDIT_EVENT : references
  ORGANIZATION {
    uuid id PK
    string name
  }
  USER {
    uuid id PK
    uuid organization_id FK
    string email
  }
  POLICY {
    uuid id PK
    uuid organization_id FK
    integer version
  }
  ENDPOINT {
    uuid id PK
    uuid organization_id FK
  }
  INCIDENT {
    uuid id PK
    uuid organization_id FK
    datetime created_at_utc
  }
  DETECTION {
    uuid id PK
    uuid incident_id FK
    string category
  }
  AUDIT_EVENT {
    uuid id PK
    uuid incident_id FK
    datetime created_at_utc
  }
```

Design tenant-aware foreign keys, indexes, access controls, retention, migrations,
and database-level isolation before implementation. This sketch is not a schema or
an assurance of isolation.

## Dependencies and environment

The development containers use Python 3.12, Node 22, and PostgreSQL 16. The project
uses FastAPI, Pydantic, React, TypeScript, and Vite; these projects publish
open-source licenses. See [FastAPI](https://github.com/fastapi/fastapi),
[Pydantic](https://github.com/pydantic/pydantic), [React](https://github.com/facebook/react),
[TypeScript](https://github.com/microsoft/TypeScript), and
[Vite](https://github.com/vitejs/vite). Dependency versions are specified in the
manifests; verify transitive licenses, support status, and vulnerabilities for the
actual locked dependencies before distribution. No external AI service is used.
The optional database password is supplied through `.env`; do not commit it.

GPU observed in the development environment: NVIDIA GeForce GTX 1650, 4 GB VRAM.
No resource-intensive model has been selected.
