# SentinelFlow AI

**Intelligent Automation. Responsible Decisions. Human Control.**

An intelligent automation governance platform built with **Python, Google Gemini, LangChain, Pydantic, and Streamlit**.

SentinelFlow separates AI-powered task understanding from deterministic risk scoring and policy enforcement. Gemini provides advisory analysis but cannot independently authorize actions. External execution is disabled by design.

---

## Key Features

- **RiskGuard:** Transparent, deterministic criticality classification and risk scoring.
- **PromptShield:** Detects common prompt injection, instruction override, and policy-bypass patterns.
- **Safety Enforcement:** Prevents detected medical and patient-safety tasks from being downgraded to low criticality.
- **Gemini Integration:** Uses LangChain and Pydantic structured output for task analysis.
- **Policy Gateway:** Recommends automation restrictions based on task criticality.
- **Scenario Similarity:** Uses Scikit-learn TF-IDF and cosine similarity to retrieve relevant synthetic scenarios.
- **Human Oversight:** Requires qualified human review for high-risk tasks.
- **Audit & Reports:** Generates downloadable JSON, CSV, and Markdown reports.

---

## Architecture

```text
                  SENTINELFLOW AI
                         |
                  Streamlit Interface
                         |
                  Input Validation
                         |
                    PromptShield
                         |
              +----------+----------+
              |                     |
       Gemini + LangChain        RiskGuard
        AI Task Analysis       Risk Scoring
              |                     |
              +----------+----------+
                         |
                   Policy Gateway
                         |
                 Human Oversight
                         |
                   Audit & Reports
                         |
              External Execution
                    DISABLED
```

**Core principle:** AI can analyze and recommend, but deterministic policies govern what is permitted.

---

## Requirements

- Python 3.11 (recommended)
- Google Gemini API key for live analysis
- Internet connection for Gemini API requests

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd SentinelFlow-AI
```

### 2. Create a virtual environment

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the environment

```powershell
Copy-Item .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

**Security note:** Keep `.env` private. It is excluded from Git through `.gitignore`. Never commit API keys or credentials.

---

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

1. Enter a task to be assessed.
2. Select the relevant domain.
3. Run the assessment.
4. Review the criticality, risk score, Gemini analysis, and policy decision.
5. Download the generated reports if required.

The **Adversarial Lab** also provides local security checks.

---

## Challenge Coverage

### 1. Medium-Criticality Automation — E-commerce

Evaluates the feasibility, benefits, disadvantages, risks, and mitigation strategies of automating e-commerce workflows, including:

- Product categorization
- Customer support
- Inventory recommendations
- Order anomaly detection

### 2. High-Criticality Automation — Medical Domain

Evaluates AI-assisted healthcare workflows with emphasis on:

- Patient safety
- Clinical validation
- Data privacy
- Qualified human oversight
- Prevention of autonomous medical decisions

### 3. Conventional AI vs Quantum Computing

Compares conventional AI and quantum computing across low-, medium-, and high-criticality automation, with five comparison points for each level.

---

## Risk Assessment & Safety

Risk scoring is performed locally using deterministic rules based on:

- Task criticality
- Financial exposure
- Sensitive information
- Requested external side effects
- Prompt injection and policy-bypass signals

Healthcare and patient-safety indicators enforce a high-criticality safety floor.

### Automation Policy

| Criticality | Policy |
|---|---|
| **Low** | Bounded simulation |
| **Medium** | AI-assisted analysis with human confirmation for consequential actions |
| **High** | Qualified human approval required |
| **Suspicious Input** | Workflow blocked |

The LLM's recommendation cannot override deterministic safety policies.

**External execution remains disabled across all policy levels.**

---

## Testing

Run the automated test suite:

```bash
python -m pytest -q
```

Tests use mocked LLM responses and do not require a live Gemini API key.

Refer to the following files for recorded verification details:

- `BUILD_VERIFICATION.md`
- `TEST_RESULTS.txt`

---

## Project Structure

```text
sentinelflow-ai/
│
├── app.py
├── sentinelflow/
│   ├── schemas.py
│   ├── security.py
│   ├── risk.py
│   ├── policy.py
│   ├── gemini.py
│   ├── similarity.py
│   ├── engine.py
│   └── reports.py
│
├── data/
│   └── synthetic_scenarios.json
│
├── tests/
│   └── test_core.py
│
├── reports/
├── .streamlit/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
│
├── BUILD_VERIFICATION.md
├── TEST_RESULTS.txt
├── DEMO_SCRIPT.md
├── LICENSE
└── README.md
```

---

## Limitations & Responsible Use

SentinelFlow AI is an educational hackathon prototype, not a certified production safety system.

- PromptShield uses heuristic detection and cannot guarantee detection of every attack.
- Gemini responses are advisory and may contain inaccuracies.
- No real medical, financial, or external operational actions are executed.
- Use synthetic data for demonstrations.
- Do not upload confidential customer information, credentials, or real patient records.

---

**SentinelFlow AI**  
*Intelligent Automation. Responsible Decisions. Human Control.*
