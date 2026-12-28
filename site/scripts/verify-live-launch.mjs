import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { setTimeout } from "node:timers/promises";

const recordBytes = await readFile(new URL("../release-record.json", import.meta.url));
const record = JSON.parse(recordBytes);
assert.equal(record.entries[0]?.key, "manifesto");
const assets = process.argv.includes("--all")
  ? [...Object.keys(record.assets), "antinomia-release.json"]
  : ["en/manifesto/index.html", "pt-br/manifesto/index.html"];

async function verify(asset) {
  const path = asset.replace(/(^|\/)index\.html$/, "$1");
  const url = new URL(path, `${record.origin}/`);
  const response = await fetch(url, {
    redirect: "error",
    signal: AbortSignal.timeout(30_000),
    headers: { "Cache-Control": "no-cache" },
  });
  assert.ok(response.ok, `${url.href} returned HTTP ${response.status}.`);
  const robots = response.headers.get("x-robots-tag") ?? "";
  assert.doesNotMatch(robots, /\b(noindex|none)\b/i, `${url.href} is not indexable.`);
  const bytes = Buffer.from(await response.arrayBuffer());
  const digest = createHash("sha256").update(bytes).digest("hex");
  const expected = asset === "antinomia-release.json"
    ? createHash("sha256").update(recordBytes).digest("hex")
    : record.assets[asset].sha256;
  assert.equal(digest, expected, `${url.href} differs from the verified release.`);
  console.log(`Verified ${url.href}`);
}

let pending = assets;
for (const delay of [0, 15_000, 30_000, 60_000]) {
  if (delay) await setTimeout(delay);
  const results = await Promise.allSettled(pending.map(verify));
  for (const result of results) {
    if (result.status === "rejected") console.error(result.reason.message);
  }
  pending = pending.filter((_, index) => results[index].status === "rejected");
  if (pending.length === 0) break;
}
assert.equal(pending.length, 0, "One or more release assets could not be verified on production.");
