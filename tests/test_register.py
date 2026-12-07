# Thompson Axiomata LLC — Brent Alexander Thompson
"""Tiering and gap rules against the example register."""
from datetime import date
from pathlib import Path

from ai_register.__main__ import main
from ai_register.register import assess, tier_for

EXAMPLE = Path(__file__).resolve().parent.parent / "register.example.toml"
TODAY = date(2026, 12, 7)


def test_tiers():
    assert tier_for({"uses": ["social_scoring"], "domain": "employment"}) == "prohibited"
    assert tier_for({"domain": "credit"}) == "high"
    assert tier_for({"automated_decisions": True}) == "high"
    assert tier_for({"generates_content": True}) == "limited"
    assert tier_for({}) == "minimal"


def test_example_gaps():
    rows = {a.id: a for a in assess(EXAMPLE, TODAY)}
    assert rows["AI-001"].tier == "high"
    assert any("older than 12 months" in g for g in rows["AI-001"].gaps)
    assert any("monitoring" in g for g in rows["AI-001"].gaps)
    assert rows["AI-002"].tier == "limited"
    assert rows["AI-002"].gaps == ["A.8 Information: incident reporting contact"]
    assert rows["AI-003"].tier == "minimal" and rows["AI-003"].gaps == []


def test_cli(tmp_path):
    out = tmp_path / "gaps.md"
    assert main([str(EXAMPLE), "--out", str(out)]) == 0
    assert "| AI-001 | Resume screening assistant | high |" in out.read_text()
    assert main([str(EXAMPLE), "--strict", "--out", str(out)]) == 1
# Thompson Axiomata LLC — Brent Alexander Thompson
