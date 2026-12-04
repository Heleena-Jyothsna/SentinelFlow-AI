"""Portable report renderers."""
import csv, io, json
from .schemas import AssessmentResult

def render_json(result: AssessmentResult) -> str:
    return json.dumps(result.model_dump(mode="json"), indent=2, ensure_ascii=False)

def render_markdown(result: AssessmentResult) -> str:
    r, p, a = result.risk, result.policy, result.ai_analysis
    lines = ["# SentinelFlow AI Assessment", "", f"**Criticality:** {r.criticality.upper()}  ", f"**Risk score:** {r.score}/100 ({r.severity})  ", f"**Policy:** {p.automation_mode}", "", "## Task interpretation", a.summary, "", "## Extracted requirements"]
    lines += [f"- {x}" for x in a.extracted_requirements]
    for title, items in [("Benefits", a.benefits), ("Disadvantages", a.disadvantages), ("Risks", a.risks), ("Mitigations", a.mitigations), ("Deterministic risk factors", r.factors), ("Policy reasons", p.reasons)]:
        lines += ["", f"## {title}"] + [f"- {x}" for x in items]
    lines += ["", "## Safety notice", "This is an advisory simulation. No external action is executed. High-impact decisions require qualified human oversight."]
    return "\n".join(lines)

def render_csv(result: AssessmentResult) -> str:
    buf = io.StringIO(); writer = csv.DictWriter(buf, fieldnames=["criticality", "risk_score", "severity", "policy_mode", "approval_required", "summary"]); writer.writeheader()
    writer.writerow({"criticality": result.risk.criticality, "risk_score": result.risk.score, "severity": result.risk.severity, "policy_mode": result.policy.automation_mode, "approval_required": result.policy.approval_required, "summary": result.ai_analysis.summary})
    return buf.getvalue()
