import assert from "node:assert/strict";
import { readdir, readFile, stat } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = new URL("../download/", import.meta.url);
const startPage = await readFile(new URL("index.html", root), "utf8");
assert.match(startPage, /<h1>[^<]+<\/h1>/, "The download should open on the manifesto.");

const pointNumbers = Array.from({ length: 13 }, (_, index) => String(index + 1));
for (const file of ["index.html", "en/manifesto/index.html", "pt-br/manifesto/index.html"]) {
  const html = await readFile(new URL(file, root), "utf8");
  for (const attribute of ["id", "href"]) {
    const points = [...html.matchAll(new RegExp(` ${attribute}="#?point-(\\d+)"`, "g"))]
      .map(([, number]) => number);
    assert.deepEqual(points, pointNumbers, `${file} must have all 13 manifesto points in order for ${attribute}.`);
  }
}

const entries = await readdir(fileURLToPath(root), { recursive: true, withFileTypes: true });
for (const entry of entries.filter((item) => item.isFile() && item.name.endsWith(".html"))) {
  const page = pathToFileURL(join(entry.parentPath, entry.name));
  const html = await readFile(page, "utf8");
  assert.doesNotMatch(html, /http-equiv="refresh"/i, `${page} redirects`);

  for (const [, reference] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
    const target = new URL(reference, page);
    if (target.protocol !== "file:") continue;

    assert.ok(target.href.startsWith(root.href), `${page} links outside the download: ${reference}`);
    assert.ok((await stat(target)).isFile(), `${page} must link to a file: ${reference}`);
  }
}
