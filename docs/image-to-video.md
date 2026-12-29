# Image to video

Send a picture as `image` and the clip opens on it. The prompt says what moves.

## Animate a picture

```python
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
```

`image` is an https address, a `data:image/...;base64,` URL, or a share link of Google Drive or Dropbox that anyone with the link can open.

## Send a picture from your computer

Upload it first. The address you get back works wherever a picture is asked for, and only your own requests can open it.

```bash
curl https://genmagic.co/api/v1/files \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  --data-binary @photo.jpg
```

## End on a second picture

Models that take a last frame move from one picture to the other. `capabilities.frame_images` in the model list says which ones do.

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bytedance/seedance-2.0-fast",
    "image": "https://example.com/empty-room.jpg",
    "last_frame": "https://example.com/furnished-room.jpg",
    "prompt": "The furniture slides into place, the camera does not move"
  }'
```

## Make a portrait speak

A talking-photo model says the prompt word for word with moving lips. There is no `duration`: the clip lasts as long as the words.

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "heygen/avatar-iv",
    "image": "https://example.com/presenter.jpg",
    "prompt": "Welcome to the first lesson. This takes ten minutes.",
    "voice": "Cassidy"
  }'
```
