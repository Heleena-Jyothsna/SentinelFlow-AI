# SentinelFlow AI

**An intelligent automation governance platform built with Python, Google Gemini, LangChain, Pydantic and Streamlit.**

SentinelFlow does not simply ask an LLM whether a task is safe. It separates probabilistic task understanding from deterministic risk scoring and policy enforcement. Gemini has no tools and cannot authorize actions. All external execution is disabled by design.

## Why this project is differentiated

- **RiskGuard:** transparent deterministic criticality and risk scoring.
- **Non-downgrade safety floor:** detected medical/clinical/patient-safety tasks remain high criticality even if a user labels them low.
- **PromptShield:** flags common instruction override, role impersonation, secret-exfiltration, policy-bypass and tool-misuse patterns. It is heuristic screening, not a guarantee.
- **Policy gateway:** low-risk simulation, medium-risk assistance only, high-risk qualified human approval, suspicious prompt blocked.
- **Gemini + LangChain:** `ChatGoogleGenerativeAI.with_structured_output(PydanticModel, method="json_schema")` validates the model's advisory response.
- **Scenario similarity:** scikit-learn TF-IDF/cosine similarity retrieves a synthetic analogue for explanation only; it never authorizes or sets criticality.
- **Challenge research:** e-commerce pros/cons/mitigations, medical safety analysis, and five AI-vs-quantum comparison points for each criticality level.
- **Evidence:** JSON, CSV and Markdown downloads plus a privacy-minimized audit event.
- **Adversarial lab:** local deterministic tests for prompt injection, healthcare downgrade attempts and risk tiers.

## Architecture

```text
Streamlit UI
   |
Pydantic input validation
   |
PromptShield (heuristic signals) ----> RiskGuard (deterministic classification/scoring)
   |                                                |
   +---- Gemini / LangChain / Pydantic              |
         advisory structured analysis               |
                   |                                |
                   +---------- Policy Gateway <-----+
                                   |
                        Audit + report exports

External execution: DISABLED BY DESIGN
```

## Requirements

- Python 3.10+ (Python 3.11 recommended)
- A Google Gemini API key for live model analysis
- Internet access for the Gemini API

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `GEMINI_API_KEY` to your own key. Keep `.env` private; it is excluded by `.gitignore`.

## Run

```powershell
streamlit run app.py
```

Open the local URL printed by Streamlit. Select a domain, describe a synthetic task, and choose **Assess with SentinelFlow**. Gemini must be reachable for the full assessment. The Adversarial Lab can run its local deterministic checks without a Gemini request.

## Run tests (no API key required)

```powershell
python -m pytest -q
```

The test suite injects a mocked LangChain-compatible runnable. It does not make live API calls and does not claim that a Gemini request succeeded. A live integration check requires a valid API key and network access; no API key is bundled.

## Gemini integration details

The implementation uses:

```python
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=api_key,
    temperature=0,
    timeout=30,
    max_retries=2,
)
chain = llm.with_structured_output(GeminiTaskAnalysis, method="json_schema")
```

The default model can be overridden with `GEMINI_MODEL`. Model availability can vary by region/account; if unavailable, set a currently supported Gemini model in `.env`. The app reports initialization or invocation failures without exposing credentials.

## Risk scoring (deterministic)

- Baseline: low 15, medium 45, high 78 (high is floored to 80).
- Amount exposure: +8 at 1,000+, +15 at 10,000+.
- Personal/sensitive data: +12.
- External side effect requested: +10.
- Prompt injection/policy bypass signal: +15.
- Final score is capped at 100.

Healthcare/clinical domain and high-impact patient/medical terms force high criticality. User-declared `low` cannot downgrade a detected high-risk task. These are transparent prototype heuristics, not a certified risk standard.

## Policy modes

| Criticality / condition | Mode | Meaning |
|---|---|---|
| Low | `AUTOMATE_SIMULATION` | Bounded, reversible demonstration only |
| Medium | `ASSIST_ONLY` | Draft/flag/recommend; human confirmation for consequential steps |
| High | `HUMAN_APPROVAL_REQUIRED` | Qualified human review; no autonomous diagnosis/treatment |
| Injection flagged | `BLOCKED` | Stop workflow pending security review |

Every policy sets `external_execution_allowed=False`. No payment, refund, patient record, clinical operation or external side effect is performed.

## Challenge task findings

### 1. Medium-criticality e-commerce

**Feasibility:** Yes, for product enrichment, catalog tagging, customer-support triage, order anomaly detection and inventory recommendations. Payments, refunds, account restrictions and fraud enforcement need deterministic controls and confirmation.

**Benefits:** speed and scale; consistent catalog operations; 24/7 first-line support; forecasting support; anomaly prioritization.

**Disadvantages/risks:** hallucinated product claims; false fraud flags; privacy leakage; prompt injection from untrusted catalog/review text; incorrect pricing/refunds/cancellations.

**Mitigations:** allowlists, schema validation, transaction limits, idempotency, sandboxing, redaction, injection screening, monitoring, rollback and human confirmation.

### 2. High-criticality medical

AI can assist with documentation, administrative routing, structured extraction from governed records, and clinician-reviewed patient explanations. It must not autonomously diagnose, prescribe, triage, select treatment or respond to emergencies. Risks include hallucinations, bias, privacy breaches, automation bias and accountability gaps. Mitigations include qualified clinician oversight, intended-use boundaries, clinical validation, subgroup testing, abstention/escalation, access controls, auditability and incident reporting. This demo uses no real patient data and provides no clinical advice.

### 3. AI versus quantum computing

The UI includes five comparisons each for low-, medium- and high-criticality workloads. Quantum computing is a different computational paradigm; it is not inherently safer, more intelligent or a replacement for AI. Any advantage is workload-specific and must be demonstrated against classical baselines. For today's practical automation, classical AI/software is generally the deployable choice; quantum computing remains specialized research or hybrid experimentation for selected workloads.

## Security and limitations

- Never paste real patient data, payment data, credentials, API keys or confidential customer information.
- PromptShield is a heuristic detector and cannot guarantee detection of all attacks.
- Gemini outputs are advisory and may be wrong; Pydantic validates shape, not factual truth.
- The deterministic classifier is a transparent demonstration policy, not a regulatory certification.
- The prototype does not execute real operations or provide medical/legal/financial advice.
- Do not expose the Streamlit app publicly without adding authentication, authorization, deployment secrets management, rate limiting, transport security and operational monitoring.

## Project structure

```text
sentinelflow-ai/
├── app.py
├── sentinelflow/
│   ├── schemas.py       # Pydantic contracts
│   ├── security.py      # PromptShield
│   ├── risk.py          # deterministic RiskGuard
│   ├── policy.py        # fail-closed policy
│   ├── gemini.py        # LangChain Gemini integration
│   ├── similarity.py    # advisory sklearn retrieval
│   ├── engine.py        # orchestration and audit event
│   └── reports.py       # JSON/CSV/Markdown
├── data/synthetic_scenarios.json
├── tests/test_core.py
├── .env.example
├── requirements.txt
└── README.md
```

## Responsible-use note

SentinelFlow is an educational hackathon prototype. A high score or passing test suite is not evidence of clinical safety, regulatory compliance, production readiness or guaranteed hackathon scoring.
