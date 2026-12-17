<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
<p align="center"><img src=".github/brand-mark.svg" width="72" alt="Thompson Axiomata"></p>

# AI Use Register

<p align="center"><b>by <a href="https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Brent Alexander Thompson</a> · <a href="https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Thompson Axiomata LLC</a></b><br><a href="https://thompsonaxiomata.com/services?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Services</a> · <a href="https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Offerings</a> · <a href="https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Learn</a> · <a href="https://demo.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Demos</a> · <a href="https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Book a call</a></p>

**Know what AI you run, how risky each system is, and which controls are missing, from one plain-text file.**

<p align="center"><img src="docs/demo-output.png" width="860" alt="Gap report: three AI systems with risk tiers and missing controls"></p>

## Why it matters

ISO/IEC 42001 and the EU AI Act both start with the same step: an inventory of AI systems with a risk rating and the controls each one needs. Most organisations keep that in a spreadsheet nobody updates. This tool keeps it as code in Git and turns it into a checklist on every run.

- **Register as code:** one `[[system]]` block per AI system, in TOML.
- **Risk tiering:** prohibited / high / limited / minimal, following the shape of the EU AI Act.
- **Control gaps:** missing controls mapped to ISO/IEC 42001 Annex A areas.

## How it works

<p align="center"><img src="docs/how-it-works.png" width="860" alt="Register to risk tier to control catalogue to gap report"></p>

Standard library only: no dependencies beyond Python 3.11+.

> **Thompson Axiomata LLC** builds this kind of system for clients. Need an AI register, risk reviews and an ISO/IEC 42001-ready management system for your organisation? [Talk to Brent Alexander Thompson](https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register).

## Quickstart (60 seconds)

```bash
uv sync
uv run ai-register register.example.toml
uv run ai-register examples/consumer-lender.toml --json
uv run pytest
```

## Register fields

| Field | Effect |
|---|---|
| `id`, `name` | Required identifiers |
| `domain` | `employment`, `credit`, `education`, `healthcare`, `critical_infrastructure`, `law_enforcement` or `migration` makes the system **high** risk |
| `automated_decisions` | `true` makes the system **high** risk |
| `uses` | Any of `social_scoring`, `subliminal_manipulation`, `realtime_biometric_id` makes it **prohibited** |
| `interacts_with_public`, `generates_content` | `true` makes the system at least **limited** risk |
| `owner`, `purpose`, `data_sources`, `impact_assessment`, `human_oversight`, `monitoring`, `user_disclosure`, `incident_contact` | Controls; which ones are required depends on the tier |

## Options

| Flag | Purpose |
|---|---|
| `--out PATH` | Write the report to a file |
| `--json` | Emit JSON (id, name, tier, gaps) for dashboards or a GRC import |
| `--strict` | Exit 1 if any system has a gap (use it as a CI gate) |

## Project layout

| Path | Purpose |
|---|---|
| `src/ai_register/register.py` | Tiering rules, control catalogue, report |
| `src/ai_register/__main__.py` | Command-line interface |
| `register.example.toml` | Three example systems |
| `examples/` | Industry registers: healthcare clinic, consumer lender (includes a prohibited use) |
| `tests/` | pytest suite |

## Scope and next steps

The tiers and controls are a deliberately small, readable subset. They help a team start an AI management system (ISO/IEC 42001) and prepare for the EU AI Act. They are not legal advice and do not certify anything. Client engagements tailor the control catalogue, link evidence and set review cadences.

## Design notes

Diagrams of the rules and data flow are in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Work with Thompson Axiomata

Need an AI register, risk reviews and an ISO/IEC 42001-ready management system for your organisation?

- [AI Risk and Approval Review](https://thompsonaxiomata.com/services/ai-risk-approval-review?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [AI Ethics Assessment](https://thompsonaxiomata.com/services/ai-ethics-assessment?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [AI Strategy and Advisory](https://thompsonaxiomata.com/services/ai-strategy-advisory?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [AI ethics and risk starter](https://thompsonaxiomata.com/resources/ai-ethics-risk-starter?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [Sample AI risk decision brief](https://thompsonaxiomata.com/resources/sample-ai-risk-decision-brief?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [AI policy watch](https://thompsonaxiomata.com/resources/ai-policy-watch/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- [Learn hub (free lessons)](https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)
- **[Start a conversation with Brent →](https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)**

---

Created and maintained by **Brent Alexander Thompson**, expert ontologist and founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)**: data governance, ontology and AI consulting. [Contact](https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register) · [About](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register) · [Newsroom](https://thompsonaxiomata.com/newsroom/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)

MIT licensed. © 2026 Thompson Axiomata LLC — Brent Alexander Thompson.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
