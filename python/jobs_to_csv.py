"""Search jobs across 16,000+ company career sites and save them to a CSV.

    python jobs_to_csv.py "data engineer" --location Germany --days 7 --limit 50
"""
import argparse
import csv

from jobs_api import jobs

COLUMNS = ["title", "company", "location", "remote", "salaryMin", "salaryMax", "salaryCurrency", "tools", "postedAt", "url"]

p = argparse.ArgumentParser()
p.add_argument("title")
p.add_argument("--location")
p.add_argument("--ats", help="greenhouse, lever, ashby, recruitee, personio, teamtailor, pinpoint, gem")
p.add_argument("--days", type=int)
p.add_argument("--remote", action="store_true")
p.add_argument("--limit", type=int, default=50, help="one credit per job")
p.add_argument("--out", default="jobs.csv")
a = p.parse_args()

rows = jobs(title=a.title, location=a.location, ats=a.ats, days=a.days, remote=a.remote or None,
            limit=a.limit, description=False)

with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
    w.writeheader()
    for job in rows:
        w.writerow({**job, "tools": ", ".join(job["tools"])})

print(f"{len(rows)} jobs saved to {a.out}")
for job in rows[:5]:
    print(f"  {job['title']} at {job['company']}: {job['url']}")
