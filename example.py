# Run: pip install apify-client && APIFY_TOKEN=... python example.py
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "usernames": [
        "nba",
        "https://www.tiktok.com/@nasa"
    ]
}

run = client.actor("spellzcode/tiktok-profile-data").call(run_input=run_input)
for p in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(p.get('username'), p.get('followers'), p.get('likes'), p.get('verified'))
