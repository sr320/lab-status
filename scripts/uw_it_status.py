"""Scrape the UW IT service status page (https://it.uw.edu/help/servicestatus/) into JSON.

The page has no feed or CORS headers, so the browser can't read it; this runs in the 15-minute Action.
It reads the status table: every service with its status, and for services with a message (active
incidents) the update time, the message text, the ticket number and when the next update is due.
Times on the page are Seattle time and are written out as ISO 8601 with the UTC offset.

Usage: python scripts/uw_it_status.py OUT.json
"""
import datetime as dt
import html.parser
import json
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

PAGE = "https://it.uw.edu/help/servicestatus/"
UA = {"User-Agent": "lab-status-dashboard"}
SEATTLE = ZoneInfo("America/Los_Angeles")


def seattle_iso(text):
    """'December 28, 2026 6:33 am' or 'December 28, 2026 at 10:30 AM' -> ISO 8601, or None."""
    m = re.search(r"([A-Z][a-z]+ \d{1,2}, \d{4})(?: at)? (\d{1,2}:\d{2} ?[ap]m)", text, re.I)
    if not m:
        return None
    try:
        t = dt.datetime.strptime(f"{m[1]} {m[2].replace(' ', '').upper()}", "%B %d, %Y %I:%M%p")
    except ValueError:
        return None
    return t.replace(tzinfo=SEATTLE).isoformat()


class StatusTable(html.parser.HTMLParser):
    """Collects <tr> rows of table.status-table: their classes and id, and the text of tagged spans and paragraphs."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_table = False
        self.rows = []
        self.row = None
        self.field = None    # (key, tag) while inside a span/p whose text we keep
        self.buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if tag == "table" and "status-table" in cls:
            self.in_table = True
        if not self.in_table:
            return
        if tag == "tr":
            self.row = {"id": a.get("id") or "", "cls": cls, "name": "", "status": "", "status_cls": [],
                        "updated": "", "paras": [], "next": ""}
            self.rows.append(self.row)
        elif self.row is not None and self.field is None:
            key = None
            if tag == "span" and "dash-name" in cls:
                key = "name"
            elif tag == "span" and "dash-updated" in cls:
                key = "updated"
            elif tag == "span" and "dash-status" in cls:
                key = "status"
                self.row["status_cls"] = cls
            elif tag == "p" and "dash-next-update" in cls:
                key = "next"
            elif tag == "p":
                key = "paras"
            if key:
                self.field, self.buf = (key, tag), []

    def handle_endtag(self, tag):
        if not self.in_table:
            return
        if self.field and tag == self.field[1]:
            text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
            key = self.field[0]
            if key == "paras":
                if text:
                    self.row["paras"].append(text)
            else:
                self.row[key] = text
            self.field = None
        if tag == "table":
            self.in_table = False

    def handle_data(self, data):
        if self.field:
            self.buf.append(data)


def level(status_cls, status):
    s = " ".join(status_cls).lower() + " " + status.lower()
    if "normal" in s:
        return "ok"
    if "outage" in s:
        return "bad"
    return "warn"   # degraded, maintenance, informational and anything new


def parse(page):
    p = StatusTable()
    p.feed(page)
    services, incidents, last = [], [], None
    for r in p.rows:
        if r["name"]:
            svc = {"name": r["name"], "status": r["status"] or "Unknown", "level": level(r["status_cls"], r["status"])}
            services.append(svc)
            last = None
            if "dash-has-message" in r["cls"]:
                last = {**svc, "anchor": r["id"], "updated": seattle_iso(r["updated"]),
                        "message": [], "ticket": None, "next_update": None}
                incidents.append(last)
        elif last is not None and "dash-message" in r["cls"]:
            for t in r["paras"]:
                ticket = re.search(r"\b(REF|INC|CHG)\d{5,}\b", t)
                if ticket:
                    last["ticket"] = ticket[0]
                if t.lower().startswith("for questions or concerns"):
                    continue
                last["message"].append(t)
            last["next_update"] = seattle_iso(r["next"])
            last = None
    if not services:
        raise SystemExit("no services found: the status page layout may have changed")
    return services, incidents


def main(out):
    req = urllib.request.Request(PAGE, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        page = r.read().decode("utf-8", "replace")
    services, incidents = parse(page)
    doc = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "source": PAGE,
        "services": services,
        "incidents": incidents,
        "not_normal": sum(s["level"] != "ok" for s in services),
    }
    with open(out, "w") as f:
        json.dump(doc, f, indent=1)
    print(f"{len(services)} services, {len(incidents)} with messages, {doc['not_normal']} not normal")


if __name__ == "__main__":
    main(sys.argv[1])
