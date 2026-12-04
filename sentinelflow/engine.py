"""Application orchestration with deterministic policy independent of LLM output."""
from __future__ import annotations
from datetime import datetime, timezone
import hashlib, json, uuid
from .schemas import TaskRequest, AssessmentResult, GeminiTaskAnalysis
from .security import scan_untrusted_text
from .risk import classify_and_score
from .policy import decide_policy
from .similarity import nearest_scenario
from .gemini import GeminiAnalyzer

class SentinelFlowEngine:
    def __init__(self, analyzer=None):
        self.analyzer = analyzer or GeminiAnalyzer()

    def assess(self, req: TaskRequest) -> AssessmentResult:
        scan = scan_untrusted_text(req.task)
        risk = classify_and_score(req, scan.flagged)
        # Never forward an injection-flagged payload to the model. The block response is local.
        if scan.flagged:
            ai = GeminiTaskAnalysis(
                summary="The task was blocked by local security screening before any Gemini request was made.",
                extracted_requirements=["Review the flagged instruction with a security owner"],
                benefits=[],
                disadvantages=["The task cannot proceed until the suspicious content is reviewed"],
                risks=["Instruction override or policy-bypass attempt detected"],
                mitigations=["Remove malicious instructions and resubmit a clean task"],
                feasibility="low",
                suggested_automation="prohibited",
                uncertainty_notes=["Heuristic screening may produce false positives or miss novel attacks"],
            )
        else:
            # Gemini is advisory only. Policy is computed independently and never reads its suggested level.
            ai = self.analyzer.analyze(req)
        policy = decide_policy(req, risk, scan.flagged)
        event = {
            "event_id": str(uuid.uuid4()),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "task_sha256": hashlib.sha256(req.task.encode("utf-8")).hexdigest(),
            "criticality": risk.criticality,
            "risk_score": risk.score,
            "policy_mode": policy.automation_mode,
            "llm_authorized": False,
        }
        return AssessmentResult(request=req, prompt_security=scan.to_dict(), ai_analysis=ai, risk=risk, policy=policy, scenario_match=nearest_scenario(f"{req.domain} {req.task}"), audit_event=event)
