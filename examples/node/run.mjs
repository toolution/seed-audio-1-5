import { readFile } from "node:fs/promises";
import { fal } from "@fal-ai/client";

async function main() {
  const [mode, inputPath, ...extra] = process.argv.slice(2);
  const modes = ["text-to-audio", "video-dubbing", "video-translation", "stem-separation"];
  if (!modes.includes(mode) || !inputPath || extra.length) {
    throw new Error("Usage: node run.mjs <mode> <request.json>");
  }
  if (!process.env.FAL_KEY) {
    throw new Error("Set FAL_KEY in your environment");
  }

  const input = JSON.parse(await readFile(inputPath, "utf8"));
  const endpoint = `bytedance/seed-audio-1.5/${mode}`;
  const { request_id: requestId } = await fal.queue.submit(endpoint, { input });
  console.error(`Request ID: ${requestId}`);
  await fal.queue.subscribeToStatus(endpoint, { requestId, timeout: 600_000 });
  const { data } = await fal.queue.result(endpoint, { requestId });
  console.log(JSON.stringify(data, null, 2));
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
