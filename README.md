# Seed Audio 1.5 API Guide, Demos & Use Cases

[简体中文](README.zh-CN.md) · [Listen to demos](docs/demos.md) · [API quickstart](docs/api.md) · [Prompt recipes](docs/use-cases.md) · [Developer projects](docs/projects.md)

Seed Audio 1.5 is ByteDance Seed's audio creation model for dialogue, sound effects, music, and post-production. This independent guide helps you try the model, choose the right workflow, and integrate it with Python, Node.js, or cURL. [Official release notes](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)

| What do you want to do? | Start here | What to listen for |
| --- | --- | --- |
| Make a voice-over or audio drama from a script | [Text-to-audio example](docs/api.md#fal-python-and-nodejs) | Natural delivery, clear dialogue, consistent characters |
| Add dialogue and Foley to a silent clip | [Video-to-audio recipe](docs/use-cases.md#sound-for-a-product-video) | Effects land on the action and leave space for speech |
| Dub an English or Chinese video into another language | [Video translation demo and API](docs/demos.md#video-translation) | Pauses match the cuts and names are pronounced correctly |
| Split dialogue, music, and effects into separate tracks | [Stem separation demo and API](docs/demos.md#stem-separation) | Speech stays intelligible and bleed is manageable |
| Integrate with an editor or agent | [ComfyUI, DaVinci Resolve, and MCP](docs/projects.md) | Track naming, timeline alignment, and reusable workflow files |

## Try Seed Audio 1.5

1. Open the [demo gallery](docs/demos.md) and play the source examples before choosing a workflow.
2. To try your own script without writing code, open the [Seed Audio 1.5 playground on fal](https://fal.ai/models/bytedance/seed-audio-1.5/text-to-audio). The [official announcement](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production) also lists Dreamina.
3. To integrate, start with the [API quickstart](docs/api.md). It includes a no-key dry run, four fal request files, and a BytePlus ModelArk cURL example.

## What can Seed Audio 1.5 do?

ByteDance describes generation with text, audio, and video references, up to six audio references, up to six minutes per generation, and timestamp instructions for voices, music, ambience, and effects. Account access, inputs, file limits, and returned fields vary by provider. Check the service documentation before sending a long clip. [Official model overview](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)

For existing footage, use **video-to-audio** when you already know what should be spoken or heard. Use **video translation** when you want a new-language performance of the existing speech. For a mixed recording, request **stem separation** and identify tracks using the returned descriptions.

## Repository and agent index

[GitHub source and examples](https://github.com/toolution/seed-audio-1-5) · [Agent index](llms.txt) · [Documentation site](https://toolution.github.io/seed-audio-1-5/)

## Contribute a workflow

Share a public demo, workflow, or reproducible integration through the [project submission form](https://github.com/toolution/seed-audio-1-5/issues/new?template=showcase.yml). Repository code and original documentation are under the [MIT License](LICENSE). Linked media and external projects retain their respective terms.
