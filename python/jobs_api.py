"""Tiny client for the Stonebridge jobs API. Get a free key (1,000 jobs a month):
https://rapidapi.com/stonebridgeapi-stonebridgeapi-default/api/career-site-jobs-api6/pricing"""
import os
import sys

import requests

HOST = "career-site-jobs-api6.p.rapidapi.com"


def get(path, **params):
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        sys.exit("Set RAPIDAPI_KEY first. The free plan is linked at the top of this file.")
    params = {k: str(v).lower() if isinstance(v, bool) else v for k, v in params.items() if v is not None}
    r = requests.get(f"https://{HOST}{path}", params=params, timeout=90,
                     headers={"x-rapidapi-key": key, "x-rapidapi-host": HOST})
    if not r.ok:
        sys.exit(f"HTTP {r.status_code}: {r.text[:300]}")
    return r.json()["items"]


def jobs(**filters):
    """One credit per job. Filters: title, exclude, location, team, tool, company, ats, days, remote, salary,
    perCompany, description, limit (up to 500), offset."""
    return get("/v1/jobs", **filters)


def companies(**filters):
    """Five credits per company. Filters: title, team, tool, location, ats, days, minJobs, limit (up to 200), offset."""
    return get("/v1/companies", **filters)
