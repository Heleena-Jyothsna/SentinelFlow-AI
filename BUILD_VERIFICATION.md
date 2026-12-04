# Build verification record

Run date: 2026-12-04 (environment local time)

## Executed checks

- `python -m compileall -q app.py sentinelflow tests` — passed.
- `python -m pytest -q` — **11 passed**.
- Deterministic policy tests — passed, including medical criticality non-downgrade and prompt-injection block-before-model.
- Mocked Gemini/LangChain-compatible runnable tests — passed.

## Not executed in this build environment

- `pip install -r requirements.txt` — attempted; failed because package-index DNS/network access was unavailable.
- Streamlit browser startup — not run because Streamlit is not installed in this environment.
- Live Gemini request — not run because `langchain-google-genai` is not installed and no API key was supplied.

These are environment limitations, not reported as passing checks. Follow README.md on a network-enabled machine to complete installation and live integration verification.
