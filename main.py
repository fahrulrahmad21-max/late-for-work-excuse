"""Entry for "One Line Only: The Late-for-Work Excuse Contest".

Writes one line to /output/entry.txt: a single-sentence excuse for being
late to work. The gate accepts 1 to 200 characters of UTF-8 text, so the
line is length-checked before it is written.

The line is assembled from three beats — the apology, the cause and the
twist — so each part can be tuned without touching the others.
"""

APOLOGY = "Sorry I'm late"
CAUSE = "my alarm clock unionized and demanded weekends off"
TWIST = "this morning it went on strike"

LINE = f"{APOLOGY}: {CAUSE}, and {TWIST}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
