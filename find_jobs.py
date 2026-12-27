import json
import os
import re

import requests

url = "https://boards-api.greenhouse.io/v1/boards/gitlab/jobs"
response = requests.get(url, timeout=10)
response.raise_for_status()

# Load the links already seen in earlier runs
seen = []
if os.path.exists("seen.json"):
    with open("seen.json") as f:
        seen = json.load(f)

matching = 0
new_jobs = 0

for job in response.json()["jobs"]:
    title = job["title"]
    place = job["location"]["name"]
    link = job["absolute_url"]

    wanted = re.search(r"\b(intern|internship|engineer|developer)\b", title, re.I)
    too_senior = re.search(r"\b(senior|staff|principal|lead|manager|director)\b", title, re.I)

    if wanted and not too_senior and "india" in place.lower():
        matching += 1
        if link not in seen:
            new_jobs += 1
            seen.append(link)
            print(f"NEW: {title} | {place}\n{link}\n")

# Save the links for next time
with open("seen.json", "w") as f:
    json.dump(seen, f, indent=2)

print(f"{matching} matching jobs, {new_jobs} new")
