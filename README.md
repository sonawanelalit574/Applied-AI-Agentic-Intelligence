# Sahayak AI — Agentic Welfare Intelligence

A runnable multi-agent public-welfare assistance prototype based on the uploaded Sahayak HTML concept.

## What is included

- Responsive web application (desktop/mobile)
- FastAPI backend
- Six cooperating, transparent agents:
  1. Profile Intelligence
  2. Eligibility Reasoning
  3. Clarification
  4. Document Readiness
  5. Action Planning
  6. Safety & Verification
- Nine illustrative scheme records
- Explainable rule results, missing-information questions, document checklist, action roadmap and agent trace
- No API key required for the demo

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

## Run locally (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## API

- `GET /api/health` — health check
- `GET /api/schemes` — demo scheme catalogue
- `POST /api/analyze` — run the agent workflow

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"message":"I am a 45 year old farmer in a village, annual family income 1.5 lakh, no pucca house, and I have a bank account."}'
```

Interactive API documentation: http://127.0.0.1:8000/docs

## Important: prototype and eligibility limitations

This is a demonstration, not an official government service and not an official eligibility engine. The scheme catalogue and criteria are simplified examples to demonstrate agent orchestration. A `criteria_matched` result means only that the limited demo rules matched the entered profile; it does **not** mean the person is eligible or approved. For example, BPL status alone is not sufficient to establish PM-JAY eligibility. State-level criteria, exclusions, updated benefit amounts, documents, and portal workflows must be validated against current official scheme guidelines before public deployment.

Do not collect Aadhaar numbers, OTPs, passwords, full bank credentials, or sensitive documents in this prototype. It does not submit applications, access government databases, or verify beneficiary status. Links open official scheme websites for independent verification.

## Architecture and next production steps

The agent team currently runs as deterministic Python components. This makes the demo reproducible and avoids hallucinated eligibility decisions. To productionize:

1. Replace demo criteria with versioned, reviewed official policy data and effective dates.
2. Add a retrieval layer over official government circulars and scheme guidelines with citations.
3. Add Gemini/ADK for natural-language dialogue and tool selection, while keeping eligibility decisions in a validated deterministic policy service.
4. Add authentication, consent, encryption, audit logs, rate limiting and data-retention controls.
5. Integrate only authorized application/beneficiary APIs; never claim an application was submitted without confirmation.
6. Add human review/escalation for ambiguous or high-impact decisions.
7. Add automated tests and accessibility/language review for English, Hindi and Marathi.

## Project structure

```text
sahayak_ai/
├── app/
│   ├── __init__.py
│   ├── agents.py
│   ├── config.py
│   ├── main.py
│   └── schemes.py
├── static/
│   ├── app.js
│   ├── index.html
│   └── style.css
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```
