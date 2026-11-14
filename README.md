# TikTok Profile Scraper: followers, likes and bio in bulk

Get exact follower count, following, total likes, video count, average likes per video, bio link, verified, business account and TikTok Shop seller flags for a list of TikTok usernames or profile links. No login needed.

This repo is a working example of calling the [TikTok Profile Scraper](https://apify.com/spellzcode/tiktok-profile-data) Apify actor from Node.js, Python, or without code. The actor runs on Apify's cloud; you pay per result and Apify's free plan includes $5 of monthly credit.

Made by SpellzCode, who also run the actor. Not affiliated with any site named here.

## What people use it for

- Vet influencers before outreach
- Track follower growth of competitors or creators weekly
- Enrich a creator list with reach and bio links

## Quick start without code

1. Open **[the actor on Apify](https://apify.com/spellzcode/tiktok-profile-data)** and sign in (free).
2. Paste your inputs, press **Start**.
3. Download the results as CSV, Excel or JSON, or connect them to Google Sheets, Make, Zapier or n8n.

## Quick start with code

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations), then:

```bash
git clone https://github.com/Nutshell2000/tiktok-profile-scraper.git
cd tiktok-profile-scraper
npm install
APIFY_TOKEN=your_token node example.mjs
```

Node.js ([example.mjs](example.mjs)):

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  "usernames": [
    "nba",
    "https://www.tiktok.com/@nasa"
  ]
};

const run = await client.actor('spellzcode/tiktok-profile-data').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const p of items) console.log(p.username, p.followers, p.likes, p.verified);
```

Python ([example.py](example.py)):

```python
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
```

## Input

```json
{
  "usernames": [
    "nba",
    "https://www.tiktok.com/@nasa"
  ]
}
```

All fields are described on the actor's **Input** tab.

## Output (one row)

```json
{
  "query": "nba",
  "status": "ok",
  "username": "nba",
  "nickname": "NBA",
  "verified": true,
  "privateAccount": false,
  "followers": 27400000,
  "following": 268,
  "likes": 1200000000,
  "videos": 25300,
  "bio": "Home of NBA hoops on TikTok 🏀",
  "bioLink": null,
  "avatarUrl": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/ae571f6e988fe0e5f86cca0de6118825~tplv-tiktokx-cropcenter:1080:1080.jpeg",
  "url": "https://www.tiktok.com/@nba"
}
```

## Price

$2 per 1,000 profiles returned; missing accounts are free. Apify's paid plans get 10% to 30% off. Each run also has Apify's standard $0.00005 start charge.

## Limits

- Exact counts (not rounded), read from the public profile page as a logged-out visitor.
- Accounts that do not exist come back with a status and cost nothing.

## More tools

[All SpellzCode Apify actors](https://github.com/Nutshell2000/spellzcode-apify-actors): LinkedIn, TikTok and Threads profiles, company registers, contact details, email cleaning, PDFs, jobs, reviews and SEO.

## License

The example code in this repo is MIT licensed.
