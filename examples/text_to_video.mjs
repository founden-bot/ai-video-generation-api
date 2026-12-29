// Text to video in JavaScript (Node 18 or newer, no packages).
// Needs GENMAGIC_API_KEY in the environment.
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
