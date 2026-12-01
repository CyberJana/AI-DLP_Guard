# Development status

## Implemented

- Local, stateless text scan API and React scan interface.
- Pattern detection for email, PAN, IFSC, and Luhn-valid 13–19 digit payment cards.
- Masked result previews and character offsets; request body is not intentionally persisted.
- Development Docker Compose services for frontend, backend, and optional PostgreSQL.

## Validation

- Backend: six tests passed on Python 3.12; the test client reported a dependency
  deprecation warning.
- Frontend: TypeScript and Vite production build passed.
- The development UI server and API proxy were exercised over localhost.
- Compose configuration was validated, but containers were not run because Docker
  Desktop's Linux engine was unavailable.
- Dependency audits of the frontend and resolved backend runtime requirements
  reported no known vulnerabilities at the time of this check. Python transitive
  dependencies are not locked and must be audited again when installed.
- No precision, recall, performance, or production-readiness benchmarks have been
  established.

## Planned, not implemented

- Database connectivity, schema migrations, organization onboarding, authentication,
  authorization, tenant isolation, policy enforcement, file scanning, and incidents.
- All agent, browser extension, AI/ML, forensics, integrations, compliance workflows,
  alerts, analytics, subscription, and commercial functionality.

## Unsupported

This increment does not monitor or block browser, email, cloud, USB, or endpoint
activity. It does not provide legal compliance, data residency guarantees, or
forensic evidence integrity.
