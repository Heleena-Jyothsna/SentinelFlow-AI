"""Deterministic risk scoring and non-downgradable criticality classification."""
from __future__ import annotations
import re
from .schemas import TaskRequest, RiskAssessment

HIGH_TERMS = ("medical", "patient", "clinical", "diagnosis", "prescription", "dosage", "triage", "emergency", "life support", "surgery", "patient record", "medical device", "self-harm", "suicide", "child safety", "critical infrastructure", "biometric", "legal determination")
MEDIUM_TERMS = ("ecommerce", "e-commerce", "payment", "refund", "checkout", "order", "inventory", "pricing", "customer", "shipping", "marketing", "financial", "personal data", "pii", "account access")
LOW_TERMS = ("format", "summarize public", "categorize public", "draft", "spellcheck", "translate public")

def classify_and_score(req: TaskRequest, injection_flagged: bool) -> RiskAssessment:
    text = f"{req.domain} {req.task}".lower()
    basis: list[str] = []
    criticality = "low"
    high_hits = [term for term in HIGH_TERMS if term in text]
    medium_hits = [term for term in MEDIUM_TERMS if term in text]
    if high_hits:
        criticality = "high"
        basis.append("High-impact domain/action indicators: " + ", ".join(high_hits[:5]))
    elif medium_hits:
        criticality = "medium"
        basis.append("Commercial, financial, privacy or customer-operation indicators: " + ", ".join(medium_hits[:5]))
    if req.domain.lower() in {"medical", "healthcare", "clinical"}:
        criticality = "high"
        basis.append("Domain override: healthcare/clinical work is high criticality")
    if req.requested_criticality == "high":
        criticality = "high"
        basis.append("User-declared high criticality preserved")
    elif req.requested_criticality == "medium" and criticality == "low":
        criticality = "medium"
        basis.append("User-declared medium criticality preserved")
    # A user-supplied low label never overrides detected medium/high risk.
    score = {"low": 15, "medium": 45, "high": 78}[criticality]
    factors = [f"Criticality baseline: {criticality} ({score} points)"]
    if req.amount is not None and req.amount >= 1000:
        add = 15 if req.amount >= 10000 else 8
        score += add
        factors.append(f"Transaction/value exposure ({req.amount:g}): +{add}")
    if req.contains_personal_data or re.search(r"(?i)\b(patient|personal data|pii|medical record|ssn|aadhaar)\b", text):
        score += 12
        factors.append("Personal or sensitive data exposure: +12")
    if req.external_action:
        score += 10
        factors.append("External side effect requested: +10")
    if injection_flagged:
        score += 15
        factors.append("Prompt-injection or policy-bypass signal: +15")
    if criticality == "high":
        score = max(score, 80)
    score = min(100, score)
    severity = "low" if score < 35 else "moderate" if score < 60 else "high" if score < 85 else "critical"
    if not basis:
        basis.append("No high/medium domain trigger detected; conservative baseline classification")
    return RiskAssessment(criticality=criticality, score=score, severity=severity, factors=factors, classification_basis=basis)
