"""Fetch GymRadar occupancy for all gyms and append one row per 15-min slot to data/occupancy.csv.

Wide format: one row per slot, one column per gym (percent). Standard library only.
"""

import csv
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

URL = "https://gymradar-display-726661334241.europe-central2.run.app/data"
TZ = ZoneInfo("Europe/Budapest")
CSV_PATH = "data/occupancy.csv"
META = ["time_utc", "date", "weekday", "time"]
# Preferred column order. Unknown new gyms are appended at the end automatically.
GYM_ORDER = ["lotus", "onlygirls", "gym", "candyland", "candy", "corner", "crush", "spirit"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
STALE = timedelta(minutes=10)  # drop a gym's value if its reading is this far from the slot


def fetch():
    req = urllib.request.Request(URL, headers={"User-Agent": "gym-occupancy-logger (github.com/simi-42/gym)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def round_slot(ts):
    """Round to the nearest 15 minutes (UTC)."""
    base = ts.replace(minute=0, second=0, microsecond=0)
    minutes = (ts - base).total_seconds() / 60
    return base + timedelta(minutes=15 * round(minutes / 15))


def build_row(data):
    readings = [i for i in data if i.get("key") and i.get("checkedAt")]
    if not readings:
        return None
    slot = round_slot(max(parse_ts(i["checkedAt"]) for i in readings))
    local = slot.astimezone(TZ)
    row = {
        "time_utc": slot.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "date": local.strftime("%Y-%m-%d"),
        "weekday": DAYS[local.weekday()],
        "time": local.strftime("%H:%M"),
    }
    for i in readings:
        fresh = abs(parse_ts(i["checkedAt"]) - slot) <= STALE
        row[i["key"]] = i["percent"] if fresh and i.get("percent") is not None else ""
    return row


def read_rows():
    if not os.path.exists(CSV_PATH):
        return []
    with open(CSV_PATH, newline="") as f:
        return list(csv.DictReader(f))


def save(row):
    rows = read_rows()
    if row is None or any(r["time_utc"] == row["time_utc"] for r in rows):
        return False
    rows.append(row)
    gyms = {k for r in rows for k in r if k not in META}
    header = META + [g for g in GYM_ORDER if g in gyms] + sorted(gyms - set(GYM_ORDER))
    rows.sort(key=lambda r: r["time_utc"])
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    with open(CSV_PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, restval="")
        w.writeheader()
        w.writerows(rows)
    return True


if __name__ == "__main__":
    print("added" if save(build_row(fetch())) else "no new slot")
