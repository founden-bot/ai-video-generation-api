# Retry what may be retried, stop at what may not.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import os, time, requests

def start_video(body, key, tries=4):
    for n in range(tries):
        r = requests.post(
            "https://genmagic.co/api/v1/videos",
            headers={"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}", "Idempotency-Key": key},
            json=body, timeout=60,
        )
        if r.status_code in (409, 429) or r.status_code >= 500:
            time.sleep(int(r.headers.get("Retry-After", 2 ** n * 3)))
            continue
        if not r.ok:
            raise RuntimeError(r.json()["error"]["message"])
        return r.json()
    raise RuntimeError("no answer after several tries")

print(start_video({"prompt": "Rain on a window at night", "duration": 4, "model": "google/veo-3.1-lite"}, "rain-0001"))
