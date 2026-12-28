import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import plan from "../release.json";
import { selectRelease } from "../scripts/release-selection.mjs";
import { type Locale } from "./editions";

export const isRelease = import.meta.env.MODE === "release";
export const releaseOrigin = plan.origin;

const root = new URL("../../", import.meta.url);
const oid = /^[0-9a-f]{40}$/;
const date = /^\d{4}-\d{2}-\d{2}$/;
const key = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
type ReleaseEntry = (typeof plan.entries)[number];

export function releaseEntries(order: string[]): ReleaseEntry[] {
  const expectedOrder = ["manifesto", ...order];
  if (new URL(plan.origin).origin !== plan.origin || !plan.origin.startsWith("https://")) {
    throw new Error("The release origin must be an HTTPS origin.");
  }
  if (plan.entries.length === 0 || plan.entries.some((entry, index) => entry.key !== expectedOrder[index])) {
    throw new Error("The release must start with the manifesto and follow essay order without gaps.");
  }
  let priorDate = "";
  for (const entry of plan.entries) {
    const parsedDate = new Date(entry.date);
    if (!key.test(entry.key) || !date.test(entry.date) || !Number.isFinite(parsedDate.getTime())
        || parsedDate.toISOString().slice(0, 10) !== entry.date || entry.date < priorDate) {
      throw new Error(`Invalid release key or date for ${entry.key}.`);
    }
    if (!oid.test(entry.revision)) throw new Error(`Invalid approved revision for ${entry.key}.`);
    git("merge-base", "--is-ancestor", entry.revision, "HEAD");
    if (entry.key !== "manifesto" && git("show", "-s", "--format=%s", entry.revision).trim()
        !== `Clear essay for publication: ${entry.key}`) {
      throw new Error(`The release revision for ${entry.key} is missing its essay clearance.`);
    }
    priorDate = entry.date;
  }
  return selectRelease().entries;
}

export function readApproved(entry: ReleaseEntry, locale: Locale, path: string): string {
  const expected = entry.blobs[locale];
  const object = `${entry.revision}:${path}`;
  if (!oid.test(expected) || git("rev-parse", object).trim() !== expected) {
    throw new Error(`The ${locale} file for ${entry.key} does not match the approved blob.`);
  }
  return git("show", object);
}

function git(...args: string[]): string {
  return execFileSync("git", args, { cwd: fileURLToPath(root), encoding: "utf8" });
}
