#!/usr/bin/env python3
"""make_ics.py <posts.json> <out.ics>: calendar file with two alerts per post (10 min before, and on time).
posts.json: [{"at": "2026-12-24T20:00", "title": "...", "caption": "..."}, ...], times in Amman."""
import json, sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
esc = lambda s: s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
def fold(l):  # lines of at most 75 bytes, never splitting a letter
    out, cur = [], ""
    for ch in l:
        if len((cur + ch).encode()) > 73: out.append(cur); cur = " "
        cur += ch
    return out + [cur]
z = lambda d: d.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//reels//posting//AR", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"]
for p in json.load(open(sys.argv[1], encoding="utf8")):
    t = datetime.fromisoformat(p["at"]).replace(tzinfo=ZoneInfo("Asia/Amman"))
    L += ["BEGIN:VEVENT", f"UID:reel-{z(t)}@reels", f"DTSTAMP:{z(datetime.now(timezone.utc))}", f"DTSTART:{z(t)}", f"DTEND:{z(t + timedelta(minutes=15))}",
          "SUMMARY:" + esc(p["title"]), "DESCRIPTION:" + esc(p["caption"]), "TRANSP:TRANSPARENT"]
    for trig in ("-PT10M", "PT0S"): L += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(p["title"]), f"TRIGGER:{trig}", "END:VALARM"]
    L += ["END:VEVENT"]
L += ["END:VCALENDAR"]
open(sys.argv[2], "w", encoding="utf8", newline="").write("\r\n".join(x for l in L for x in fold(l)) + "\r\n")
