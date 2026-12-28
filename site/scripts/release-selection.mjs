import plan from "../release.json" with { type: "json" };

export function selectRelease(on = process.env.ANTINOMIA_RELEASE_DATE ?? plan.entries[0]?.date) {
  if (!plan.entries.some((entry) => entry.date === on)) {
    throw new Error(`No approved release on ${on ?? "the selected date"}.`);
  }
  return {
    origin: plan.origin,
    through: on,
    entries: plan.entries.filter((entry) => entry.date <= on),
  };
}
