# Consistent characters and products

Send up to nine pictures as `references` and the clip keeps the people, products or places in them. None of them has to be a frame of the clip. Say in the prompt who is who, in the order sent.

## The same person in a new scene

```bash
curl https://genmagic.co/api/v1/videos \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bytedance/seedance-2.0",
    "prompt": "Image 1 is the doctor, image 2 the clinic door. The doctor walks through the door and greets the camera.",
    "references": ["https://example.com/doctor.png", "https://example.com/clinic-door.png"]
  }'
```

A clip follows `references` or opens on an `image`, not both. Models made for it have `capabilities.references` set to `true`; without a `model`, one of them is chosen.

## The same voice in every clip

A model makes up a new voice for every clip. Give each character one with `voices`, up to three in a clip, on models whose `capabilities.character_voices` is `true`:

```json
{
  "model": "bytedance/seedance-2.0-mini",
  "references": ["https://example.com/ada.png"],
  "voices": ["girl"],
  "prompt": "Image 1 is Ada. Audio 1 is the voice of Ada. Ada lifts the little robot onto the workbench and says: \"Up you go.\""
}
```

The voices are `girl`, `boy`, `woman`, `man`, `deep`, `storyteller`, `grandmother`, `robot`, `villain` and `creature`.

## Several scenes of one story

Send the same references with every clip, keep one model for the whole story, and repeat the same sentence about the style in every prompt. To make all scenes in one request, see [Batch video generation](batch-video-generation.md).
