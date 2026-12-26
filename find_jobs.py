import re
import requests

url = "https://boards-api.greenhouse.io/v1/boards/gitlab/jobs"
response = requests.get(url, timeout=10)
response.raise_for_status()

count = 0
for job in response.json()["jobs"]:
    title = job["title"]
    place = job["location"]["name"]
    wanted = re.search(r"\b(intern|internship|engineer|developer)\b", title, re.I)
    too_senior = re.search(r"\b(senior|staff|principal|lead|manager|director)\b", title, re.I)
    if wanted and not too_senior and "india" in place.lower():
        count += 1
        print(f"{title} | {place}\n{job['absolute_url']}\n")

print(f"NEW SCRIPT: {count} matching jobs")
