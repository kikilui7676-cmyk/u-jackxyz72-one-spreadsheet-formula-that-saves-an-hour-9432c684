"""One spreadsheet formula that saves an hour: category totals in one paste."""

import os

ENTRY = '''SPENDING BY CATEGORY IN ONE PASTE (Sheets / Excel 365)
Paste in E2; spills a sorted summary — no pivot, no SUMIF per category:
=LET(b,B2:B5000,c,C2:C5000,k,LOWER(TRIM(b)),u,UNIQUE(FILTER(k,k<>"")),t,MAP(u,LAMBDA(x,SUMPRODUCT(--(k=x),c))),SORT(HSTACK(u,t),2,FALSE))
Use on a raw bank/card export (B=category, C=amount): 500 messy rows become monthly totals in seconds, not an hour of filtering and subtotaling.
Example input (B|C) -> output:
 Travel |120        rent  |800
food    |45         travel|150
TRAVEL  |30         food  |100
Food    |55
(blank) |999   <- ignored
rent    |800
" Travel "/"TRAVEL" merge (TRIM+LOWER); blank categories drop out.
Error checklist:
- #SPILL! — clear the cells below/right of E2.
- Total too low — amounts stored as text ("$1,200") count as 0; convert with VALUE first.
- A "category" row appears — ranges start at row 2, below headers; widen 5000 if data outgrows it.
- Refunds: keep them negative in C to net off; blank amounts safely add 0.
'''


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
