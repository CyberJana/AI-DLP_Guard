# Security limitations

This is a development prototype, not a production deployment.

- There is no authentication, authorization, tenant isolation, rate limiting, TLS,
  audit trail, incident persistence, retention control, malware scanning, or secrets
  management. Localhost binding is not an authentication mechanism.
- Text is sent to the API over local HTTP and held in browser and server process
  memory. The app does not intentionally save it, but browser extensions, operating
  system processes, proxies, or crash diagnostics may expose it. Use fictional data.
- Pattern matching is incomplete and can have false positives and false negatives.
  PAN and IFSC format checks do not prove an identifier exists. A Luhn-valid number
  does not prove a card exists. There are no multilingual or ML models.
- This scanner provides detection only. It does not intercept transfers or enforce
  policies, and must not be used as a security control.
- The Compose configuration is for local development. PostgreSQL is optional and
  disconnected. Persistent volumes are not encrypted by this project.
- File scanning and isolation are not implemented. Do not send untrusted files.
- Future threat modeling must cover compromised endpoints, malicious uploads, bypass,
  stolen credentials, cross-tenant exposure, log tampering, and malicious AI inputs.
  Legal requirements and dependency licensing must be rechecked before production.
