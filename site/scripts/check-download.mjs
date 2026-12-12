import assert from "node:assert/strict";
import { readdir, readFile, stat } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import order from "../src/essay-order.json" with { type: "json" };
import inventory from "../../research/data/cycle-5/wordpress-inventory-2026-12-07.json" with { type: "json" };

const root = new URL("../download/", import.meta.url);
const startPage = await readFile(new URL("index.html", root), "utf8");
assert.match(startPage, /<h1>[^<]+<\/h1>/, "The download should open on the manifesto.");

const pointNumbers = order.points.map((_, index) => String(index + 1));
assert.equal(pointNumbers.length, 13);
for (const file of ["index.html", "en/manifesto/index.html", "pt-br/manifesto/index.html"]) {
  const html = await readFile(new URL(file, root), "utf8");
  for (const attribute of ["id", "href"]) {
    const points = [...html.matchAll(new RegExp(` ${attribute}="#?point-(\\d+)"`, "g"))]
      .map(([, number]) => number);
    assert.deepEqual(points, pointNumbers, `${file} must have all 13 manifesto points in order for ${attribute}.`);
  }
  const essays = [...html.matchAll(/ data-point-essay="(\d+)"/g)].map(([, number]) => number);
  assert.deepEqual(essays, pointNumbers, `${file} must link to every point essay in order.`);
}

const entries = await readdir(fileURLToPath(root), { recursive: true, withFileTypes: true });
const pages = new Map();
for (const entry of entries.filter((item) => item.isFile() && item.name.endsWith(".html"))) {
  const page = pathToFileURL(join(entry.parentPath, entry.name));
  pages.set(page.href, await readFile(page, "utf8"));
}
const archivePosts = [
  ...inventory.publicWordPressPosts.filter((post) => post.source.path.startsWith("posts/")),
  ...inventory.scheduledWordPressPostsToReconcile,
];
const expectedEssays = new Set([
  ...order.points.map((key) => `posts/${key}.md`),
  ...archivePosts.map((post) => post.source.path),
  ...order.intake.map((key) => `posts/${key}.md`),
]);

for (const directory of ["en/essays/", "pt-br/ensaios/"]) {
  const prefix = new URL(directory, root).href;
  assert.equal(
    [...pages.keys()].filter((page) => page.startsWith(prefix)).length,
    expectedEssays.size,
    `The download must include every essay in ${directory}.`,
  );
}

for (const [page, html] of pages) {
  assert.doesNotMatch(html, /http-equiv="refresh"/i, `${page} redirects`);

  const switchLinks = [...html.matchAll(/<a [^>]*href="([^"]+)"[^>]*hreflang="([^"]+)"/g)];
  assert.equal(switchLinks.length, 1, `${page} must link to exactly one alternate edition.`);
  const [, link, language] = switchLinks[0];
  const alternate = new URL(link, page);
  const alternateHtml = pages.get(alternate.href);
  assert.ok(alternateHtml?.includes(`<html lang="${language}"`), `${page} links to the wrong edition.`);
  if (page !== new URL("index.html", root).href) {
    const reverse = alternateHtml.match(/<a [^>]*href="([^"]+)"[^>]*hreflang="/);
    assert.ok(reverse && new URL(reverse[1], alternate).href === page, `${page} has a one-way language switch.`);
  }

  for (const [, reference] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
    const target = new URL(reference, page);
    if (target.protocol !== "file:") continue;

    assert.ok(target.href.startsWith(root.href), `${page} links outside the download: ${reference}`);
    assert.ok((await stat(target)).isFile(), `${page} must link to a file: ${reference}`);
    if (target.hash) {
      const fragment = decodeURIComponent(target.hash.slice(1));
      target.hash = "";
      const contents = pages.get(target.href);
      assert.ok(contents?.includes(`id="${fragment}"`), `${page} links to a missing heading: ${reference}`);
    }
  }
}
