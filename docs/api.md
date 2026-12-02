# Seed Audio 1.5 API quickstart

Run commands from the cloned repository root. Python and Node.js use fal's asynchronous queue. The cURL example uses BytePlus ModelArk's synchronous endpoint. Model access and billing depend on the account and provider.

## fal Python and Node.js

| Task | Request file | Required fields | Result |
| --- | --- | --- | --- |
| Text to audio | [text-to-audio.json](../examples/inputs/text-to-audio.json) | `prompt` | `audio.url` |
| Video dubbing using a supplied script | [video-dubbing.json](../examples/inputs/video-dubbing.json) | `video_url`, `prompt` | `audio.url` |
| Video translation from existing speech | [video-translation.json](../examples/inputs/video-translation.json) | `video_url`, `target_language` | `video.url`, `audio.url`, optional `subtitles.url` and `source_subtitles.url` |
| Stem separation | [stem-separation.json](../examples/inputs/stem-separation.json) | `audio_url` | `stems[]`, each with `audio.url`, `type`, and `description` |

Replace the example.com URLs with fetchable HTTPS URLs to media you can use. For translation, fal expects a source video with English or Chinese speech. For separation, inspect `type` and `description` when choosing files to save. [Text API](https://fal.ai/models/bytedance/seed-audio-1.5/text-to-audio/api) · [Dubbing API](https://fal.ai/models/bytedance/seed-audio-1.5/video-dubbing/api) · [Translation API](https://fal.ai/models/bytedance/seed-audio-1.5/video-translation/api) · [Stem API](https://fal.ai/models/bytedance/seed-audio-1.5/stem-separation/api)

### Python

Inspect a request locally before creating an account or installing the SDK.

```sh
git clone https://github.com/toolution/seed-audio-1-5.git
cd seed-audio-1-5
python3 examples/python/run.py text-to-audio --input examples/inputs/text-to-audio.json --dry-run
```

For generation, set `FAL_KEY` in your local environment using a key from your fal account.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r examples/python/requirements.txt
.venv/bin/python examples/python/run.py text-to-audio --input examples/inputs/text-to-audio.json > result.json
```

The script prints the request ID to stderr. If a request is already queued, retrieve that result using its ID.

```sh
.venv/bin/python examples/python/run.py text-to-audio --request-id YOUR_REQUEST_ID > result.json
```

### Node.js

Use Node.js 20+ and set the same `FAL_KEY` in the server or terminal environment. The script logs the queue request ID and writes the result to stdout.

```sh
npm --prefix examples/node ci
node examples/node/run.mjs text-to-audio examples/inputs/text-to-audio.json > result.json
```

Change both the mode and the file path to run a different task. Download the output URLs promptly. Keep the API key on the server if you expose the workflow in a web app.

## BytePlus ModelArk cURL

Activate Seed Audio 1.5 in your ModelArk account for `ap-southeast-1`, then set `ARK_API_KEY` in your terminal. The example uses the synchronous endpoint and model ID documented by the BytePlus solution team's ComfyUI integration. [Access and model details](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Request implementation](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/blob/main/nodes/seed_audio15_api.py)

```sh
curl --fail-with-body --silent --show-error --max-time 600 \
  'https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations' \
  -H "Authorization: Bearer ${ARK_API_KEY:?Set ARK_API_KEY first}" \
  -H 'Content-Type: application/json' \
  --data-binary @examples/modelark-text-to-audio.json > modelark-result.json
```

[ModelArk request file](../examples/modelark-text-to-audio.json)

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Unauthorized or model unavailable | Key, permissions, model activation, region, and balance. |
| Media URL rejected | Check whether the provider can fetch it, whether the signed link expires too soon, and whether the format, duration, and resolution are supported. |
| Queue wait interrupted | Resume using the existing request ID before submitting again. |
| Language or names sound off | Shorten the clip, proofread the source, and try a glossary or an approved target SRT where supported. |
| A stem contains other sounds | Solo dialogue pauses to assess leakage, then try a more specific description on a short extract. |

The fal examples were checked against the provider's published schemas. Local SDK checks use simulated responses. Paid generation and account activation need a live provider key.

[Use cases](use-cases.md) · [Demo gallery](demos.md) · [Home](../README.md)
