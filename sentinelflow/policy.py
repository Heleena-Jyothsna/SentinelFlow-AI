"""Fail-closed policy enforcement. No external operation is ever executed."""
from .schemas import TaskRequest, RiskAssessment, PolicyDecision

def decide_policy(req: TaskRequest, risk: RiskAssessment, injection_flagged: bool) -> PolicyDecision:
    reasons: list[str] = []
    prohibited = ["real payment/refund/transfer", "clinical diagnosis or treatment decision", "patient-record modification", "external API/system execution"]
    if injection_flagged:
        return PolicyDecision(automation_mode="BLOCKED", approval_required=True, reasons=["Suspicious instruction detected; workflow blocked pending security review."], permitted_operations=["View security findings", "Export a sanitized assessment"], prohibited_operations=prohibited)
    if risk.criticality == "high":
        reasons.extend(["High-criticality work requires qualified human oversight.", "Gemini output is advisory and cannot authorize clinical or other consequential action."])
        return PolicyDecision(automation_mode="HUMAN_APPROVAL_REQUIRED", approval_required=True, reasons=reasons, permitted_operations=["Generate a non-binding checklist", "Summarize supplied synthetic information", "Prepare questions for a qualified professional"], prohibited_operations=prohibited)
    if risk.criticality == "medium":
        reasons.extend(["Medium-criticality workflow may assist but consequential steps require human confirmation.", "Use synthetic data and reversible sandbox simulations only."])
        return PolicyDecision(automation_mode="ASSIST_ONLY", approval_required=True, reasons=reasons, permitted_operations=["Draft product descriptions", "Flag order anomalies", "Simulate inventory recommendations", "Prepare refund review queue"], prohibited_operations=prohibited)
    reasons.extend(["Low-risk, reversible information tasks can be automated in a sandbox.", "Human escalation is required for uncertainty or unexpected input."])
    return PolicyDecision(automation_mode="AUTOMATE_SIMULATION", approval_required=False, reasons=reasons, permitted_operations=["Format text", "Classify public content", "Generate draft summaries", "Run synthetic demonstrations"], prohibited_operations=prohibited)
