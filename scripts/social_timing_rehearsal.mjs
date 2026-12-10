// Measure an isolated cron and dispatch one selected synthetic rehearsal slot.
const WORKFLOW =
  "https://api.github.com/repos/cyborg-nomade/cybernetic-mutualism" +
  "/actions/workflows/social-schedule-rehearsal.yml/dispatches";
const CRON = "*/2 * * * *";
const INTERVAL_MS = 120_000;

function armedSlot(event, started, value) {
  if (event.cron !== CRON || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:00Z$/.test(value ?? "")) {
    return null;
  }
  const slot = Date.parse(value);
  const cutoff = slot + INTERVAL_MS;
  if (slot % INTERVAL_MS !== 0 || event.scheduledTime < slot || started < slot) {
    return null;
  }
  return event.scheduledTime < cutoff && started < cutoff ? slot : null;
}

async function dispatch(token, slot, started) {
  let response;
  try {
    response = await fetch(WORKFLOW, {
      method: "POST",
      redirect: "manual",
      signal: AbortSignal.timeout(10_000),
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
        "User-Agent": "antinomia-social-timing-rehearsal",
        "X-GitHub-Api-Version": "2026-03-10",
      },
      body: JSON.stringify({
        ref: "main",
        inputs: {
          scheduled_for: new Date(slot).toISOString(),
          timer_started_at: new Date(started).toISOString(),
        },
      }),
    });
  } catch {
    throw new Error("GitHub dry-run dispatch could not be confirmed");
  }
  if (response.status !== 200) {
    throw new Error(`GitHub dry-run dispatch returned HTTP ${response.status}`);
  }
  const body = await response.json().catch(() => null);
  const run = body?.workflow_run_id;
  if (!Number.isSafeInteger(run) || run <= 0) {
    throw new Error("GitHub dry-run dispatch did not return a workflow run ID");
  }
  return run;
}

export default {
  fetch() {
    return new Response(null, { status: 404 });
  },

  async scheduled(event, env = {}) {
    const observed = Date.now();
    console.log(JSON.stringify({
      rehearsal: "antinomia-social-timing",
      cron: event.cron,
      scheduled_at: new Date(event.scheduledTime).toISOString(),
      observed_at: new Date(observed).toISOString(),
      delay_ms: observed - event.scheduledTime,
    }));

    const token = env.REHEARSAL_DISPATCH_TOKEN?.trim();
    const slot = armedSlot(event, observed, env.REHEARSAL_SLOT_UTC);
    if (!token || slot === null) return;
    event.noRetry();
    const run = await dispatch(token, slot, observed);
    console.log(JSON.stringify({
      rehearsal: "antinomia-social-handoff",
      workflow_run_id: run,
      scheduled_for: new Date(slot).toISOString(),
      timer_started_at: new Date(observed).toISOString(),
      dispatch_accepted_at: new Date(Date.now()).toISOString(),
    }));
  },
};
