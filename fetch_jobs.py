import requests

COMPANIES = ["gitlab", "postman"]       # Greenhouse board names
KEYWORDS = ["intern", "engineer"]       # change to your target role
LOCATIONS = ["india", "remote"]

for company in COMPANIES:
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    response = requests.get(url, timeout=10)
    if not response.ok:
        print(f"Skipping {company}: error {response.status_code}")
        continue
    for job in response.json()["jobs"]:
        title = job["title"]
        place = job["location"]["name"]
        if (any(k in title.lower() for k in KEYWORDS)
                and any(l in place.lower() for l in LOCATIONS)):
            print(f"{company} | {title} | {place}\n{job['absolute_url']}\n")
