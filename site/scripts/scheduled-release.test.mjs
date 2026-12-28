import assert from "node:assert/strict";
import { test } from "node:test";
import plan from "../release.json" with { type: "json" };
import { dueRelease, planPublication } from "./scheduled-release.mjs";

const date = (time) => new Date(time);
const first = { key: "manifesto", date: "2027-01-01" };
const second = { key: "example-essay", date: "2027-01-02" };
const entries = [first, second];
const closingPost = { slug: "cybernetic-mutualism-manifesto-relaunch", status: "publish" };

test("January cutover cannot publish before noon Berlin time", () => {
  for (const time of ["2026-12-31T23:59:00Z", "2027-01-01T10:59:59Z"]) {
    assert.deepEqual(dueRelease(date(time), entries), []);
  }
  assert.deepEqual(dueRelease(date("2027-01-01T11:00:00Z"), entries), [first]);
});

test("a future essay waits for noon, while overdue releases can always catch up", () => {
  assert.deepEqual(dueRelease(date("2027-01-02T10:59:00Z"), entries), [first]);
  assert.deepEqual(dueRelease(date("2027-01-02T11:00:00Z"), entries), entries);
  assert.deepEqual(dueRelease(date("2027-01-04T06:00:00Z"), entries), entries);
});

test("the cutoff follows Berlin daylight saving time", () => {
  const summer = { key: "later-essay", date: "2027-07-01" };
  assert.deepEqual(dueRelease(date("2027-07-01T09:59:00Z"), [first, summer]), [first]);
  assert.deepEqual(dueRelease(date("2027-07-01T10:00:00Z"), [first, summer]), [first, summer]);
});

test("no public endpoints are contacted before opening day", async () => {
  const result = await planPublication(date("2026-12-28T13:00:00Z"), () => assert.fail("public endpoint queried"));
  assert.deepEqual(result, { date: "", deploy: false, handoff: false });
});

function endpoints(release, handoff) {
  return async (url) => {
    const value = url.startsWith(plan.origin) ? release : handoff;
    return value ? Response.json(value) : new Response(null, { status: 404 });
  };
}

test("plans the opening deployment and retries the closing repost independently", async () => {
  const now = date("2027-01-01T11:07:00Z");
  const live = { origin: plan.origin, through: first.date, entries: [plan.entries[0]] };
  assert.deepEqual(await planPublication(now, endpoints(null, null)), { date: first.date, deploy: true, handoff: true });
  assert.deepEqual(await planPublication(now, endpoints(live, null)), { date: first.date, deploy: false, handoff: true });
  assert.deepEqual(await planPublication(now, endpoints(live, closingPost)), { date: first.date, deploy: false, handoff: false });
  assert.deepEqual(await planPublication(now, endpoints({ ...live, entries: [] }, closingPost)), {
    date: first.date, deploy: true, handoff: false,
  });
});

test("an older workflow run cannot replace a recognized newer deployment", async () => {
  const later = { origin: plan.origin, through: "2027-01-02", entries: plan.entries.slice(0, 2) };
  await assert.rejects(planPublication(date("2027-01-01T11:07:00Z"), endpoints(later, closingPost)), /ahead of the scheduled release/);
});
