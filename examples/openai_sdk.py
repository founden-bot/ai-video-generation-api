# The OpenAI Python library pointed at GenMagic.
# Needs GENMAGIC_API_KEY in the environment and `pip install openai`.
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
