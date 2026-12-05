"""Summarise the oyster-broodstock GitHub org (USDA Oyster Broodstock CAP) and write it to JSON.

Every public, unarchived repo is listed, quiet ones included: when it was last pushed, commits to its
default branch in the last week and who made them, its latest commit, and open issues and pull requests.
Bot and merge commits are skipped, as in github_activity.py.

Usage: python scripts/broodstock.py OUT.json   (reads GITHUB_TOKEN if set)
"""
import collections
import datetime as dt
import json
import sys

from claude_activity import first_name, get

ORG = "oyster-broodstock"
DAYS = 7
RECENT = 8


def is_bot(c):
    login = (c.get("author") or {}).get("login") or ""
    return (login.endswith("[bot]") or login in ("web-flow", "actions") or len(c["parents"]) > 1
            or c["commit"]["author"]["name"].lower().endswith(("[bot]", "-bot")))


def main(out):
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=DAYS)).isoformat()
    repos = [r for r in get(f"/orgs/{ORG}/repos", {"type": "public", "sort": "pushed", "per_page": 100})
             if not r["archived"] and not r["private"]]

    rows, recent, people = [], [], set()
    for r in repos:
        branch = r["default_branch"]
        week = get(f"/repos/{r['full_name']}/commits", {"sha": branch, "since": since, "per_page": 100}) if r["pushed_at"] >= since else []
        kept = [c for c in week if not is_bot(c)]
        who = collections.Counter(first_name((c.get("author") or {}).get("login") or "", c["commit"]["author"]["name"]) for c in kept)
        people.update(who)
        for c in kept:
            recent.append({"repo": r["name"], "who": first_name((c.get("author") or {}).get("login") or "", c["commit"]["author"]["name"]),
                           "at": c["commit"]["committer"]["date"], "msg": c["commit"]["message"].split("\n")[0][:120], "url": c["html_url"]})
        last = kept[0] if kept else next((c for c in get(f"/repos/{r['full_name']}/commits", {"sha": branch, "per_page": 10}) if not is_bot(c)), None)
        prs = len(get(f"/repos/{r['full_name']}/pulls", {"state": "open", "per_page": 100}))
        rows.append({
            "repo": r["name"], "url": r["html_url"], "description": r["description"] or "",
            "pages": f"https://{ORG}.github.io/{r['name']}/" if r["has_pages"] and r["name"] != f"{ORG}.github.io" else (f"https://{ORG}.github.io/" if r["has_pages"] else None),
            "pushed_at": r["pushed_at"], "commits": len(kept), "people": [n for n, _ in who.most_common()],
            "open_issues": r["open_issues_count"] - prs, "open_prs": prs,
            "last": {"at": last["commit"]["committer"]["date"], "msg": last["commit"]["message"].split("\n")[0][:120], "url": last["html_url"]} if last else None,
        })

    rows.sort(key=lambda x: (x["last"] or {}).get("at") or x["pushed_at"], reverse=True)
    recent.sort(key=lambda x: x["at"], reverse=True)
    doc = {
        "updated_at": now.isoformat(timespec="seconds"), "org": ORG, "days": DAYS,
        "total": sum(x["commits"] for x in rows), "people": sorted(people),
        "open_issues": sum(x["open_issues"] for x in rows), "open_prs": sum(x["open_prs"] for x in rows),
        "repos": rows, "recent": recent[:RECENT],
    }
    with open(out, "w") as f:
        json.dump(doc, f, indent=1)
    print(f"{len(rows)} {ORG} repos, {doc['total']} commits in {DAYS} days, written to {out}")


if __name__ == "__main__":
    main(*sys.argv[1:])
