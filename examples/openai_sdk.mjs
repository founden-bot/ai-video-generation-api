// The OpenAI JavaScript library pointed at GenMagic.
// Needs GENMAGIC_API_KEY in the environment and `npm install openai`.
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
