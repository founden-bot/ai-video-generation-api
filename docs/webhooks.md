# Webhooks: hear when a video is ready

Send `webhook_url` with a video, a short or a batch, and your server gets one POST when it is ready or has failed. The format is [Standard Webhooks](https://www.standardwebhooks.com).

## Receive and check a message in Node

The signature proves that a message is from GenMagic. Check it on the raw text of the request, before it is parsed. Your secret starts with `whsec_`; read it once with `GET /api/v1/webhooks` and keep it on your server.

```js
import { createServer } from "node:http";
import { createHmac, timingSafeEqual } from "node:crypto";

function genuine(headers, body, secret) {
  const id = headers["webhook-id"], at = headers["webhook-timestamp"];
  if (!id || Math.abs(Date.now() / 1000 - Number(at)) > 300) return false;
  const key = Buffer.from(secret.replace("whsec_", ""), "base64");
  const ours = Buffer.from("v1," + createHmac("sha256", key).update(`${id}.${at}.${body}`).digest("base64"));
  return String(headers["webhook-signature"]).split(" ").some((s) => {
    const theirs = Buffer.from(s);
    return theirs.length === ours.length && timingSafeEqual(theirs, ours);
  });
}

createServer(async (req, res) => {
  let body = "";
  for await (const part of req) body += part;
  if (!genuine(req.headers, body, process.env.GENMAGIC_WEBHOOK_SECRET)) return res.writeHead(401).end();
  const { type, data } = JSON.parse(body);
  if (type === "video.completed") console.log(data.id, data.url, data.cost_cents);
  if (type === "video.failed") console.log(data.id, data.error);
  res.writeHead(200).end();
}).listen(3000);
```

## Send yourself a test message

```bash
curl https://genmagic.co/api/v1/webhooks \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "webhook_url": "https://your-app.com/genmagic" }'
```

Answer with any 2xx status within ten seconds. Otherwise it is sent again, eight tries in all over about 12 hours. The same message can arrive twice with the same `webhook-id`, so remember the ids you have handled.
