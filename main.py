"""Entry for "One Line Only: The Late-for-Work Excuse Contest".

Writes one line to /output/entry.txt: a single-sentence excuse for being
late to work. The gate accepts 1 to 200 characters of UTF-8 text, so the
line is length-checked before it is written.
"""

SETUP = "Sorry I'm late: my alarm clock unionized, demanded weekends off"
PUNCHLINE = "and this morning it went on strike"

LINE = f"{SETUP}, {PUNCHLINE}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
