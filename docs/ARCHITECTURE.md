<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
# How the register is assessed

Every `[[system]]` entry in the TOML register goes through the same two steps: assign a risk tier, then list the controls that tier needs but the entry lacks.

## Tiering

```mermaid
flowchart TD
  S["[[system]] entry"] --> P{"uses include social_scoring,<br>subliminal_manipulation or<br>realtime_biometric_id?"}
  P -- yes --> PR["prohibited"]
  P -- no --> H{"high-risk domain or<br>automated_decisions = true?"}
  H -- yes --> HI["high"]
  H -- no --> L{"interacts_with_public or<br>generates_content?"}
  L -- yes --> LI["limited"]
  L -- no --> MI["minimal"]
```

## Controls by tier

| Control | ISO/IEC 42001 area | high | limited | minimal |
|---|---|:-:|:-:|:-:|
| `owner` | A.3 Roles | ✓ | ✓ | ✓ |
| `purpose` | A.6 Lifecycle | ✓ | ✓ | ✓ |
| `data_sources` | A.7 Data | ✓ | ✓ | |
| `impact_assessment` (≤ 12 months old) | A.5 Impact | ✓ | | |
| `human_oversight` | A.9 Use | ✓ | | |
| `monitoring` | A.6 Lifecycle | ✓ | | |
| `user_disclosure` | A.8 Information | ✓ | ✓ | |
| `incident_contact` | A.8 Information | ✓ | ✓ | |

A **prohibited** system gets one gap only: retire it or remove the prohibited use.

## Data flow

```mermaid
flowchart LR
  T["register.toml"] --> A["assess()"]
  A --> TI["tier_for()"] --> G["gaps_for()"]
  G --> MD["Markdown checklist"]
  G --> J["--json for dashboards / GRC"]
  G --> X["--strict: exit 1 in CI"]
```

---

Written by **Brent Alexander Thompson**, expert ontologist and founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=docs&utm_campaign=ai-use-register)**.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
