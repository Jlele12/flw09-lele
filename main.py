"""Famous Last Words Before Prod Breaks - a make.fun one-liner entry.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production. Deterministic by design.
"""

from pathlib import Path

LINE = "Migration's live \u2014 I'm sure nothing reads users.name, except the eleven services I didn't grep for."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
