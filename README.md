<div align="center">

<img src="docs/assets/terracase-logo.svg" alt="TerraCase Logo" width="420" />

<br />

**AI-assisted complaints management, investigation, and ADR platform**  
Open-source civic legal infrastructure — originally built for the **Advocates Complaints Commission of Kenya** workflow  
Maintained by **[@rickmwas](https://github.com/rickmwas)** · Sponsored by **TerraSept Solutions**

[![Python](https://img.shields.io/badge/Python-3.13-3776ab?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-16-black?logo=next.js&logoColor=white)](https://nextjs.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16+pgvector-4169e1?logo=postgresql&logoColor=white)](https://postgresql.org)
[![LiveKit](https://img.shields.io/badge/LiveKit-WebRTC-orange?logo=webrtc&logoColor=white)](https://livekit.io)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-194%20passing-brightgreen)](apps/api/tests)

---

*A production-grade platform for intake, registry review, investigation,  
alternative dispute resolution, finance, and AI-assisted document intelligence —  
all in a single role-aware application.*

</div>

---

## What TerraCase does

Public-interest ombudsmen, bar associations, regulatory commissions, and legal-aid bodies handle formal complaints across email threads, shared folders, and institutional memory. **TerraCase** replaces that with a structured, auditable, AI-augmented case-management platform (originally designed around the **Advocates Complaints Commission of Kenya** workflow). Every stage is modelled as a first-class domain object. Every state transition is recorded. Every document is extracted, embedded, and made searchable. The system enforces one active investigator per case, one accepted settlement per referral, and one audit log entry per mutation — not as application rules but as database invariants.

The AI layer is an assistance layer, not a decision layer. A RAG-grounded triage assessment surfaces relevant statutory provisions and flags missing information. An investigator's briefing is generated from indexed evidence, not from a model's training data. Every AI output is labelled `verified: false` and held for human review.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Browser (HTTPS)                               │
│                    Next.js 16  •  React 19  •  TypeScript            │
│   8 role portals  •  LiveKit WebRTC voice  •  OpenAPI BearerAuth    │
└─────────────────────┬───────────────────────────┬───────────────────┘
                      │ JSON REST + Bearer token   │ LiveKit WebRTC
                      ▼                            ▼
┌─────────────────────────────┐   ┌────────────────────────────────┐
│   FastAPI  /api/v1          │   │   LiveKit Server               │
│   Python 3.13  •  Pydantic  │   │   (self-hosted, Apache 2.0)    │
│   Argon2  •  JWT  •  CORS   │◄──┤   ws://livekit:7880            │
│   Redis rate limiter        │   └────────────────────────────────┘
│   Magic-byte file guard     │             ▲
│   ClamAV malware scanner    │             │ LiveKit Agents SDK
│   S3-compatible storage     │   ┌─────────┴──────────────────────┐
└─────────────┬───────────────┘   │   Voice Agent  (Python)        │
              │                   │   Groq Whisper STT             │
              │  SQLAlchemy async │   Groq LLaMA 3.3 LLM           │
              ▼                   │   Kokoro-82M TTS               │
┌─────────────────────────────┐   │   DPA consent  •  OTP verify  │
│   PostgreSQL 16 + pgvector  │   └────────────────────────────────┘
│   15 Alembic migrations     │
│   Partial unique indexes    │   ┌────────────────────────────────┐
│   ADR settlement guard      │   │   Background Worker  (Python)  │
│   Document chunks (384-dim) │   │   Document extract  •  OCR     │
│   Institutional corpus      │◄──┤   Email delivery  •  TTS       │
└─────────────────────────────┘   │   RAG indexing  •  Reminders   │
              ▲                   │   Voice OTP delivery           │
              │                   └────────────────────────────────┘
┌─────────────┴──────────────┐
│   Redis 7                  │
│   Distributed rate limit   │
│   Worker job queue         │
└────────────────────────────┘
```

---

## Complaint lifecycle

```
                    ┌──────────────────┐
                    │  COMPLAINANT     │
                    │  submits         │
                    └────────┬─────────┘
                             │
                    ┌────────▼─────────┐
                    │  REGISTRY        │
                    │  completeness    │◄──── request information ◄─────┐
                    │  check           │                                 │
                    └────────┬─────────┘                     COMPLAINANT responds
                             │
               ┌─────────────▼──────────────┐
               │  REGISTRY registers CASE   │
               │  assigns INVESTIGATOR      │
               └─────────────┬──────────────┘
                             │
          ┌──────────────────▼─────────────────────┐
          │              INVESTIGATION              │
          │  Notes  •  Findings  •  Interviews     │
          │  Evidence observations  •  Briefings   │
          │  RAG search over evidence + statutes   │
          └──────────┬────────────────┬────────────┘
                     │                │
          ┌──────────▼───┐    ┌───────▼──────────┐
          │   ADR        │    │  RESOLUTION /    │
          │  Referral    │    │  CLOSURE         │
          │  Sessions    │    └──────────────────┘
          │  Settlement  │
          └──────────┬───┘
                     │
          ┌──────────▼──────────┐
          │  FINANCE            │
          │  Obligations        │
          │  Payments  •  Recon │
          └─────────────────────┘
```

---

## Role portals

| Portal | Role | Capability |
|---|---|---|
| `/complainant` | Complainant | Submit complaints, upload evidence, track status, view financials, join voice calls |
| `/registry` | Registry Officer | Review queue, assess completeness, register cases, assign investigators |
| `/investigator` | Investigator | Notes, findings, interviews, briefings, RAG evidence search |
| `/adr` | ADR Officer | Referrals, sessions, settlement agreements, party consent |
| `/finance` | Finance Officer | Obligations, instalments, transactions, reconciliation |
| `/advocate` | Advocate | Assigned cases, case responses |
| `/admin` | Administrator | User management, audit log, jobs, system status |
| `/reports` | Huduma Staff + Admin | Complaint/case aggregates, financial summaries |

---

## Interface preview

| Registry Dashboard | Investigator Dashboard |
|---|---|
| ![Registry Dashboard](docs/assets/dashboard-registry.png) | ![Investigator Dashboard](docs/assets/dashboard-investigator.png) |
| **ADR Mediation Dashboard** | **Administration Dashboard** |
| ![ADR Dashboard](docs/assets/dashboard-adr.png) | ![Admin Dashboard](docs/assets/dashboard-admin.png) |

---

## AI and RAG

TerraCase runs a two-corpus retrieval-augmented generation system entirely from your own infrastructure at zero recurring AI cost.

```
┌───────────────────────────────────────────────────────────┐
│                 RAG Pipeline                               │
│                                                            │
│  Document upload                                           │
│       │                                                    │
│       ▼  Worker                                            │
│  Magic-byte check → ClamAV scan → Extract text            │
│       │  (pymupdf / pytesseract)                           │
│       ▼                                                    │
│  Chunk (500–900 chars, 150-char overlap)                   │
│       │                                                    │
│       ▼                                                    │
│  FastEmbed paraphrase-multilingual-MiniLM-L12-v2 (local)  │
│       │  384-dim embeddings, no data leaves the server     │
│       ▼                                                    │
│  pgvector cosine-distance index                            │
│       │                                                    │
│       ▼                                                    │
│  GET /cases/{id}/ai/search?q=...                           │
│       │                                                    │
│       ├─ Semantic search (vector cosine)                   │
│       ├─ Lexical search (PostgreSQL FTS)                   │
│       └─ Reciprocal rank fusion → re-rank → top-k         │
│                                                            │
│  Returns: [{corpus_type, document_id, page_number,         │
│            content, score, citation_code, verified:false}] │
└───────────────────────────────────────────────────────────┘
```

**Two corpora, strictly isolated:**

- **Institutional** — Advocates Act (Cap. 16) excerpts, ACC procedure notes. Shared read-only across all authorized staff. No complainant data ever enters this corpus.
- **Case evidence** — uploaded complaint documents. Access controlled per-case by role and assignment. The SQL `WHERE case_id = :id` filter is the isolation boundary — not application logic.

**Grounded assessment (optional, requires Groq key):**

When `AI_PROVIDER=groq` and `AI_EXTERNAL_PROCESSING_APPROVED=true`, complaint triage retrieves relevant institutional chunks and injects them into the Groq LLM prompt as numbered citations. The model must cite `[1]`, `[2]` etc. in its explanation. All outputs are labelled `verified: false`.

---

## Voice agent

Complainants who prefer voice communication can join a real browser call with the TerraCase AI assistant — zero telephony cost, zero simulation.

```
Complainant's browser
        │
        │  WebRTC (LiveKit)   ← self-hosted, Apache 2.0, free
        ▼
LiveKit Room
        │
        ├─ Silero VAD  (built-in, CPU, <5ms/frame)
        │
        ├─ Groq Whisper STT  (whisper-large-v3-turbo)
        │   Free tier: 7,200 audio-seconds/day
        │
        ├─ Groq LLaMA 3.3 LLM  (function-calling)
        │   Free tier: 1,000 req/day
        │   Tools: get_complaint_status, record_verbal_response,
        │           request_human_transfer, end_call
        │
        └─ Kokoro-82M TTS  (via Kokoro-FastAPI, Apache 2.0, CPU)
            Falls back to edge-tts when Kokoro is not running
```

**Call flow:**

1. Registry creates an information request → worker generates a 6-digit OTP → complainant receives a notification with a `/voice/{sessionId}` link.
2. Complainant opens the link, reads the DPA consent screen, clicks **I agree**.
3. Browser joins the LiveKit room. The agent joins automatically.
4. Agent plays the consent disclosure word-for-word, waits for verbal "yes".
5. Agent asks for complaint reference + OTP. Verifies against the stored hash.
6. Agent reads the complaint status and can record verbal responses.

Kenya Data Protection Act compliance: disclosure is mandatory at call start, consent is recorded before any data step, the caller phone number is stored only as a SHA-256 hash, and consent-declined calls store no transcript.

---

## Technology stack

<div align="center">

![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![WebRTC](https://img.shields.io/badge/LiveKit_WebRTC-333333?style=for-the-badge&logo=webrtc&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

</div>

<br />

| Layer | Technology | Notes |
|---|---|---|
| **Frontend** | Next.js 16 · React 19 · TypeScript | App Router, `output: "standalone"` for Docker |
| **API** | FastAPI 0.115 · Pydantic 2 · Python 3.13 | Async, OpenAPI + BearerAuth |
| **ORM / migrations** | SQLAlchemy 2 async · Alembic 1.14 | 15 migrations, single head |
| **Database** | PostgreSQL 16 + pgvector | Partial unique indexes, enum constraints, vector search |
| **Cache / queue** | Redis 7 | Distributed rate limiter, background job queue |
| **Worker** | Python asyncio loop | Document extract, OCR, TTS, email, voice reminders, RAG indexing |
| **Embeddings** | FastEmbed `paraphrase-multilingual-MiniLM-L12-v2` | 384-dim, fully local, $0 |
| **Vector search** | pgvector cosine + PostgreSQL FTS | Hybrid RRF, two-corpus ACL isolation |
| **LLM / STT** | Groq (free tier) | LLaMA 3.3 70B · Whisper Large V3 Turbo |
| **TTS** | Kokoro-82M (Apache 2.0) | 82M params, CPU, streams sentence-by-sentence |
| **Voice transport** | LiveKit self-hosted (Apache 2.0) | WebRTC, zero cost |
| **Auth** | Argon2 · JWT · HttpOnly cookies | Redis rate limiter, CSRF origin validation, service JWT |
| **Storage** | Local filesystem (dev) · S3-compatible (prod) | ClamAV malware scanning, magic-byte MIME validation |
| **Email** | SMTP | Password reset, voice OTP, notification delivery |
| **CI** | GitHub Actions | pytest · alembic check · Next.js lint/typecheck/build |

---

## Repository structure

```
Terracase/
├── apps/
│   ├── api/                        FastAPI backend
│   │   ├── app/
│   │   │   ├── api/routes/         HTTP route handlers (15 modules)
│   │   │   ├── core/               Config, DB, security, rate limit
│   │   │   ├── models/             SQLAlchemy ORM (35+ tables)
│   │   │   ├── schemas/            Pydantic request/response models
│   │   │   ├── services/           Voice, storage, RAG, AI, email, documents
│   │   │   ├── scripts/            bootstrap_admin, seed_institutional_corpus
│   │   │   └── worker.py           Background job processor
│   │   ├── migrations/             15 Alembic migrations
│   │   ├── tests/                  194 tests (171 SQLite + 15 Postgres)
│   │   ├── requirements.txt
│   │   └── .env.example
│   │
│   ├── voice-agent/                LiveKit Agents service
│   │   ├── agent.py                AgentSession pipeline entrypoint
│   │   ├── tools.py                TerraCase function tools
│   │   ├── app_client.py           Service JWT + API client
│   │   ├── livekit.yaml            LiveKit server config
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   │
│   └── web/                        Next.js 16 frontend
│       └── src/
│           ├── app/                17 route groups (8 role portals)
│           ├── components/         Auth provider, workspace UI, dashboards
│           └── lib/                API client, type helpers
│
├── docs/
│   ├── runbook.md                  ← Start here for local dev + going live
│   ├── developer-setup.md          Local development environment guide
│   ├── architecture.md             System design and component decisions
│   ├── api-documentation.md        API endpoints and auth overview
│   ├── database-design.md          PostgreSQL schema and invariants
│   ├── security.md                 Threat model, controls, known risks
│   ├── workflows.md                Complaint lifecycle and role boundaries
│   ├── assets/                     Brand logo and dashboard screenshots
│   └── legal-corpus/               Institutional legal corpus fixtures
│
├── docker-compose.yml              postgres · redis · api · worker · web
│                                   livekit · voice-agent · kokoro (profile)
│                                   clamav (profile)
└── .github/workflows/ci.yml        Backend + frontend CI
```

---

## Quick start (5 minutes)

> New to TerraCase? Pick **Path A** to try the full app in containers, or **Path B** if you want hot-reload for coding. Full operational details are in **[docs/runbook.md](docs/runbook.md)** and **[docs/developer-setup.md](docs/developer-setup.md)**.

### Path A — Full stack via Docker Compose (fastest for new users)

```bash
git clone https://github.com/rickmwas/t-case.git
cd t-case
cp .env.example .env              # PowerShell: Copy-Item .env.example .env
# Edit .env and set a random JWT_SECRET_KEY (32+ chars), e.g. via: openssl rand -hex 32

docker compose up -d postgres redis api worker web
docker compose exec api alembic upgrade head
docker compose exec api python -m app.scripts.seed_demo
```

Open **http://localhost:3000** and sign in with any of the 8 seeded demo roles written to `apps/api/.demo-accounts.txt` (or create your own admin with `docker compose exec api python -m app.scripts.bootstrap_admin`).

### Path B — Local development (hot reload for contributors)

#### 1. Start infrastructure

```bash
docker compose up -d postgres redis
# Exposes Postgres+pgvector on localhost:5433 and Redis on localhost:6380
```

#### 2. Set up and run the API + worker

```bash
cd apps/api
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env              # set JWT_SECRET_KEY (matches port 5433 / 6380)
alembic upgrade head
python -m app.scripts.seed_demo   # creates 8 demo role accounts in .demo-accounts.txt
python -m app.scripts.seed_institutional_corpus
python -m app.worker &            # background worker (downloads ~150MB FastEmbed on first run)
uvicorn app.main:app --reload --port 8000
```

#### 3. Start the frontend

```bash
# From repo root
npm install
npm run dev:web
```

| Endpoint | URL |
|---|---|
| Frontend | http://localhost:3000 |
| API | http://localhost:8000 |
| Interactive docs | http://localhost:8000/docs |
| Health | http://localhost:8000/api/v1/health |

#### 4. (Optional) Start the voice stack

```bash
docker compose up -d livekit

cd apps/voice-agent
cp .env.example .env              # set GROQ_API_KEY (free at console.groq.com)
pip install -r requirements.txt
python agent.py dev
```

---

## Tests

```bash
# Backend — SQLite (fast, ~2 min, no Postgres required)
cd apps/api && pytest -q -m "not postgres"

# Backend — Postgres integration
export POSTGRES_TEST_DATABASE_URL=postgresql+asyncpg://terracase:terracase@localhost:5433/terracase_test
pytest -q -m postgres

# Frontend
npm test && npm run typecheck:web && npm run lint:web
```

**Current:** 194 tests collected · 171 SQLite pass · 15 Postgres pass · 0 failures.

---

## Security model

TerraCase implements defense in depth across six layers:

| Layer | Implementation |
|---|---|
| **Transport** | HTTPS-only in production; `AUTH_COOKIE_SECURE=true` enforced at startup |
| **Authentication** | Argon2 password hashing · JWT access tokens (60 min) · HttpOnly refresh cookies (14 days, rotation on use, revocation on logout) |
| **Rate limiting** | Redis-backed sliding window (10 auth requests/min/IP across all workers) |
| **CSRF** | Origin header validation on `/refresh` and `/logout` |
| **Authorization** | Role guards + record-level ownership checks on every mutating endpoint; `require_case_access` dependency verified across all five case route modules |
| **File safety** | Magic-byte MIME validation before storage · ClamAV integration (profile-gated) · S3 private storage in production |
| **Secrets** | Production startup validator rejects all known placeholder values for JWT, LiveKit, and voice service secrets |
| **Data isolation** | RAG cross-case isolation enforced in SQL (`WHERE case_id = :id`); complainant scope excludes institutional corpus — verified by 7 Postgres endpoint isolation tests |
| **Audit** | Append-only `AuditLog` table covers login, complaint mutations, case assignments, role changes, voice calls |

---

## Going live

The full checklist is in **[docs/runbook.md § 10](docs/runbook.md#10-going-live--production-checklist)**. The critical gates:

1. **Rotate every secret** — `JWT_SECRET_KEY`, `LIVEKIT_API_SECRET`, `VOICE_SERVICE_SECRET`, Postgres password. Use `openssl rand -hex 32`.
2. **Set `APP_ENV=production`** — the startup validator rejects placeholder secrets automatically and blocks startup.
3. **TLS everywhere** — Caddy (auto-cert) or Nginx + Certbot. HTTP must not be reachable from the internet.
4. **Replace local storage** — set `STORAGE_PROVIDER=s3` with MinIO (self-hosted, Kenya DPA compliant) or AWS S3.
5. **Enable email** — `EMAIL_PROVIDER=smtp` for password reset and voice OTP delivery.
6. **AI approval gate** — keep `AI_EXTERNAL_PROCESSING_APPROVED=false` until a DPA assessment is complete. RAG search, embeddings, and voice ASR work at $0 without this flag.
7. **Set `VOICE_REAL_MODE=true`** — this lifts the synthetic-reference restriction after testing.

A minimal production VPS (2 vCPU, 4 GB RAM, Ubuntu 24.04) costs approximately **€4/month** on Hetzner. Full deployment steps are in [docs/runbook.md § 11](docs/runbook.md#11-infrastructure-going-live-on-a-vps).

---

## Documentation

| Document | Description |
|---|---|
| [docs/runbook.md](docs/runbook.md) | Local dev, Docker Compose, voice agent, going live, ops, troubleshooting |
| [docs/developer-setup.md](docs/developer-setup.md) | Step-by-step local developer environment setup |
| [docs/architecture.md](docs/architecture.md) | System design and component decisions |
| [docs/api-documentation.md](docs/api-documentation.md) | REST API overview, authentication, and conventions |
| [docs/database-design.md](docs/database-design.md) | PostgreSQL + pgvector data model and invariants |
| [docs/security.md](docs/security.md) | Threat model, controls, known risks |
| [docs/workflows.md](docs/workflows.md) | Complaint lifecycle and role boundaries |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Branch policy, ownership areas, PR process |

---

## Contributing & community

Contributions are welcome under the **Apache-2.0** license!

1. Read **[CONTRIBUTING.md](CONTRIBUTING.md)** and our **[Code of Conduct](CODE_OF_CONDUCT.md)**.
2. Fork the repository, branch off `main`, and open a pull request using the PR template.
3. Ensure CI passes (`api` + `web` jobs) and never commit `.env`, credentials, or real case data.

Areas of ownership: **backend API**, **frontend**, **AI/RAG/document intelligence**, **infrastructure/DevOps**, **voice agent**, **integration/QA**.

Report security vulnerabilities privately per **[SECURITY.md](SECURITY.md)** — do not open a public issue. Contact: **[cto@terraseptsolutions.com](mailto:cto@terraseptsolutions.com)**.

---

<div align="center">

---

Built and maintained by **dev mwangi ([@rickmwas](https://github.com/rickmwas))**  
Sponsored by **TerraSept Solutions** — building civic infrastructure for East Africa  
Contact: [cto@terraseptsolutions.com](mailto:cto@terraseptsolutions.com)

*Licensed under the [Apache License 2.0](LICENSE) · See [NOTICE](NOTICE).*  
*AI outputs are unverified assistance. Human review is required for all institutional decisions.*

</div>
