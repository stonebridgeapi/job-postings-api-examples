"""Companies hiring for a team that name a tool in their job ads: a lead list with a reason to write.

    python companies_hiring.py --team Sales --tool HubSpot --location "United Kingdom" --limit 10
"""
import argparse

from jobs_api import companies

p = argparse.ArgumentParser()
p.add_argument("--team", help="Sales, Marketing, Engineering, Data & AI, Security, ...")
p.add_argument("--tool")
p.add_argument("--location")
p.add_argument("--min-jobs", type=int, default=1)
p.add_argument("--limit", type=int, default=10, help="five credits per company")
a = p.parse_args()

for c in companies(team=a.team, tool=a.tool, location=a.location, minJobs=a.min_jobs, limit=a.limit):
    site = f" ({c['website']})" if c["website"] else ""
    print(f"{c['company']}{site}: {c['matchingJobs']} matching jobs, {c['newJobs30d']} new jobs of any kind in 30 days")
    for job in c["matchedJobs"][:2]:
        print(f"  {job['title']}: {job['url']}")
