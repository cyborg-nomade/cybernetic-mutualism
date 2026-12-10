// Record when Cloudflare starts a scheduled rehearsal invocation.
export default {
  fetch() {
    return new Response(null, { status: 404 });
  },

  scheduled(event) {
    const observed = Date.now();
    console.log(JSON.stringify({
      rehearsal: "antinomia-social-timing",
      cron: event.cron,
      scheduled_at: new Date(event.scheduledTime).toISOString(),
      observed_at: new Date(observed).toISOString(),
      delay_ms: observed - event.scheduledTime,
    }));
  },
};
