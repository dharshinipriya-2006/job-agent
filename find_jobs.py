import json
import os
import re

import requests

url = "https://boards-api.greenhouse.io/v1/boards/gitlab/jobs"
response = requests.get(url, timeout=10)
response.raise_for_status()

seen = []
if os.path.exists("seen.json"):
    with open("seen.json") as f:
        seen = json.load(f)

matching = 0
new_jobs = []

for job in response.json()["jobs"]:
    title = job["title"]
    place = job["location"]["name"]
    link = job["absolute_url"]

    wanted = re.search(r"\b(intern|internship|engineer|developer)\b", title, re.I)
    too_senior = re.search(r"\b(senior|staff|principal|lead|manager|director)\b", title, re.I)

    if wanted and not too_senior and "india" in place.lower():
        matching += 1
        if link not in seen:
            seen.append(link)
            new_jobs.append(f"- [{title}]({link}) ({place})")
            print(f"NEW: {title} | {place}\n{link}\n")

if new_jobs:
    with open("new_jobs.md", "w") as f:
        f.write("@dharshinipriya-2006 new jobs found:\n\n")
        f.write("\n".join(new_jobs))

with open("seen.json", "w") as f:
    json.dump(seen, f, indent=2)

print(f"{matching} matching jobs, {len(new_jobs)} new")
