# Batch video generation

`POST /api/v1/batches` makes a clip or a picture of every item in a list: up to 12 items in a request, up to 100 on a monthly plan. An item that fails is tried once more and then costs nothing.

## Know the price of the whole batch, then start it

```python
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

batch = {
    "type": "video",
    "model": "google/veo-3.1-lite",
    "aspect_ratio": "9:16",
    "duration": 4,
    "style": "Slow push in, warm morning light.",
    "items": [
        {"custom_id": "noodles", "prompt": "Hand-pulled noodles over a steaming bowl"},
        {"custom_id": "dumplings", "prompt": "Dumplings lifted out of a bamboo steamer"},
    ],
}

quote = requests.post(f"{BASE}/batches", headers=HEADERS, json={**batch, "estimate_only": True}, timeout=60).json()
print("about", quote["estimated_total_cents"], "cents")

started = requests.post(
    f"{BASE}/batches",
    headers={**HEADERS, "Idempotency-Key": "street-food-2026-12-29"},
    json={**batch, "max_total_cents": round(quote["estimated_total_cents"] * 1.1)},
    timeout=60,
)
started.raise_for_status()
run = started.json()

while run["status"] not in ("completed", "cancelled", "waiting_for_credit"):
    time.sleep(15)
    run = requests.get(f"{BASE}/batches/{run['id']}", headers=HEADERS, timeout=60).json()

for item in run["items"]:
    print(item["custom_id"], item["status"], item.get("url"))
```

## Items that open on a picture

Give an item an `image` and it is animated. `prompt` may then be left out.

```json
{
  "type": "video",
  "model": "google/veo-3.1-lite",
  "items": [
    { "custom_id": "sku-101", "image": "https://example.com/serum.jpg" },
    { "custom_id": "sku-102", "image": "https://example.com/mug.jpg", "prompt": "Steam rises as a hand lifts the mug." }
  ]
}
```

## Stop, or be told when it is done

`POST /api/v1/batches/{id}/cancel` stops the items that have not started. With `webhook_url` in the request your server gets one `batch.completed` message at the end. When the balance runs out, the rest waits as `waiting_for_credit` and goes on by itself after a top-up.
