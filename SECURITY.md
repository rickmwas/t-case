# Security Policy

TerraCase is maintained by **dev mwangi (`@rickmwas`)** and sponsored by **TerraSept Solutions**. Because TerraCase handles sensitive complaints, legal evidence, and financial reconciliation workflows, we take security vulnerabilities seriously.

## Supported Versions

Security fixes are applied to the `main` branch and the latest tagged release.

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues, discussions, or pull requests.**

Send a private report to **[cto@terraseptsolutions.com](mailto:cto@terraseptsolutions.com)** with:

1. A description of the vulnerability and affected component (`apps/api`, `apps/web`, `apps/voice-agent`, or infrastructure).
2. Steps to reproduce or a minimal proof of concept.
3. Potential impact (e.g., cross-case data exposure, authorization bypass, SSRF, secret leakage).

We aim to acknowledge reports within **48 hours** and provide a remediation timeline once triaged.

## Security Design Expectations for Contributors

- Never commit `.env`, API keys, `.demo-accounts.txt`, or real case/personal data.
- Never weaken record-level authorization (`require_case_access`, SQL `WHERE case_id = :id` RAG boundaries) or database invariants.
- Keep `AI_EXTERNAL_PROCESSING_APPROVED=false` by default so unapproved external APIs cannot receive case data.
