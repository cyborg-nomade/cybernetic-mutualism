import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const revision = process.argv[2];
assert.match(revision ?? "", /^[a-f0-9]{40}$/, "Supply the full source commit SHA.");

const dist = new URL("../dist/", import.meta.url);
const files = (await readdir(dist, { recursive: true, withFileTypes: true }))
  .filter((entry) => entry.isFile())
  .map((entry) => pathToFileURL(join(entry.parentPath, entry.name)).href.slice(dist.href.length))
  .sort();
assert.ok(files.length <= 1_000, "The preview exceeds the Pages dashboard upload limit.");

const manifest = Object.create(null);
const origin = "https://preview.example";
const entryPage = await readFile(new URL("index.html", dist), "utf8");
assert.match(entryPage, /url=\/en\/manifesto\//i, "The root should open the English manifesto.");

const fileSet = new Set(files);
for (const file of files) {
  const bytes = await readFile(new URL(file, dist));
  assert.ok(bytes.length <= 25 * 1024 * 1024, `${file} exceeds the 25 MiB asset limit.`);
  manifest[file] = { bytes: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") };

  if (!file.endsWith(".html")) continue;
  const html = bytes.toString("utf8");
  if (file.split("/").length > 2) {
    const language = file.startsWith("pt-br/") ? "pt-BR" : "en";
    assert.ok(html.includes(`<html lang="${language}"`), `${file} has the wrong language.`);
    assert.match(html, /<meta name="robots" content="noindex, nofollow"/, `${file} is indexable.`);
  }
  const page = new URL(file.replace(/index\.html$/, ""), origin);
  for (const [, reference] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
    const target = new URL(reference, page);
    if (target.origin !== origin) continue;
    const path = target.pathname.slice(1);
    const targetFile = target.pathname.endsWith("/") ? `${path}index.html` : path;
    assert.ok(fileSet.has(targetFile), `${file} has a missing link target: ${reference}`);
  }
}

console.log(JSON.stringify({ revision, files: manifest }, null, 2));
