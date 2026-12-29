# Every video model you can call now, with its limits.
# Needs GENMAGIC_API_KEY in the environment and `pip install requests`.
import requests

models = requests.get("https://genmagic.co/api/v1/models", params={"category": "video"}, timeout=60).json()["data"]
for m in models:
    if m["capabilities"].get("text_to_video"):
        print(m["id"], m["pricing"].get("video", {}).get("usd_per_second"))
