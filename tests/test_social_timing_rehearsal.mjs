import assert from "node:assert/strict";
import test from "node:test";
import worker from "../scripts/social_timing_rehearsal.mjs";

const SLOT = "2026-12-10T11:14:00Z";
const SLOT_TIME = Date.parse(SLOT);
const TOKEN = "synthetic-token";
const settings = { REHEARSAL_DISPATCH_TOKEN: TOKEN, REHEARSAL_SLOT_UTC: SLOT };

function cronEvent(context, overrides = {}) {
  return {
    cron: "*/2 * * * *",
    scheduledTime: SLOT_TIME + 33_000,
    noRetry: context.mock.fn(),
    ...overrides,
  };
}

test("dispatches only the pinned dry run and logs its run ID", async (context) => {
  const start = SLOT_TIME + 34_000;
  context.mock.method(Date, "now", () => start);
  const log = context.mock.method(console, "log", () => {});
  const request = context.mock.method(globalThis, "fetch", async () => Response.json({ workflow_run_id: 12345 }));
  const event = cronEvent(context);
  await worker.scheduled(event, settings);

  assert.equal(event.noRetry.mock.callCount(), 1);
  assert.equal(request.mock.callCount(), 1);
  const [url, options] = request.mock.calls[0].arguments;
  assert.match(url, /^https:\/\/api\.github\.com\/repos\/cyborg-nomade\/cybernetic-mutualism\/actions\/workflows\/social-schedule-rehearsal\.yml\/dispatches$/);
  assert.equal(options.redirect, "manual");
  assert.equal(options.headers.Authorization, `Bearer ${TOKEN}`);
  assert.deepEqual(JSON.parse(options.body), {
    ref: "main",
    inputs: {
      scheduled_for: "2026-12-10T11:14:00.000Z",
      timer_started_at: "2026-12-10T11:14:34.000Z",
    },
  });
  const report = JSON.parse(log.mock.calls[1].arguments[0]);
  assert.equal(report.workflow_run_id, 12345);
  assert.equal(report.rehearsal, "antinomia-social-handoff");
  assert.ok(log.mock.calls.every(({ arguments: [message] }) => !message.includes(TOKEN)));
});

test("incomplete, early, stale, and different slots cannot dispatch", async (context) => {
  let now = SLOT_TIME + 34_000;
  context.mock.method(Date, "now", () => now);
  context.mock.method(console, "log", () => {});
  const request = context.mock.method(globalThis, "fetch", () => assert.fail("unexpected GitHub request"));
  await worker.scheduled(cronEvent(context), { REHEARSAL_SLOT_UTC: SLOT });
  await worker.scheduled(cronEvent(context), { REHEARSAL_DISPATCH_TOKEN: TOKEN });
  await worker.scheduled(cronEvent(context), { ...settings, REHEARSAL_SLOT_UTC: "2026-12-10T11:13:00Z" });
  await worker.scheduled(cronEvent(context, { cron: "0 * * * *" }), settings);
  await worker.scheduled(cronEvent(context, { scheduledTime: SLOT_TIME - 1 }), settings);
  await worker.scheduled(cronEvent(context, { scheduledTime: SLOT_TIME + 120_000 }), settings);
  now = SLOT_TIME + 120_000;
  await worker.scheduled(cronEvent(context), settings);
  assert.equal(request.mock.callCount(), 0);
  assert.equal(worker.fetch().status, 404);
});

test("GitHub errors and ambiguous responses escape without retry or credentials", async (context) => {
  context.mock.method(Date, "now", () => SLOT_TIME + 34_000);
  context.mock.method(console, "log", () => {});
  const responses = [
    new Response(null, { status: 307, headers: { Location: "https://unrelated.example" } }),
    new Response(TOKEN, { status: 403 }), Response.json({}), new Error(TOKEN),
  ];
  const request = context.mock.method(globalThis, "fetch", async () => {
    const response = responses.shift();
    if (response instanceof Error) throw response;
    return response;
  });
  for (const message of [/HTTP 307/, /HTTP 403/, /workflow run ID/, /could not be confirmed/]) {
    const event = cronEvent(context);
    await assert.rejects(worker.scheduled(event, settings), (error) => {
      assert.match(error.message, message);
      return !error.message.includes(TOKEN);
    });
    assert.equal(event.noRetry.mock.callCount(), 1);
  }
  assert.equal(request.mock.callCount(), 4);
});
