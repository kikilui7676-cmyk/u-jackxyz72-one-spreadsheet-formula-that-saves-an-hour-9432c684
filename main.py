import os

SECTIONS = [
    "One paste turns a messy list into a sorted unique list with counts (Sheets / Excel 365)",
    "Formula - put it in C2, with your messy list in A2:A:",
    '=LET(u,SORT(UNIQUE(FILTER(A2:A,A2:A<>""))),HSTACK(u,MAP(u,LAMBDA(x,COUNTIF(A2:A,x)))))',
    "Example: A2:A7 = Ana, Budi, Ana, Citra, Budi, Ana  ->  C2:D4 = Ana 3 / Budi 2 / Citra 1",
    "Use when: cleaning sign-ups, orders or tags, instead of sorting, deduping and counting by hand.",
    "Checklist: keep the cells right of and below C2 empty or the spill shows #REF!; "
    "blank rows are filtered out; text '7' and number 7 count as different values; "
    "keep the header in row 1 and data from A2 down.",
]


def build_entry() -> str:
    return "\n".join(SECTIONS)


if __name__ == "__main__":
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")
