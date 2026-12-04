SentinelFlow AI 🛡️

Intelligent Automation Governance & Risk Assessment Platform
SentinelFlow AI is an intelligent automation governance platform built using Python, Google Gemini, LangChain, Pydantic and Streamlit.
It evaluates automation requests, identifies their criticality, calculates explainable risk scores, recommends appropriate automation strategies and enforces human oversight for high-impact operations.
Rather than allowing an LLM to make safety decisions independently, SentinelFlow separates AI-powered understanding from deterministic risk assessment and policy enforcement.

Key Features
RiskGuard: Deterministic risk scoring and criticality classification.
PromptShield: Detects suspicious instructions, prompt injection and policy-bypass attempts.
Gemini Intelligence: Uses Google Gemini through LangChain for structured task analysis.
Pydantic Validation: Validates AI-generated structured responses.
Human-in-the-Loop: Enforces human approval for high-criticality tasks.
Safety Enforcement: Prevents AI from independently authorizing high-impact operations.
Scenario Similarity: Uses Scikit-learn TF-IDF and cosine similarity to identify similar synthetic scenarios.
Quantum Comparison: Compares conventional AI and quantum computing across low-, medium- and high-criticality tasks.
Adversarial Testing: Evaluates system behavior against suspicious and unsafe requests.
Audit & Reports: Generates downloadable JSON, CSV and Markdown reports.

Architecture:

             Streamlit Dashboard
                     |
             Input Validation
                     |
                 PromptShield
                     |
          +----------+----------+
          |                     |
     Gemini + LangChain     RiskGuard
     AI Understanding     Risk Scoring
          |                     |
          +----------+----------+
                     |
              Policy Gateway
                     |
             Human Approval
                     |
              Audit & Reports

External execution is disabled by design.


Technology Stack:
Technology
Purpose
Python
Core application
Google Gemini
Intelligent task understanding
LangChain
LLM integration
Pydantic
Structured output validation
Streamlit
Interactive dashboard
Scikit-learn
Scenario similarity
Pytest
Automated testing

Challenge Tasks

Task 1: Medium-Criticality E-commerce Automation
Evaluates the feasibility, benefits, disadvantages, risks and mitigation strategies of AI-powered e-commerce automation.
Examples include product categorization, customer-support triage, inventory recommendations and order anomaly detection.

Task 2: High-Criticality Medical Automation
Examines AI-assisted healthcare workflows with a strong emphasis on patient safety, clinical validation, qualified human oversight, privacy and accountability.
The platform does not autonomously diagnose, prescribe or perform medical operations.

Task 3: AI vs Quantum Computing
Provides five meaningful comparison points for each criticality level:
Low-criticality automation
Medium-criticality automation
High-criticality automation
Explains practical applications, limitations, feasibility and the role of hybrid computing.

Security Principles
Deterministic safety policies.
Fail-closed error handling.
Prompt injection screening.
Environment-variable-based API key management.
Structured input and output validation.
Human approval for high-impact tasks.
No real financial or medical operations.
Synthetic scenarios for demonstrations.


Installation and Setup

1. Clone the repository
git clone https://github.com/YOUR_USERNAME/SentinelFlow-AI.git
cd SentinelFlow-AI

2. Create a virtual environment
Windows:

py -3.11 -m venv .venv
.venv\Scripts\activate

3. Install dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt

4. Configure Gemini API
Copy .env.example to .env and configure:

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash

Use a currently supported Gemini model if the configured model is unavailable to your account.
Never commit your .env file or expose your API key.

5. Launch the application
streamlit run app.py

6. Run automated tests
python -m pytest -q

The test suite uses mocked LLM responses and does not require a live Gemini API key.

Project Structure
SentinelFlow-AI/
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
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── BUILD_VERIFICATION.md
├── DEMO_SCRIPT.md
└── README.md

Testing
The project includes automated tests covering:
Criticality classification.
Deterministic risk scoring.
Medical safety escalation.
Prompt injection detection.
Policy enforcement.
Pydantic validation.
Mocked Gemini integration.
Exception handling.

Limitations and Responsible Use
SentinelFlow AI is an educational hackathon prototype, not a certified production safety system.
Gemini responses are advisory and may contain errors. PromptShield uses heuristic detection and cannot guarantee detection of every attack. Risk scores are based on transparent prototype rules rather than a certified regulatory standard.
No real patient records, payment systems or external operational services are accessed.

Project Objective
To demonstrate that intelligent automation should not only understand tasks but also evaluate their risks, enforce safety boundaries and maintain appropriate human control.

Understand intelligently. Assess responsibly. Automate safely.
Built for the Prompt Automation Challenge using Google Gemini and LangChain.
