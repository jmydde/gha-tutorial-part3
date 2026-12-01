"""Build a one-page static site into _site/."""

import os
from datetime import UTC, datetime
from pathlib import Path

from greet import greet

title = os.environ.get("SITE_TITLE", "Greetings")
commit = os.environ.get("GITHUB_SHA", "local")[:7]
built = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")

html = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>{title}</title></head>
<body>
  <h1>{title}</h1>
  <p>{greet("world")}</p>
  <p>Built from commit {commit} at {built}.</p>
</body>
</html>
"""

out = Path("_site")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(html)
print(f"Wrote {out / 'index.html'}")
