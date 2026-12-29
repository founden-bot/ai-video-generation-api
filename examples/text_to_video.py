# Text to video: start a clip, wait for it, print its address.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, time, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}

job = requests.post(f"{BASE}/videos", headers=HEADERS, json={
    "model": "google/veo-3.1-lite",
    "prompt": "A paper boat sails down a rain gutter, slow motion, the sound of rain",
    "duration": 4,
    "aspect_ratio": "16:9",
}, timeout=60)
job.raise_for_status()
video = job.json()

while video["status"] not in ("completed", "failed"):
    time.sleep(10)
    video = requests.get(f"{BASE}/videos/{video['id']}", headers=HEADERS, timeout=60).json()

print(video.get("url") or video.get("error"))
