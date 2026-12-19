// Remote jobs that name a tool and publish the pay.
//   npm install stonebridgeapi
//   RAPIDAPI_KEY=... node search.mjs Python
import { searchJobs } from 'stonebridgeapi';

const tool = process.argv[2] ?? 'Python';
const jobs = await searchJobs({ tool, remote: true, salary: true, days: 14, perCompany: 2, limit: 10, description: false });

for (const j of jobs) {
  console.log(`${j.title} at ${j.company}: ${j.salaryMin ?? '?'} to ${j.salaryMax ?? '?'} ${j.salaryCurrency ?? ''}\n  ${j.url}`);
}
