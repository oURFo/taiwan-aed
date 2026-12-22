import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path

site = Path("public")
with (site / "aed.csv").open(encoding="utf-8-sig", newline="") as source:
    rows = csv.DictReader(source, strict=True)
    required = {"場所名稱", "AEDID", "地點LAT", "地點LNG", "AED放置地點",
                "周一至周五起", "周一至周五迄", "周六起", "周六迄", "周日起", "周日迄"}
    if not required.issubset(rows.fieldnames or []):
        raise ValueError("Unexpected AED columns")
    valid = 0
    for row in rows:
        if None in row or None in row.values():
            raise ValueError("Incomplete CSV row")
        try:
            lat, lng = float(row["地點LAT"]), float(row["地點LNG"])
        except ValueError:
            continue
        if 21.5 <= lat <= 26.5 and 118 <= lng <= 122.5 and row["場所名稱"]:
            valid += 1
    if valid < 10000:
        raise ValueError(f"Only {valid} valid AED records, keeping previous deployment")

stamp = datetime.fromtimestamp((site / "aed.csv").stat().st_mtime, timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
html = Path("index.html").read_text(encoding="utf-8")
(site / "index.html").write_text(html.replace("{{SYNC_TIME}}", stamp), encoding="utf-8")
print(stamp, valid)
