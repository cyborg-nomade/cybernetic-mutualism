import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { parse, stringify } from "smol-toml";
import plan from "../release.json" with { type: "json" };

const root = new URL("../../", import.meta.url);
const git = (...args) => execFileSync("git", args, { cwd: fileURLToPath(root), encoding: "utf8" });
const [manifesto] = plan.entries;
assert.equal(manifesto.key, "manifesto");
assert.match(manifesto.revision, /^[0-9a-f]{40}$/);
git("merge-base", "--is-ancestor", manifesto.revision, "HEAD");
const source = `${manifesto.revision}:MANIFESTO.md`;
assert.equal(git("rev-parse", source).trim(), manifesto.blobs.en);
const [, meta, text] = git("show", source).match(/^\+\+\+\n([\s\S]*?)\n\+\+\+\n([\s\S]+)$/);
const { title, excerpt } = parse(meta);
const frontmatter = stringify({
  title,
  excerpt,
  slug: "cybernetic-mutualism-manifesto-relaunch",
  status: "draft",
});
const handoff = [
  "antinomia imediata is moving. this is the final post on this WordPress blog.",
  `read the manifesto on the new site in [English](${plan.origin}/en/manifesto/)`,
  `or [Português (Brasil)](${plan.origin}/pt-br/manifesto/).`,
].join("\n");
const body = text.trimStart().replace(/^(# [^\n]+)\n\n/, `$1\n\n${handoff}\n\n`)
  .replace("](research/decisions/first-cycle-synthesis.md)", "](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/first-cycle-synthesis.md)");
assert.ok(body.includes(handoff), "Could not insert the handoff after the title.");
process.stdout.write(`+++\n${frontmatter.trimEnd()}\n+++\n\n${body}`);
