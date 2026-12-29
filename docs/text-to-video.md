# Text to video

`POST /api/v1/videos` starts a clip from a prompt and answers at once with its `id`. `GET /api/v1/videos/{id}` says how far it is. When `status` is `completed`, `url` is the finished MP4.

## Start a clip

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "google/veo-3.1-lite",
    "prompt": "Hand-pulled noodles, close up, steam rising, the sound of a busy kitchen",
    "duration": 4,
    "resolution": "720p",
    "aspect_ratio": "9:16",
    "generate_audio": true
  }'
```

The answer has `id`, `status` (`queued`), `status_url` and, for most models, `estimate.typical_seconds`: how long this model usually takes.

## Read it until it is ready

```bash
curl https://genmagic.co/api/v1/videos/VIDEO_ID \
  -H "Authorization: Bearer $GENMAGIC_API_KEY"
```

`status` is `queued`, `processing`, `completed` or `failed`. Ask every 10 seconds. A completed clip has `url` and `cost_cents`. A failed one has `error`, a sentence that says why, and costs nothing.

## Fields of a video request

| Field | What it does |
| --- | --- |
| `prompt` | What happens in the clip. Say what is heard too: a line of speech, rain, music. |
| `model` | A video model's id. Left out, a good all-round model is used. |
| `duration` | Seconds. Each model makes certain lengths, listed in its `pricing.video`. |
| `resolution` | `480p`, `720p`, `1080p`, `2K` or `4K`, as far as the model makes it. |
| `aspect_ratio` | `16:9`, `9:16` or `1:1`; some models take more. |
| `generate_audio` | `false` for a silent clip, which is cheaper on some models. |
| `fallback_model` | Another model to use when the first is not available. |
| `max_cost_cents` | Refuses the request when it would cost more. |
| `webhook_url` | Your server's address, called once when the clip is ready or has failed. |

## Choose a model

```python
import requests

models = requests.get("https://genmagic.co/api/v1/models", params={"category": "video"}, timeout=60).json()["data"]
for m in models:
    if m["capabilities"].get("text_to_video"):
        print(m["id"], m["pricing"].get("video", {}).get("usd_per_second"))
```

The list needs no key. Prices side by side, with sound and by resolution: https://genmagic.co/video-api-pricing?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api

## Titles and logos that are spelled right

Video models misspell words. So a title, an end card or a web address your prompt asks for is laid over the finished clip letter for letter, in any language. Send a logo as `logo` (an https address) and it is placed exactly as it is. The clip without them stays in `overlay.clean_url`.
