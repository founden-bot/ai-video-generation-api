# Use the OpenAI SDK for video (code written for Sora)

Code written for OpenAI's Videos API runs here with another base URL, key and model. `create`, `retrieve` and `download_content` all work, and so does Python's `create_and_poll` (the JavaScript library has no such helper for video, so the example below asks in a loop).

## Python

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://genmagic.co/api/v1", api_key=os.environ["GENMAGIC_API_KEY"])

video = client.videos.create_and_poll(
    model="google/veo-3.1-lite",
    prompt="A paper boat sails down a rain gutter, slow motion",
    seconds="4",
    size="1280x720",
)
if video.status == "completed":
    client.videos.download_content(video.id).write_to_file("boat.mp4")
else:
    print(video.error)
```

## JavaScript

```js
import OpenAI from "openai";
import { writeFile } from "node:fs/promises";

const client = new OpenAI({ baseURL: "https://genmagic.co/api/v1", apiKey: process.env.GENMAGIC_API_KEY });

let video = await client.videos.create({
  model: "google/veo-3.1-lite",
  prompt: "A paper boat sails down a rain gutter, slow motion",
  seconds: "4",
  size: "1280x720",
});
while (video.status === "queued" || video.status === "in_progress") {
  await new Promise((done) => setTimeout(done, 10_000));
  video = await client.videos.retrieve(video.id);
}
if (video.status === "completed") {
  const file = await client.videos.downloadContent(video.id);
  await writeFile("boat.mp4", Buffer.from(await file.arrayBuffer()));
} else {
  console.log(video.error);
}
```

## What stays and what changes

- `seconds`, `size` and an `input_reference` picture are read as before.
- A request that still names `sora-2` runs on Veo 3.1 Fast, and `sora-2-pro` on Veo 3.1. The answer's `model` says which one ran.
- Answers have OpenAI's shape: ids that start with `video_`, and the statuses `queued`, `in_progress`, `completed` and `failed`.
