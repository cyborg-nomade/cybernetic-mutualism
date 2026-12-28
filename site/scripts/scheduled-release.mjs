import { appendFile } from "node:fs/promises";
import { isDeepStrictEqual } from "node:util";
import { pathToFileURL } from "node:url";
import plan from "../release.json" with { type: "json" };

const berlinClock = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Berlin",
  year: "numeric",
  month: "2-digit",
  day: "2-digit",
  hour: "2-digit",
  hourCycle: "h23",
});

const closingSlug = "cybernetic-mutualism-manifesto-relaunch";
const wordpressApi = "https://public-api.wordpress.com/rest/v1.1/sites/109675820/posts";
const releaseMarker = "antinomia-release.json";

export function dueRelease(now = new Date(), entries = plan.entries) {
  const { year, month, day, hour } = Object.fromEntries(
    berlinClock.formatToParts(now).map(({ type, value }) => [type, value]),
  );
  const today = `${year}-${month}-${day}`;
  if (today < "2027-01-01" || (today === "2027-01-01" && hour < "12")) return [];
  return entries.filter(({ date }) => date < today || (date === today && hour >= "12"));
}

async function publicJson(url, request) {
  try {
    const response = await request(url, { signal: AbortSignal.timeout(20_000), redirect: "error" });
    if (response.ok) return await response.json();
    console.log(`Public release check at ${url} returned HTTP ${response.status}.`);
  } catch (error) {
    console.log(`Public release check at ${url} failed: ${error.message}`);
  }
  return null;
}

export async function planPublication(now = new Date(), request = fetch) {
  const entries = dueRelease(now);
  if (!entries.length) return { date: "", deploy: false, handoff: false };
  const date = entries.at(-1).date;
  const [live, closingPost] = await Promise.all([
    publicJson(`${plan.origin}/${releaseMarker}`, request),
    publicJson(`${wordpressApi}/slug:${closingSlug}?fields=slug,status`, request),
  ]);
  if (live?.through > date) {
    throw new Error(`The live release ${live.through} is ahead of the scheduled release ${date}.`);
  }
  return {
    date,
    deploy: live?.origin !== plan.origin || live?.through !== date || !isDeepStrictEqual(live.entries, entries),
    handoff: closingPost?.slug !== closingSlug || closingPost.status !== "publish",
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const result = await planPublication();
  await appendFile(process.env.GITHUB_OUTPUT, Object.entries(result).map(([key, value]) => `${key}=${value}\n`).join(""));
  console.log(result.date ? `Due release: ${result.date}.` : "There is no release due yet.");
}
