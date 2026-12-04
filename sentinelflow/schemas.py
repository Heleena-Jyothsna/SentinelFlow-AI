"""Validated domain models shared across the application."""
from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

Criticality = Literal["low", "medium", "high"]

class TaskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    task: str = Field(min_length=8, max_length=4000, description="Task to assess")
    domain: str = Field(default="general", min_length=2, max_length=80)
    requested_criticality: Criticality | None = None
    amount: float | None = Field(default=None, ge=0, le=1_000_000_000)
    contains_personal_data: bool = False
    external_action: bool = False

    @field_validator("task")
    @classmethod
    def task_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Task cannot be blank")
        return value

class GeminiTaskAnalysis(BaseModel):
    """Advisory interpretation; never an authorization or final risk decision."""
    model_config = ConfigDict(extra="forbid")
    summary: str = Field(min_length=10, max_length=700)
    extracted_requirements: list[str] = Field(min_length=1, max_length=12)
    benefits: list[str] = Field(max_length=8)
    disadvantages: list[str] = Field(max_length=8)
    risks: list[str] = Field(max_length=10)
    mitigations: list[str] = Field(max_length=10)
    feasibility: Literal["high", "medium", "low"]
    suggested_automation: Literal["automate", "assist", "human_led", "prohibited"]
    uncertainty_notes: list[str] = Field(max_length=8)

class RiskAssessment(BaseModel):
    criticality: Criticality
    score: int = Field(ge=0, le=100)
    severity: Literal["low", "moderate", "high", "critical"]
    factors: list[str]
    classification_basis: list[str]

class PolicyDecision(BaseModel):
    automation_mode: Literal["AUTOMATE_SIMULATION", "ASSIST_ONLY", "HUMAN_APPROVAL_REQUIRED", "BLOCKED"]
    approval_required: bool
    external_execution_allowed: Literal[False] = False
    reasons: list[str]
    permitted_operations: list[str]
    prohibited_operations: list[str]

class AssessmentResult(BaseModel):
    request: TaskRequest
    prompt_security: dict
    ai_analysis: GeminiTaskAnalysis
    risk: RiskAssessment
    policy: PolicyDecision
    scenario_match: dict
    audit_event: dict
