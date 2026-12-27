import json
import os
import re

import requests

seen = []
if os.path.exists("seen.json"):
    with open("seen.json") as f:
        seen = json.load(f)

new_jobs = []

for page in range(1, 4):
    response = requests.get(
        f"https://api.adzuna.com/v1/api/jobs/in/search/{page}",
        params={
            "app_id": os.environ["ADZUNA_APP_ID"],
            "app_key": os.environ["ADZUNA_APP_KEY"],
            "what_or": "intern internship developer engineer",
            "max_days_old": 3,
            "sort_by": "date",
            "results_per_page": 50,
        },
        timeout=20,
    )
    if not response.ok:
        raise SystemExit(f"Adzuna error {response.status_code}")

    for job in response.json()["results"]:
        title = job["title"]
        key = str(job["id"])
        if re.search(r"\b(senior|sr|staff|principal|lead|manager|director)\b", title, re.I):
            continue
        if key not in seen:
            seen.append(key)
            company = job.get("company", {}).get("display_name", "Unknown")
            place = job.get("location", {}).get("display_name", "India")
            new_jobs.append(f"- **{company}**: [{title}]({job['redirect_url']}) ({place})")

if new_jobs:
    with open("new_jobs.md", "w") as f:
        f.write("@dharshinipriya-2006 new jobs found:\n\n")
        f.write("\n".join(new_jobs))

with open("seen.json", "w") as f:
    json.dump(seen, f, indent=2)

print(f"{len(new_jobs)} new jobs")
