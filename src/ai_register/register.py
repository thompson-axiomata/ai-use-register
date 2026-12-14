# Thompson Axiomata LLC — Brent Alexander Thompson
"""Load an AI system register, assign a risk tier, and list missing controls.

Tiers follow the shape of the EU AI Act (prohibited / high / limited / minimal).
Controls are a small, plain-language subset inspired by ISO/IEC 42001 Annex A.
This is a starting point for a conversation, not legal advice or a certification.
"""
from __future__ import annotations

import json
import tomllib
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

PROHIBITED_USES = {"social_scoring", "subliminal_manipulation", "realtime_biometric_id"}
HIGH_RISK_DOMAINS = {"employment", "credit", "education", "healthcare",
                     "critical_infrastructure", "law_enforcement", "migration"}

# control key -> (ISO/IEC 42001 Annex A area, plain-language requirement, tiers that need it)
CONTROLS = {
    "owner": ("A.3 Roles", "named accountable owner", {"high", "limited", "minimal"}),
    "purpose": ("A.6 Lifecycle", "documented intended purpose", {"high", "limited", "minimal"}),
    "data_sources": ("A.7 Data", "training / input data sources recorded", {"high", "limited"}),
    "impact_assessment": ("A.5 Impact", "impact assessment dated within 12 months", {"high"}),
    "human_oversight": ("A.9 Use", "human can review or override outputs", {"high"}),
    "monitoring": ("A.6 Lifecycle", "performance and drift monitoring in place", {"high"}),
    "user_disclosure": ("A.8 Information", "users told they are dealing with AI", {"high", "limited"}),
    "incident_contact": ("A.8 Information", "incident reporting contact", {"high", "limited"}),
}


@dataclass
class Assessment:
    id: str
    name: str
    tier: str
    gaps: list[str]


def tier_for(system: dict) -> str:
    """Return prohibited, high, limited or minimal for one register entry."""
    if PROHIBITED_USES & set(system.get("uses", [])):
        return "prohibited"
    if system.get("domain") in HIGH_RISK_DOMAINS or system.get("automated_decisions"):
        return "high"
    if system.get("interacts_with_public") or system.get("generates_content"):
        return "limited"
    return "minimal"


def gaps_for(system: dict, tier: str, today: date) -> list[str]:
    if tier == "prohibited":
        return ["use is prohibited: retire the system or remove the prohibited use"]
    gaps = []
    for key, (area, text, tiers) in CONTROLS.items():
        if tier not in tiers:
            continue
        value = system.get(key)
        if key == "impact_assessment" and value:
            if (today - value).days > 365:
                gaps.append(f"{area}: impact assessment is older than 12 months")
            continue
        if not value:
            gaps.append(f"{area}: {text}")
    return gaps


def assess(path: Path, today: date | None = None) -> list[Assessment]:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    today = today or date.today()
    out = []
    for s in data.get("system", []):
        tier = tier_for(s)
        out.append(Assessment(s["id"], s["name"], tier, gaps_for(s, tier, today)))
    return out


def to_markdown(rows: list[Assessment]) -> str:
    lines = ["# AI system register: control gap report", "",
             "| ID | System | Risk tier | Open gaps |", "|---|---|---|---|"]
    lines += [f"| {a.id} | {a.name} | {a.tier} | {len(a.gaps)} |" for a in rows]
    for a in rows:
        if a.gaps:
            lines += ["", f"## {a.id} {a.name} ({a.tier})", ""] + [f"- [ ] {g}" for g in a.gaps]
    return "\n".join(lines) + "\n"


def to_json(rows: list[Assessment]) -> str:
    """Machine-readable report for dashboards, tickets or a GRC import."""
    return json.dumps([asdict(a) for a in rows], indent=2) + "\n"
# Thompson Axiomata LLC — Brent Alexander Thompson
