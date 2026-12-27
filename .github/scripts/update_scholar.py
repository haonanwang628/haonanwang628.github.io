"""Reads the Google Scholar citation count through SerpApi and writes _data/scholar.yml.

Run by .github/workflows/update-scholar.yml. Uses only the Python standard library.
The file is rewritten only when a number changes, so most runs make no commit.
The Publications section shows {{ site.data.scholar.citations }}.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

OUT = "_data/scholar.yml"
SCHOLAR_ID = os.environ.get("SCHOLAR_ID", "DBxarZYAAAAJ")
KEY = os.environ.get("SERPAPI_KEY", "").strip()

if not KEY:
    # No failed run (and no failure e-mail) before the secret is added.
    print("::warning::SERPAPI_KEY is not set; citations not updated.")
    sys.exit(0)

query = urllib.parse.urlencode({"engine": "google_scholar_author", "author_id": SCHOLAR_ID, "hl": "en", "api_key": KEY})
with urllib.request.urlopen(f"https://serpapi.com/search.json?{query}", timeout=60) as response:
    data = json.load(response)

if "error" in data:
    sys.exit(f"SerpApi error: {data['error']}")

table = data["cited_by"]["table"]


def total(name):
    return next(int(row[name]["all"]) for row in table if name in row)


new = {"citations": total("citations"), "h_index": total("h_index"), "i10_index": total("i10_index")}

# The file is a few "key: value" lines.
old = {}
try:
    with open(OUT, encoding="utf-8") as f:
        for line in f:
            key, sep, value = line.partition(":")
            if sep and value.strip().isdigit():
                old[key.strip()] = int(value.strip())
except OSError:
    pass

if all(old.get(k) == v for k, v in new.items()):
    print(f"Unchanged: {new}")
    sys.exit(0)

# Google Scholar totals rarely fall; a large drop is more likely a bad reply than real.
if old.get("citations") and new["citations"] < old["citations"] * 0.5:
    sys.exit(f"Refusing to save a large drop: {old['citations']} -> {new['citations']}")

updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
with open(OUT, "w", encoding="utf-8") as f:
    f.write("# Written by .github/workflows/update-scholar.yml every few hours. No need to edit.\n")
    for key, value in new.items():
        f.write(f"{key}: {value}\n")
    f.write(f'updated: "{updated}"\n')
print(f"Saved: {new}")
