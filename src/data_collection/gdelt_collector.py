
import requests
import time

API_URL = "https://api.gdeltproject.org/api/v2/doc/doc"

params = {
    "query": '(semiconductor OR "critical minerals" OR lithium OR "export controls")',
    "mode": "ArtList",
    "format": "json",
    "maxrecords": 10,
    "timespan": "7d",
    "sort": "DateDesc"
}

try:
    print("Connecting to GDELT...")

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    if response.status_code == 429:
        print("GDELT is rate-limiting our requests.")
        print("Please wait before trying again.")

    else:
        response.raise_for_status()

        data = response.json()
        articles = data.get("articles", [])

        print(f"\nCollected {len(articles)} articles.\n")

        for article in articles:
            print("Title:", article.get("title"))
            print("Source:", article.get("domain"))
            print("URL:", article.get("url"))
            print("Date:", article.get("seendate"))
            print("-" * 60)

except requests.exceptions.RequestException as error:
    print("Connection error:", error)

except ValueError:
    print("Invalid JSON response received.")

