# Seed Audio 1.5 prompts and use cases

Start with an input clip of 10–20 seconds or a few lines of dialogue. Put exact words in quotes, describe each speaker once, and note where a sound should enter or leave. These sample prompts are original starting points. The [demo gallery](demos.md) links to reference output.

## Sound for a product video

Use video-to-audio when the edit is locked and you have a script. Replace the timestamps with the actual cuts and describe the audible action.

```text
A relaxed, clear English narrator. Say only the words in quotes.
[0.0s:2.0s] Soft room tone. A zipper opens in sync with the close-up.
[2.0s:7.0s] Narrator: "Keep the things you reach for in the side pocket."
[7.0s:10.0s] A soft fabric rustle, then room tone fades.
Keep effects below the narrator. No background music.
```

Check the zipper transient against the first frame of movement and make sure the final word finishes before the cut. [API request](../examples/inputs/video-dubbing.json)

## Two-character audio drama

Use text to audio. To reuse a voice, supply an authorized reference and map it to the named character using the syntax of your provider.

```text
Setting: a late-night station. Very low platform ambience throughout.
Mina speaks in a calm, close voice. Jules sounds out of breath.
[0.0s:2.0s] Footsteps stop, then a brief pause.
[2.0s:5.0s] Mina: "Did you hear the last announcement?"
[5.0s:9.0s] Jules: "Just the part about platform four."
Say only the quoted dialogue. Leave a short pause between speakers.
```

Check that speaker identity and the sense of distance survive the exchange. [API request](../examples/inputs/text-to-audio.json)

## Translate a product tutorial

Use video translation for existing English or Chinese voice-over. For example, set `target_language` to `es-ES`. Use a glossary for fixed product terms, or supply your approved target-language SRT when the provider supports custom subtitles. Compare the translated speech with the original cuts, check calls to action, and proofread subtitle line breaks. [API request](../examples/inputs/video-translation.json)

## Recover editable stems from a mixed recording

Ask for dialogue, effects, and music separately. For interviews, try a second short input focused on the moments where two speakers overlap.

```text
Separate foreground dialogue, background music, and room sounds.
Label each track by its contents. Keep pauses and offsets aligned to the original recording.
```

Solo the dialogue and listen at pauses for leaked music. Play all stems together against the original before changing levels. [API request](../examples/inputs/stem-separation.json)

[API quickstart](api.md) · [Home](../README.md)
