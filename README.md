<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
<p align="center"><img src=".github/brand-mark.svg" width="72" alt="Thompson Axiomata"></p>

# AI Use Register

<p align="center"><b>by <a href="https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Brent Alexander Thompson</a> · <a href="https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Thompson Axiomata LLC</a></b><br><a href="https://thompsonaxiomata.com/services?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Services</a> · <a href="https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Offerings</a> · <a href="https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Learn</a> · <a href="https://demo.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Demos</a> · <a href="https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register">Book a call</a></p>

Every organisation using AI needs to answer three questions: **what AI do we run, how risky is each system, and which controls are missing?** This tool answers them from one plain-text file.

- **Register as code:** one `[[system]]` block per AI system, in TOML, kept in Git.
- **Risk tiering:** prohibited / high / limited / minimal, following the shape of the EU AI Act.
- **Control gaps:** a checklist of missing controls mapped to ISO/IEC 42001 Annex A areas.

Standard library only. Python 3.11+.

> **Thompson Axiomata LLC** builds this kind of system for clients. Need an AI register, risk reviews and an ISO/IEC 42001-ready management system for your organisation? [Talk to Brent Alexander Thompson](https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register).

## Quickstart (60 seconds)

```bash
uv sync
uv run ai-register register.example.toml
uv run pytest
```

Output (abridged):

```markdown
| ID | System | Risk tier | Open gaps |
|---|---|---|---|
| AI-001 | Resume screening assistant | high | 4 |
| AI-002 | Website support chatbot | limited | 1 |
| AI-003 | Invoice field extraction | minimal | 0 |

## AI-001 Resume screening assistant (high)

- [ ] A.5 Impact: impact assessment is older than 12 months
- [ ] A.6 Lifecycle: performance and drift monitoring in place
- [ ] A.8 Information: users told they are dealing with AI
- [ ] A.8 Information: incident reporting contact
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
| `--out PATH` | Write the Markdown report to a file |
| `--strict` | Exit 1 if any system has a gap (use it as a CI gate) |

## Layout

```text
src/ai_register/register.py   tiering rules, control catalogue, report
src/ai_register/__main__.py   CLI
register.example.toml         three example systems
tests/                        pytest suite
```

## Scope

The tiers and controls are a deliberately small, readable subset. They help a team start an AI management system (ISO/IEC 42001) and prepare for the EU AI Act. They are not legal advice and do not certify anything. A full engagement tailors the control catalogue, links evidence, and sets review cadences.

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

Created and maintained by **Brent Alexander Thompson**, founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)**: data governance, ontology and AI consulting. [Contact](https://thompsonaxiomata.com/contact?service=AI+Risk+and+Approval+Review&utm_source=github&utm_medium=readme&utm_campaign=ai-use-register) · [About](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register) · [Newsroom](https://thompsonaxiomata.com/newsroom/?utm_source=github&utm_medium=readme&utm_campaign=ai-use-register)

MIT licensed. © 2026 Thompson Axiomata LLC — Brent Alexander Thompson.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
