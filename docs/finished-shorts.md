# Finished shorts: a whole video from one request

`POST /api/v1/shorts` turns an idea, a script or the link of an article into one finished video of 10 to 90 seconds: written, narrated, filmed scene by scene, captioned, set to music and cut together. It suits faceless channels, daily shorts and blog posts as video.

## Idea to video

```python
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}
ask = {"idea": "Why octopuses have three hearts", "duration": 30, "aspect_ratio": "9:16"}

price = requests.post(f"{BASE}/shorts", headers=HEADERS, json={**ask, "estimate_only": True}, timeout=60).json()
print("about", price["estimated_cost_cents"], "cents")

short = requests.post(f"{BASE}/shorts", headers=HEADERS, json={**ask, "max_cost_cents": round(price["estimated_cost_cents"] * 1.2)}, timeout=60)
short.raise_for_status()
short = short.json()

while short["status"] not in ("completed", "failed", "waiting_for_credit"):
    time.sleep(15)
    short = requests.get(f"{BASE}/shorts/{short['id']}", headers=HEADERS, timeout=60).json()

print(short.get("url"), short.get("title"), short.get("script"))
```

Send `script` instead of `idea` to have your own words read aloud word for word, or the link of an article as `idea` to have a new script written from it.

More of it, with voices, languages, music and a daily schedule: https://github.com/founden-bot/faceless-shorts-api
