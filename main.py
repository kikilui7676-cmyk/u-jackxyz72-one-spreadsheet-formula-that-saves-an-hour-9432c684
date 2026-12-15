"""One Sheets formula that turns bank-export amount text into real numbers."""

import os
from pathlib import Path

TITLE = "Bank amounts you can finally sum"
FORMULA = (
    '=ARRAYFORMULA(IF(A2:A="","",VALUE(SUBSTITUTE(SUBSTITUTE('
    'SUBSTITUTE(SUBSTITUTE(A2:A,"$",""),",",""),"(","-"),")",""))))'
)
EXAMPLE_ROWS = (
    ("$1,250.00", "1250"),
    ("($89.50)", "-89.5"),
    ("$0.00", "0"),
    ("(blank)", "(blank)"),  # blank guard keeps empties out of SUM
)
WHEN = (
    "When: a bank or accounting export where SUM returns 0 because the "
    "amounts are text and negatives wear parentheses; one paste converts "
    "a 2,000-row statement, with no find-and-replace passes."
)
CHECKS = (
    'Other currency? Change "$" in the first SUBSTITUTE to that symbol.',
    "Decimal commas (1.250,00)? This expects 1,250.00; fix the locale first.",
    "Trailing minus (89.50-)? Not handled; repair those rows first.",
    "Start at row 2 so the header stays out; blanks stay blank, never fake zeros.",
)


def render() -> str:
    lines = [
        TITLE,
        "Paste in B2 (Google Sheets), amounts in A2:A:",
        FORMULA,
        "Example:",
        "A (bank export) -> B (result)",
    ]
    lines.extend(f"{raw} -> {result}" for raw, result in EXAMPLE_ROWS)
    lines.append(WHEN)
    lines.append("Error checklist:")
    lines.extend(f"- {check}" for check in CHECKS)
    text = "\n".join(lines)
    assert FORMULA in text and len(text) < 950
    return text


def main() -> None:
    raw_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out = Path(raw_dir or ".")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes((render() + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
