# Errors and retries

Every error has the shape of OpenAI's: `{ "error": { "message", "type", "code", "param" } }`. A refused or failed request is never charged.

| Status | Code | What to do |
| --- | --- | --- |
| 400 | `invalid_...`, `model_not_found` | Correct the request. `error.message` says what is wrong. |
| 400 | `content_policy_violation`, `request_refused` | Change the prompt or the picture. The same request gets the same answer. |
| 400 | `price_above_max` | It would cost more than your `max_cost_cents`. |
| 401 | `invalid_api_key` | Check the key and the `Authorization: Bearer` header. |
| 402 | `insufficient_credits` | Add credit. `error.pay_url` is the link. |
| 409 | `idempotency_in_flight` | The first request with this key is still running. Ask again in a moment. |
| 429 | `rate_limit_exceeded` | Wait the seconds in `Retry-After`. |
| 502 | `provider_error` | Send it again with the same `Idempotency-Key`, or name another model. |

## Retry without paying twice

Give everything you make an `Idempotency-Key` of its own. When the same request arrives again with the same key within 24 hours, you get the first result again.

```python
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
```
