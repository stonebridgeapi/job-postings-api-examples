"""Print only the jobs you have not seen yet. Run it on a schedule.

Jobs already printed are remembered in seen.json. The index refreshes on Monday, Wednesday and Friday,
so three runs a week are enough.

    python new_jobs_only.py "product designer" --location "United Kingdom"
"""
import argparse
import json
from pathlib import Path

from jobs_api import jobs

p = argparse.ArgumentParser()
p.add_argument("title")
p.add_argument("--location")
p.add_argument("--limit", type=int, default=50)
p.add_argument("--seen", default="seen.json")
a = p.parse_args()

path = Path(a.seen)
seen = set(json.loads(path.read_text())) if path.exists() else set()

found = jobs(title=a.title, location=a.location, days=4, limit=a.limit, description=False)
new = [job for job in found if job["id"] not in seen]

for job in new:
    print(f"{job['title']} at {job['company']} ({job['location']})\n{job['url']}\n")
print(f"{len(new)} new, {len(found) - len(new)} seen before")

path.write_text(json.dumps(sorted(seen | {job["id"] for job in found})))
