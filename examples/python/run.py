"""Submit one Seed Audio 1.5 job to fal, or resume a previously submitted job."""

import argparse
import json
import os
import sys
from pathlib import Path

MODES = {
    "text-to-audio": ("prompt",),
    "video-dubbing": ("video_url", "prompt"),
    "video-translation": ("video_url", "target_language"),
    "stem-separation": ("audio_url",),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--input", type=Path, help="Provider request JSON file")
    action.add_argument("--request-id", help="Resume a previously submitted job")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print the request locally")
    args = parser.parse_args()
    endpoint = f"bytedance/seed-audio-1.5/{args.mode}"

    if args.input:
        try:
            data = json.loads(args.input.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        if not isinstance(data, dict):
            parser.error("Input must be a JSON object")
        for field in MODES[args.mode]:
            if not isinstance(data.get(field), str) or not data[field].strip():
                parser.error(f"{field} must be a nonempty string")

    if args.dry_run:
        if not args.input:
            parser.error("--dry-run requires --input")
        print(json.dumps({"endpoint": endpoint, "input": data}, ensure_ascii=False, indent=2))
        return

    if not os.environ.get("FAL_KEY"):
        parser.error("Set FAL_KEY in your environment")
    import fal_client

    if args.request_id:
        handle = fal_client.sync_client.get_handle(endpoint, args.request_id)
    else:
        handle = fal_client.submit(endpoint, arguments=data)
        print(f"Request ID: {handle.request_id}", file=sys.stderr, flush=True)
    print(json.dumps(handle.get(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
