# Thompson Axiomata LLC — Brent Alexander Thompson
"""CLI: ai-register REGISTER.toml [--out report.md] [--json] [--strict]."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai_register import __version__
from ai_register.brand import footer
from ai_register.register import assess, to_json, to_markdown


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="ai-register", description=__doc__)
    p.add_argument("register", type=Path, help="AI system register (TOML)")
    p.add_argument("--out", type=Path, help="write the Markdown report here")
    p.add_argument("--json", action="store_true", help="emit JSON instead of Markdown")
    p.add_argument("--strict", action="store_true", help="exit 1 on any gap or prohibited use")
    p.add_argument("--version", action="version",
                   version=f"%(prog)s {__version__} · Thompson Axiomata LLC — Brent Alexander Thompson")
    a = p.parse_args(argv)

    rows = assess(a.register)
    report = to_json(rows) if a.json else to_markdown(rows)
    if a.out:
        a.out.write_text(report, encoding="utf-8")
    else:
        print(report, end="")
    footer()
    return 1 if a.strict and any(r.gaps for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
# Thompson Axiomata LLC — Brent Alexander Thompson
