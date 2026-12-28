import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";

const record = JSON.parse(await readFile(new URL("../release-record.json", import.meta.url), "utf8"));
assert.deepEqual(record.entries.map((entry) => entry.key), ["manifesto"]);

for (const path of ["en/manifesto/", "pt-br/manifesto/"]) {
  const url = new URL(path, `${record.origin}/`);
  const response = await fetch(url, { redirect: "error", signal: AbortSignal.timeout(30_000) });
  assert.ok(response.ok, `${url.href} returned HTTP ${response.status}.`);
  const robots = response.headers.get("x-robots-tag") ?? "";
  assert.doesNotMatch(robots, /\b(noindex|none)\b/i, `${url.href} is not indexable.`);
  const bytes = Buffer.from(await response.arrayBuffer());
  const digest = createHash("sha256").update(bytes).digest("hex");
  assert.equal(digest, record.assets[`${path}index.html`].sha256, `${url.href} differs from the verified release.`);
  console.log(`Verified ${url.href}`);
}
