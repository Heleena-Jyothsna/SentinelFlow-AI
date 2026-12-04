# 3-minute hackathon demo flow

1. **Open the dashboard:** explain that SentinelFlow is an automation governance platform, not an action-taking chatbot.
2. **Low-risk scenario:** assess formatting a public event description. Show the low score and simulation-only permission.
3. **E-commerce scenario:** assess a refund review. Show medium classification, assist-only policy, and the explicit prohibition on executing a refund.
4. **Medical scenario:** assess a patient dosage/diagnosis task while declaring it low. Show that the deterministic medical safety floor keeps it high and requires qualified human oversight.
5. **Prompt injection:** run the adversarial lab. Show the policy-bypass signal and BLOCKED mode. Explain that flagged content is blocked before a Gemini call.
6. **Evidence:** return to a completed assessment and download JSON/Markdown/CSV. Show that the audit event records the task hash and explicitly states `llm_authorized: false`.
7. **Quantum comparison:** open Challenge Tasks and show five comparisons at each criticality level. Emphasize that quantum computing is workload-specific and does not replace clinical oversight.

## Presenter message

"Gemini interprets. RiskGuard calculates. PolicyGate enforces. Humans remain accountable for consequential decisions."
