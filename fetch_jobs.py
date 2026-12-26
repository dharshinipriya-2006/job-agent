import re
import requests

COMPANIES = ["gitlab"]
KEYWORDS = r"\b(intern|internship|engineer|developer)\b"
EXCLUDE = r"\b(senior|staff|principal|lead|manager|director)\b"
LOCATION = "india"

for company in COMPANIES:
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    response = requests.get(url, timeout=10)
    if not response.ok:
        print(f"Skipping {company}: error {response.status_code}")
        continue 

    count = 0
    for job in response.json()["jobs"]:
        title = job["title"]
        place = job["location"]["name"]
        if (re.search(KEYWORDS, title, re.I)
                and not re.search(EXCLUDE, title, re.I)
                and LOCATION in place.lower()):
            count += 1
            print(f"{company} | {title} | {place}\n{job['absolute_url']}\n")

    print(f"{company}: {count} matching jobs")
