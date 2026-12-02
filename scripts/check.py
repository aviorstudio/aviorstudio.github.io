"""Validate the published studio redirects and stage them for existing build checks."""
from pathlib import Path
import shutil
import sys

root = Path(__file__).resolve().parents[1]
site = root / "docs"
routes = ("", "games/", "devtools/", "identity/", "fieldsofrevik/")
assert (site / ".nojekyll").is_file(), "redirects require .nojekyll"
for route in routes:
    page = site / route / "index.html"
    target = f"https://www.avior.studio/{route}"
    html = page.read_text(encoding="utf-8")
    for marker in (
        f'<link rel="canonical" href="{target}">',
        f'http-equiv="refresh" content="0; url={target}"',
        f'new URL("{target}")',
        "location.replace(target.href)",
        f'<a href="{target}">',
    ):
        assert marker in html, f"missing {marker!r} in {page}"

assert sys.argv[1:] in ([], ["--build"]), "usage: check.py [--build]"
if sys.argv[1:]:
    output = root / ".artifacts/dist"
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(site, output)
print("Validated the studio redirects, including Fields of Revik")
