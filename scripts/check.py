"""Validate the published studio pages and stage them for existing build checks."""
from pathlib import Path
import shutil
import sys

root = Path(__file__).resolve().parents[1]
site = root / "docs"
pages = {
    "index.html": "Avior Studio",
    "games/index.html": 'href="/fieldsofrevik/"',
    "devtools/index.html": "Avior Studio",
    "identity/index.html": "Avior Studio",
    "fieldsofrevik/index.html": "Fields of Revik",
}
assert (site / ".nojekyll").is_file(), "static assets require .nojekyll"
for page, text in pages.items():
    assert text in (site / page).read_text(encoding="utf-8"), f"missing {text!r} in {page}"

assert sys.argv[1:] in ([], ["--build"]), "usage: check.py [--build]"
if sys.argv[1:]:
    output = root / ".artifacts/dist"
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(site, output)
print("Validated the studio pages and Fields of Revik")
