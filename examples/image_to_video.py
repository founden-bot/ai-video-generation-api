# Image to video: move a picture you already have.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

job = requests.post(f"{BASE}/videos", headers=HEADERS, json={
    "model": "google/veo-3.1-lite",
    "image": "https://genmagic.co/examples/product-video/mug-photo.jpg",
    "prompt": "Steam rises as a hand lifts the mug, slow push in, soft morning light",
    "duration": 4,
}, timeout=60)
job.raise_for_status()
video = job.json()

while video["status"] not in ("completed", "failed"):
    time.sleep(10)
    video = requests.get(f"{BASE}/videos/{video['id']}", headers=HEADERS, timeout=60).json()

print(video.get("url") or video.get("error"))
