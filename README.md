# AI video generation API

Make videos from words or pictures in your own code, with one API key for Veo, Seedance, Kling, Wan, Hailuo, Runway, Grok Imagine and the other current video models on [GenMagic](https://genmagic.co/video-api?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api). You pay per finished clip from a prepaid balance. There is no subscription, and a clip that fails costs nothing.

## Text to video in Python

Set `GENMAGIC_API_KEY` first ([get a key](https://genmagic.co/get-api-key?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api), a new account starts with a little free credit). A video takes seconds to minutes, so you start it and then ask for it until it is ready.

```python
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
```

## Text to video in JavaScript

```js
const BASE = "https://genmagic.co/api/v1";
const headers = { Authorization: `Bearer ${process.env.GENMAGIC_API_KEY}`, "Content-Type": "application/json" };

let video = await (await fetch(`${BASE}/videos`, {
  method: "POST",
  headers,
  body: JSON.stringify({ model: "google/veo-3.1-lite", prompt: "A paper boat sails down a rain gutter, slow motion", duration: 4, aspect_ratio: "16:9" }),
})).json();
if (video.error) throw new Error(video.error.message);

while (!["completed", "failed"].includes(video.status)) {
  await new Promise((done) => setTimeout(done, 10_000));
  video = await (await fetch(`${BASE}/videos/${video.id}`, { headers })).json();
}
console.log(video.url ?? video.error);
```

## What you can build

| You want | Read |
| --- | --- |
| A clip from words | [Text to video](docs/text-to-video.md) |
| A picture that moves | [Image to video](docs/image-to-video.md) |
| The same person or product in every clip | [Consistent characters](docs/consistent-characters.md) |
| A whole narrated video from an idea, a script or an article | [Finished shorts](docs/finished-shorts.md) |
| Many clips in one request | [Batch video generation](docs/batch-video-generation.md) |
| To know the price first and never pass a limit | [Prices and spending limits](docs/prices-and-spending-limits.md) |
| A message to your server instead of polling | [Webhooks](docs/webhooks.md) |
| To keep code written for OpenAI's Videos API (Sora) | [OpenAI SDK](docs/openai-videos-sdk.md) |
| To handle refusals and retries | [Errors and retries](docs/errors-and-retries.md) |

Complete programs are in [examples](examples). All of them were run against the live API before they were published.

## Libraries

- Python: `pip install genmagic`
- JavaScript and TypeScript: `npm install genmagic`
- Vercel AI SDK: `npm install genmagic-ai-provider`
- Claude Code, Grok Build (Cursor), VS Code, LM Studio and other MCP agents: remote MCP at `https://genmagic.co/api/mcp` ([one-click installers](https://genmagic.co/mcp?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api))
- TypingMind (Claude, Gemini, Grok API users): [HTTP Action plugin JSON](https://genmagic.co/typingmind-plugin.json?bundle=all) and [setup guide](https://genmagic.co/typingmind?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api)
- Make scenarios (commercial ad variants & Muse Video 2 spots): [ready-to-import blueprints](https://genmagic.co/make?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api#blueprints)
- Commercial studios & agencies (multi-client brand kits, client portals, live model rates): [Studio workspace](https://genmagic.co/creative-studio-ai-production?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api)

Every endpoint and field: [developer documentation](https://genmagic.co/developers?utm_source=github&utm_medium=docs&utm_campaign=ai-video-generation-api) and [openapi.json](https://genmagic.co/openapi.json).

## Live Commercial Cost Estimator, Colab & StackBlitz Starters

- **[Interactive 43-Model Agency & API Cost Estimator](https://founden-bot.github.io/ai-video-agency-kit/)**: live per-second pricing synced from `/api/v1/models?category=video` (Meta Muse Video 2, Seedance 2.6 Flash & Edit, Kling 4.5, Veo 3.1, Wan 3.0, HappyWan) with copyable cURL/Python/TypeScript Batch API payloads.
- **[1-Click Google Colab Batch Pipeline](https://colab.research.google.com/github/founden-bot/ai-video-agency-kit/blob/main/notebooks/commercial_video_batch_pipeline.ipynb)** & **[StackBlitz Remotion Starter](https://stackblitz.com/github/founden-bot/ai-video-agency-kit/tree/main/remotion-commercial-ad-starter)**
- **Pay-per-result packs ($5 to $1,000, valid 12 months) & Studio ($49/mo, $490/yr) / Agency ($149/mo, $1,490/yr) plans**: [genmagic.co/pricing](https://genmagic.co/pricing?utm_source=github-plugin&utm_medium=readme&utm_campaign=commercial-dec30)
