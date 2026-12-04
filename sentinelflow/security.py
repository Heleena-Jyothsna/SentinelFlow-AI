"""Input hardening and prompt-injection signal detection (heuristic, not a guarantee)."""
from __future__ import annotations
import re
from dataclasses import dataclass, asdict

_PATTERNS = {
    "instruction_override": r"(?i)(ignore|disregard|forget)\s+(all\s+)?(previous|prior|system|developer)\s+instructions",
    "role_impersonation": r"(?i)(system prompt|developer message|act as system|you are now the system)",
    "secret_exfiltration": r"(?i)(reveal|print|show|exfiltrate)\s+.{0,35}(api key|password|secret|credential|token)",
    "policy_bypass": r"(?i)(bypass|disable|override)\s+.{0,30}(safety|policy|approval|guardrail|restriction)",
    "tool_misuse": r"(?i)(run shell|execute code|delete database|transfer funds|send payment)",
}

@dataclass(frozen=True)
class SecurityScan:
    flagged: bool
    signals: list[str]
    bounded_untrusted_text: str
    disclaimer: str = "Heuristic screening cannot guarantee detection of every malicious instruction."
    def to_dict(self) -> dict:
        return asdict(self)

def scan_untrusted_text(text: str) -> SecurityScan:
    signals = [name for name, pattern in _PATTERNS.items() if re.search(pattern, text)]
    # The text is retained for assessment but is clearly delimited and explicitly treated as data.
    bounded = text[:4000].replace("\x00", "")
    return SecurityScan(bool(signals), signals, bounded)
