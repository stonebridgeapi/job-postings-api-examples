# Job postings API examples: search every company's Greenhouse, Lever and Ashby jobs

Greenhouse, Lever, Ashby and the other job platforms each have a public feed, but it covers **one company per request**. To search all of them you first need a list of every company that uses them. These examples use the [Stonebridge jobs API](https://stonebridgeapi.com/jobs/), which reads 16,000+ company job boards on eight platforms and lets you search them in one request.

- 350,000+ open jobs, each with a link to the company's own posting
- Greenhouse, Lever, Ashby, Recruitee, Personio, Teamtailor, Pinpoint and Gem
- Refreshed every Monday, Wednesday and Friday

## Look at the data first

[`data/jobs-sample-5000.csv`](data/jobs-sample-5000.csv) has 5,000 jobs from 3,500 companies, posted December 1 to 17, 2026. No key needed. Columns: title, company, website, team, location, countries, remote, employment type, pay when the company publishes it, tools named in the ad, date, platform and link. Some of these jobs will have closed since.

## Run the examples

1. Get a key: [the free plan](https://rapidapi.com/stonebridgeapi-stonebridgeapi-default/api/career-site-jobs-api6/pricing) has 1,000 jobs a month.
2. Set it: `export RAPIDAPI_KEY=your_key` (PowerShell: `$env:RAPIDAPI_KEY = "your_key"`).

```bash
cd python
pip install -r requirements.txt
```

**Save a search to a spreadsheet**

```bash
python jobs_to_csv.py "data engineer" --location "United States" --days 7 --limit 50
```

**Only the jobs you have not seen yet** (run it on a schedule)

```bash
python new_jobs_only.py "product designer" --location "United Kingdom"
```

```
Product Designer at Conduct (London, UK)
https://jobs.ashbyhq.com/conduct/6ebd72df-d54f-4e71-bacc-1ab4a2a4d376
...
5 new, 0 seen before
```

**Companies hiring sales people who use HubSpot**

```bash
python companies_hiring.py --team Sales --tool HubSpot --location "United Kingdom" --limit 3
```

```
Stay22 (stay22.com): 3 matching jobs, 9 new jobs of any kind in 30 days
  Business Development Director – UK & Ireland: https://job-boards.greenhouse.io/stay22/jobs/4541347009
...
```

**JavaScript: remote Python jobs that publish the pay**

```bash
cd javascript
npm install
node search.mjs Python
```

**From Claude, Cursor or VS Code**

```bash
claude mcp add jobs -e RAPIDAPI_KEY=your_key -- npx -y stonebridgeapi mcp
```

Then ask: "remote data engineer jobs in Germany from this week".

**curl**

```bash
curl -G "https://career-site-jobs-api6.p.rapidapi.com/v1/jobs" \
  --data-urlencode "title=data engineer" -d ats=greenhouse -d days=7 -d limit=10 \
  -H "x-rapidapi-key: $RAPIDAPI_KEY" \
  -H "x-rapidapi-host: career-site-jobs-api6.p.rapidapi.com"
```

## What it costs

One job returned is one credit. One company is five. A search that finds nothing costs nothing. The free plan has 1,000 credits a month; after that it is $15 for 15,000.

## What one search replaces

Each platform's own feed returns one company per request, in its own format. Covering them all means finding 16,000+ board names, reading eight formats and re-checking every board. For reference, this is what each feed looks like for a single company:

| Platform | Feed |
|---|---|
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/stripe/jobs?content=true` |
| Lever | `https://api.lever.co/v0/postings/xsolla?mode=json` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/openai?includeCompensation=true` |
| Recruitee | `https://otovo.recruitee.com/api/offers/` |
| Personio | `https://1komma5grad.jobs.personio.de/xml` |
| Teamtailor | `https://anicuraglobal.teamtailor.com/jobs.rss` |
| Pinpoint | `https://indrive.pinpointhq.com/postings.json` |
| Gem | `https://api.gem.com/job_board/v0/groq/job_posts/` |

## n8n workflows

Import one, add your key and your Google Sheet, switch it on. Both run on Monday, Wednesday and Friday, and neither adds the same row twice.

| Workflow | What lands in the sheet |
|---|---|
| [New jobs to Google Sheets](n8n/new-jobs-to-google-sheets.json) | New jobs for a title and place: company, location, pay, tools, date, link |
| [Companies hiring to Google Sheets](n8n/companies-hiring-to-google-sheets.json) | Companies hiring for a team that name a tool in their ads: website, new jobs, example job |

![n8n workflow: schedule, search career sites, one row each, pick the columns, save to Google Sheets](n8n/new-jobs-to-google-sheets.png)

In n8n: **Workflows > Create > Import from URL**, and paste

```
https://raw.githubusercontent.com/stonebridgeapi/job-postings-api-examples/main/n8n/new-jobs-to-google-sheets.json
```

or

```
https://raw.githubusercontent.com/stonebridgeapi/job-postings-api-examples/main/n8n/companies-hiring-to-google-sheets.json
```

Each one fits in the free plan (1,000 credits a month) as it is.

## Links

- Try a search in the browser, no key: https://stonebridgeapi.com/jobs/search/
- All filters and fields: https://stonebridgeapi.com/jobs/
- Hiring signals for sales teams: https://stonebridgeapi.com/jobs/hiring-signals/
- Questions: open an issue, or hello@stonebridgeapi.com

The code is MIT licensed. Job ads belong to the companies that wrote them.
