# Many clips in one request, priced first.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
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
