# SentinelFlow AI

An intelligent automation governance platform built with Python, Google Gemini, LangChain, Pydantic and Streamlit.

SentinelFlow separates AI-powered task understanding from deterministic risk scoring and policy enforcement. Gemini provides advisory analysis but cannot independently authorize actions. External execution is disabled by design.

## Key Features

- **RiskGuard:** Transparent deterministic criticality classification and risk scoring.
- **PromptShield:** Detects common prompt injection, instruction override and policy-bypass patterns.
- **Safety Enforcement:** Prevents detected medical and patient-safety tasks from being downgraded to low criticality.
- **Gemini Integration:** Uses LangChain and Pydantic structured output for task analysis.
- **Policy Gateway:** Recommends automation restrictions based on criticality.
- **Scenario Similarity:** Uses Scikit-learn TF-IDF and cosine similarity to retrieve relevant synthetic scenarios.
- **Human Oversight:** Requires qualified human review for high-risk tasks.
- **Audit & Reports:** Generates downloadable JSON, CSV and Markdown reports.

## Architecture

Streamlit Interface
       |
Input Validation
       |
PromptShield
       |
       +----------------------+
       |                      |
Gemini + LangChain        RiskGuard
AI Task Analysis         Risk Scoring
       |                      |
       +----------+-----------+
                  |
             Policy Gateway
                  |
            Human Oversight
                  |
            Audit & Reports

External Execution: DISABLED


Requirements
- Python 3.11 recommended
- Google Gemini API key for live analysis
- Internet connection for Gemini API requests
Setup (Windows PowerShell)
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env


Add your Gemini API key to .env:
GEMINI_API_KEY=your_api_key_here


Keep .env private. It is excluded from Git through .gitignore.
Run the Application
streamlit run app.py


Open the local URL displayed by Streamlit.

Enter a task, select its domain, and run the assessment. The application evaluates criticality, calculates risk, obtains Gemini's structured analysis and applies deterministic safety policies.

The Adversarial Lab provides local security checks.
Challenge Coverage
1. Medium-Criticality Automation – E-commerce
Evaluates the feasibility, benefits, disadvantages, risks and mitigation strategies of automating e-commerce workflows such as product categorization, customer support, inventory recommendations and order anomaly detection.
2. High-Criticality Automation – Medical Domain
Evaluates AI-assisted healthcare workflows with emphasis on patient safety, clinical validation, privacy, qualified human oversight and prevention of autonomous medical decisions.
3. Conventional AI vs Quantum Computing
Compares conventional AI and quantum computing across low-, medium- and high-criticality automation, with five comparison points for each level.
Risk Assessment and Safety
Risk scoring is performed locally using deterministic rules based on:
- Task criticality.
- Financial exposure.
- Sensitive information.
- Requested external side effects.
- Prompt injection and policy-bypass signals.
Healthcare and patient-safety indicators enforce a high-criticality safety floor.
Criticality	Policy
Low	Bounded simulation
Medium	AI-assisted analysis with human confirmation for consequential actions
High	Qualified human approval required
Suspicious input	Workflow blocked

The LLM's recommendation cannot override deterministic safety policies.
Testing
Run the automated test suite:
python -m pytest -q


Tests use mocked LLM responses and do not require a live Gemini API key.

Refer to BUILD_VERIFICATION.md and TEST_RESULTS.txt for recorded verification details.
Project Structure
sentinelflow-ai/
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
├── data/
│   └── synthetic_scenarios.json
├── tests/
│   └── test_core.py
├── reports/
├── .streamlit/
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── BUILD_VERIFICATION.md
├── TEST_RESULTS.txt
├── DEMO_SCRIPT.md
├── LICENSE
└── README.md


Limitations and Responsible Use
SentinelFlow AI is an educational hackathon prototype, not a certified production safety system.

PromptShield uses heuristic detection and cannot guarantee detection of every attack. Gemini responses are advisory and may contain inaccuracies. No real medical, financial or external operational actions are executed.

Use synthetic data for demonstrations. Do not upload confidential customer information, credentials or real patient records.

SentinelFlow AI | Intelligent Automation. Responsible Decisions. Human Control.
