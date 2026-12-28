import assert from "node:assert/strict";
import plan from "../release.json" with { type: "json" };

const projectName = "antinomia-imediata";
const { CLOUDFLARE_ACCOUNT_ID: account, CLOUDFLARE_API_TOKEN: token } = process.env;
assert.match(account ?? "", /^[0-9a-f]{32}$/, "Set the Cloudflare account ID in blog-production.");
assert.ok(token, "Set the Cloudflare Pages token in blog-production.");
assert.equal(plan.origin, `https://${projectName}.pages.dev`);

const response = await fetch(`https://api.cloudflare.com/client/v4/accounts/${account}/pages/projects/${projectName}`, {
  headers: { Authorization: `Bearer ${token}` },
  signal: AbortSignal.timeout(30_000),
  redirect: "error",
});
assert.ok(response.ok, `Cloudflare Pages project lookup returned HTTP ${response.status}.`);
const { success, result } = await response.json();
assert.ok(success, "Cloudflare Pages project lookup failed.");
assert.equal(result.name, projectName);
assert.equal(result.subdomain, new URL(plan.origin).hostname);
assert.ok(typeof result.production_branch === "string" && result.production_branch.trim() === result.production_branch
  && result.production_branch.length > 0 && !/[\r\n]/.test(result.production_branch), "Missing or invalid production branch.");
console.log(result.production_branch);
