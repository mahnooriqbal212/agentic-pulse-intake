# Clinic Voice Intake Assistant

A voice assistant (Urdu/English/Roman-Urdu) that talks with a patient **before** the doctor's visit,
collects symptoms and history, and drafts a clear summary for the doctor to review and approve.
It **never diagnoses or prescribes**. It only gathers information.

> Demo uses **synthetic (fake) patient data only**. This is a learning project.

**API docs:** _coming soon_ · **Demo video (2 min):** _coming soon_

## Features
- Consent screen, then voice conversation with live transcript (Urdu or English)
- Agentic RAG: the agent decides when to search clinic guidelines and what to ask next
- AI emergency detection with a "call emergency services" message
- Structured summary: complaint, duration, history, medicines, allergies, red flags
- Doctor review, edit, and approval (human-in-the-loop)
- Four roles: patient, doctor, receptionist, admin, with strict access rules
- Append-only audit log, token blocklist, rate limiting, encrypted sensitive fields

## Architecture
```mermaid
flowchart LR
  P[Patient] --> UI[Streamlit app]
  D[Doctor] --> UI
  R[Receptionist] --> UI
  A[Admin] --> UI
  UI -->|HTTPS + JWT| API[FastAPI backend]
  API --> PG[(PostgreSQL)]
  API --> RD[(Redis)]
  API --> AG[LangGraph agent]
  AG --> PC[(Pinecone guidelines)]
  AG --> LLM[Groq + OpenAI LLMs, Whisper]
  AG -.traces.-> LS[LangSmith]
```

## Tech stack
FastAPI · Streamlit · LangGraph · Groq + OpenAI (LLMs) · Whisper · Pinecone · PostgreSQL · Redis · LangSmith · Docker · GitHub Actions · Render

## Roles
| Role | Can see | Can do |
|---|---|---|
| Patient | Own intake session only | Consent, speak, answer questions |
| Doctor | Own assigned patients and summaries | Review, edit, approve |
| Receptionist | Schedules and intake status only | Manage appointments, send intake links |
| Admin | Staff list and audit log | Create/disable staff accounts |

## Security
Password hashing · short-lived JWT · Redis blocklist for logout/disabled users · role checks enforced in FastAPI ·
login rate limiting and lockout · encrypted sensitive fields · append-only audit log · secrets in env variables ·
HTTPS and strict CORS · role-based security tests with pytest.

## Run locally
```bash
git clone https://github.com/mahnooriqbal212/agentic-pulse-intake
cd agentic-pulse-intake
cp .env.example .env        # then fill in your own keys
docker compose up --build
```
- App: http://localhost:8501
- API docs: http://localhost:8000/docs

## Tests
```bash
docker compose exec backend pytest
```

## Deployment
Render (backend and frontend, Docker) · Neon (PostgreSQL) · Upstash (Redis) · Pinecone ·
GitHub Actions runs tests and redeploys on every push.

## License
PolyForm Noncommercial License 1.0.0. See [LICENSE](LICENSE).