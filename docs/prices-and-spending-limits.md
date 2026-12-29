# Prices and spending limits

## Ask the price of a clip before you make it

`POST /api/v1/estimate` starts nothing and costs nothing. It needs no key; with one, it also says what the balance covers.

```bash
curl https://genmagic.co/api/v1/estimate \
  -H "Content-Type: application/json" \
  -d '{ "model": "google/veo-3.1-lite", "duration": 8, "resolution": "720p", "count": 25 }'
```

`per_call_cents` is the price of one clip, `total_cents` of all of them.

## Refuse anything above a price

Send `max_cost_cents` with any request. When it would cost more, the answer is `400 price_above_max`, nothing is made and nothing is charged.

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "google/veo-3.1-lite", "prompt": "Rain on a window at night", "duration": 4, "max_cost_cents": 25 }'
```

## Limits for the customers of your own app

Send your own id for a customer with each request as `customer`. GenMagic keeps what each of them cost, and refuses what would pass the monthly limit you set for them.

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "prompt": "Rain on a window at night", "duration": 4, "customer": "shop-42" }'
```

Every model's price per second, always current: https://genmagic.co/video-api-pricing?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api
