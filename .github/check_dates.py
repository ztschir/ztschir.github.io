"""Checks that no page changed after its own last_modified_at date.

The sitemap repeats that date, and search engines use it to decide which pages
to read again. When the date is stale they keep serving the old copy. Needs the
full git history. Usage: python3 .github/check_dates.py
"""
import re
import subprocess
import sys
from pathlib import Path

PROFILE, CV, TALKS = "_data/profile.yml", "_data/cv.yml", "_data/talks.yml"
# Each page, with the data files whose text it shows.
pages = {
    "index.html": [PROFILE, CV, TALKS],
    "bio.html": [PROFILE],
    "cv.html": [CV, TALKS],
    "publications.html": [CV, TALKS],
}
pages.update({str(f): [] for f in Path("_publications").glob("*.md")})

stale = 0
for page, data in sorted(pages.items()):
    stated = re.search(r"^last_modified_at:\s*(\S+)", Path(page).read_text(encoding="utf-8"), re.M)
    changed = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", page, *data],
        capture_output=True, text=True, check=True).stdout.strip()
    if not stated or stated.group(1) < changed:
        stale += 1
        print(f"::error title=Stale date::{page} changed on {changed}, so set its last_modified_at to that date")
print(f"{len(pages)} pages checked, {stale} with a stale date")
sys.exit(1 if stale else 0)
