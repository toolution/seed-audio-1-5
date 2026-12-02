# Seed Audio 1.5 demos and audio samples

These samples come from the model publisher or API provider. Open them to listen without making an API request. The official videos illustrate the workflows described in the [ByteDance Seed release](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production).

## Text to audio and audio drama

- **Multicharacter audiobook**. Listen for distinct voices and continuity as the scene develops. [Play in the official release, under “Generate up to six minutes of audio”](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)
- **Short speech sample and prompt**. The provider playground shows the submitted prompt and an audio result. [fal text-to-audio sample](https://fal.ai/models/bytedance/seed-audio-1.5/text-to-audio)

## Video to audio

- **Soundtrack from video references**. Compare footfalls, object interactions, and ambience with the visual cuts. [Play the ByteDance example](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4mx2pdwc8.mp4)
- **Timed effects**. Listen for where each sound begins and ends. [Play the ByteDance timing example](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4mx2pfpu5.mp4)

## Video translation

- **Original and translated video**. Play both halves on the provider example page and compare pause length, voice delivery, and how long translated lines stay on screen. [fal input and result](https://fal.ai/models/bytedance/seed-audio-1.5/video-translation)
- **Official multilingual dubbing example**. [Play the ByteDance example](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4mx2pe8d3.mp4)
- **Build it**. The fal API returns dubbed video and audio and may also return SRT files. [Request and result fields](api.md#fal-python-and-nodejs)

## Stem separation

- **Track isolation**. Start with the original mix in the official release, then compare the stems for bleed at dialogue pauses and transitions. [Official demo under “Separate audio into individual tracks”](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)
- **Try your own mix**. The playground shows the input controls and result. [fal stem separation](https://fal.ai/models/bytedance/seed-audio-1.5/stem-separation)
- **Build it**. Save each returned stem using its description and type. [Request and result fields](api.md#fal-python-and-nodejs)

[Use cases and prompts](use-cases.md) · [Developer projects](projects.md) · [Home](../README.md)
