"""Tells Bing and the other IndexNow search engines which pages changed.

Reads the live sitemap and sends the pages whose last_modified_at date falls in
the last two weeks. The key is public by design: IndexNow only checks that
https://tschirh.art/<key>.txt holds the same key.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

HOST = "tschirh.art"
KEY = next(f.stem for f in Path(__file__).resolve().parent.parent.glob("*.txt")
           if re.fullmatch(r"[0-9a-f]{32}", f.stem))

# The query string skips any copy of the old sitemap that the CDN still holds.
with urllib.request.urlopen(f"https://{HOST}/sitemap.xml?{int(time.time())}", timeout=30) as r:
    sitemap = r.read().decode()

cutoff = (date.today() - timedelta(days=14)).isoformat()
entries = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", sitemap)
# Files such as PDFs carry the build time as their date, so leave them out.
urls = [u for u, changed in entries if changed[:10] >= cutoff and "/files/" not in u]
if not urls:
    print("No page changed in the last two weeks")
    sys.exit(0)

body = json.dumps({
    "host": HOST,
    "key": KEY,
    "keyLocation": f"https://{HOST}/{KEY}.txt",
    "urlList": urls,
}).encode()
request = urllib.request.Request(
    "https://api.indexnow.org/indexnow", data=body,
    headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(request, timeout=30) as r:
        print(f"IndexNow answered {r.status} for {len(urls)} pages")
except urllib.error.HTTPError as e:
    print(f"::error title=IndexNow::answered {e.code} {e.reason}")
    sys.exit(1)
print("\n".join(urls))
