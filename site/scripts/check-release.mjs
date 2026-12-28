import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { selectRelease } from "./release-selection.mjs";

const plan = selectRelease();

const output = new URL("../release/", import.meta.url);
const root = fileURLToPath(output);
const files = (await readdir(root, { recursive: true, withFileTypes: true }))
  .filter((entry) => entry.isFile())
  .map(({ parentPath, name }) => join(parentPath, name).slice(root.length))
  .sort();
assert.ok(files.length <= 1_000, "The release exceeds the Pages dashboard upload limit.");
const fileSet = new Set(files);
const redirects = new Map([
  ["index.html", "/en/manifesto/"],
  ["en/index.html", "/en/manifesto/"],
  ["pt-br/index.html", "/pt-br/manifesto/"],
]);
const sealedEntries = new Map(plan.entries.map((entry) => [entry.key, entry]));
const localized = { en: new Map(), "pt-br": new Map() };
const assets = {};
const urls = Object.fromEntries(plan.entries.map(({ key }) => [key, {}]));

for (const file of files) {
  const bytes = await readFile(new URL(file, output));
  assert.ok(bytes.length <= 25 * 1024 * 1024, `${file} exceeds the Pages upload limit.`);
  assets[file] = { bytes: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") };
  if (!file.endsWith(".html")) continue;
  const html = bytes.toString("utf8");
  if (redirects.has(file)) {
    assert.ok(html.includes(`url=${redirects.get(file)}`), `${file} redirects to the wrong edition.`);
    redirects.delete(file);
    continue;
  }
  const locale = file.split("/")[0];
  assert.ok(Object.hasOwn(localized, locale), `Unexpected HTML page: ${file}`);
  const language = locale === "en" ? "en" : "pt-BR";
  assert.ok(html.includes(`<html lang="${language}"`), `Wrong language on ${file}`);
  assert.doesNotMatch(html, /<meta name="robots"[^>]*noindex|class="preview-label"/i, file);
  const [, key] = html.match(/<body data-entry-key="([^"]+)"/) ?? [];
  const entry = sealedEntries.get(key);
  assert.ok(entry && !localized[locale].has(key), `Unexpected or duplicate entry in ${file}`);
  assert.ok(html.includes(`datetime="${entry.date}"`), `Release date missing in ${file}`);
  localized[locale].set(key, html);
  const page = new URL(file.replace(/index\.html$/, ""), `${plan.origin}/`);
  urls[key][locale] = page.href;
  assert.ok(html.includes(`rel="canonical" href="${page.href}"`), `Canonical URL missing in ${file}`);
  for (const [, href] of html.matchAll(/\shref="([^"]+)"/g)) {
    const url = new URL(href, page);
    if (url.origin !== plan.origin) continue;
    const localPath = url.pathname.slice(1);
    assert.ok(fileSet.has(localPath.endsWith("/") ? `${localPath}index.html` : localPath), `${file} has a missing link: ${href}`);
  }
}

assert.equal(redirects.size, 0, "One or more launch redirects are missing.");
for (const [locale, pages] of Object.entries(localized)) {
  const other = locale === "en" ? "pt-br" : "en";
  const feed = await readFile(new URL(`${locale}/feed.xml`, output), "utf8");
  assert.equal(pages.size, plan.entries.length, `${locale} is missing one or more approved entries.`);
  assert.equal([...feed.matchAll(/<item>/g)].length, pages.size, `Unexpected item count in ${locale} feed.`);
  for (const [key, html] of pages) {
    const otherUrl = localized[other].get(key).match(/rel="canonical" href="([^"]+)"/)[1];
    const otherLanguage = other === "en" ? "en" : "pt-BR";
    assert.ok(html.includes(`hreflang="${otherLanguage}" href="${otherUrl}"`), `Wrong language switch for ${key}`);
    const canonical = html.match(/rel="canonical" href="([^"]+)"/)[1];
    assert.ok(feed.includes(`<guid>${canonical}</guid>`), `Missing ${key} in feed.`);
  }
}
const build = execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" }).trim();
await writeFile(new URL("../release-record.json", import.meta.url), JSON.stringify({ build, ...plan, assets, urls }, null, 2) + "\n");
console.log(`Verified ${plan.entries.length} bilingual release entries and ${files.length} assets.`);
