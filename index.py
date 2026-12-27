"""Build a chronological catalogue from executed notebooks."""

import json
import re
from pathlib import Path
from urllib.parse import quote

rows = {}
tracks = ("Supervised", "Unsupervised")
for path in Path(".").rglob("*.ipynb"):
    if ".ipynb_checkpoints" in path.parts:
        continue
    assert len(path.parts) == 3 and path.parts[0] in tracks, path
    day = int(re.fullmatch(r"Day-(\d\d)-[a-z0-9-]+\.ipynb", path.name)[1])
    assert 1 <= day <= 21 and day not in rows, path
    doc = json.loads(path.read_text(encoding="utf-8"))
    code = [c for c in doc["cells"] if c["cell_type"] == "code"]
    assert code and all(c["execution_count"] for c in code), path
    assert any(c["cell_type"] == "markdown" for c in doc["cells"]), path
    outputs = [o for c in code for o in c["outputs"]]
    assert not any(o["output_type"] == "error" for o in outputs), path
    result = "".join("".join(o.get("text", "")) for o in code[-1]["outputs"])
    score = re.search(r"^RESULT: ([^|\n]+)$", result, re.M)
    assert score and re.search(r"\d", score[1]), path
    title = path.stem[7:].replace("-", " ").capitalize()
    method = path.parent.name.replace("-", " ")
    rows[day] = (
        f"| {day:02} | [{title}]({quote(path.as_posix())}) | {path.parts[0]} | {method} | {score[1]} |"
    )

assert sorted(rows) == list(range(1, len(rows) + 1)), "Missing day"
lines = [f"**{len(rows)} / 21 notebooks** · 9 foundations · 12 combinations", ""]
if rows:
    lines += [
        "| Day | Problem | Track | Methods | Result |",
        "| ---: | --- | --- | --- | --- |",
    ]
    lines += [rows[n] for n in sorted(rows)]
else:
    lines.append("First study · Linear regression · 28 December 2026")
lines += ["", "### Explore by folder", ""]
for track in tracks:
    lines.append(f"- [{track}]({track}/)")
    for folder in sorted(Path(track).iterdir()):
        if folder.is_dir() and any(folder.glob("Day-*.ipynb")):
            lines.append(
                f"  - [{folder.name.replace('-', ' ')}]({quote(folder.as_posix())}/)"
            )
page = Path("README.md")
before, after = page.read_text(encoding="utf-8").split("<!-- index -->")[::2]
page.write_text(
    before + "<!-- index -->\n" + "\n".join(lines) + "\n<!-- index -->" + after,
    encoding="utf-8",
)
