# Cycle 5 editorial review and release

The January 1, 2027 cutover uses Europe/Berlin time. The opening release
contains the approved bilingual manifesto. The editorial queue can progress at
its own pace after the site launches.

## Review one essay locally

Run these commands from the essay checkout on `codex/cycle-5-bilingual-essays`.
Set `review_tool` to the script in the separate launch checkout.

```bash
cd ~/dev/cybernetic-mutualism
review_tool="$HOME/.codex/worktrees/cycle-5-launch/cybernetic-mutualism/scripts/review_essays.py"
python3 "$review_tool" list
python3 "$review_tool" open
```

`open` opens the next English and Brazilian Portuguese files in VS Code.
`next` prints their paths without opening an editor. Save both files, then
clear that pair by using the slug shown by `next`. The first pair is
`what-progress-leaves-behind`.

```bash
python3 "$review_tool" clear what-progress-leaves-behind
python3 "$review_tool" open
```

Clearance makes a local Git commit whose two file blobs record the exact
versions you reviewed. Editing either file puts the pair back into review.
The next pair is the first with an absent or stale clearance. The queue opens
with the thirteen manifesto expansions, then follows the recorded archive and
intake order. A clearance authorizes the reviewed texts for a later release.
Add the cleared revision to a release PR with its publication date.

## Package the release

The [release manifest](../site/release.json) lists the bilingual entries for
scheduled publication. Each entry supplies the approved Git commit, both blob IDs,
and its publication date. Builds read that revision from Git, even when a
later edit exists in the checkout. The release requires an initial manifesto
and then a gap-free prefix of the [essay order](../site/src/essay-order.json).
Keep earlier released entries in the manifest. Import cleared essay pairs
from their clearance commits into the corresponding release PR, preserving
both blobs and the clearance commit subject. Assign a Berlin publication date in the release PR. The approved revision must be in the history of the
commit being built.

Run **Prepare blog release** from `main` after merging a release PR. The run
produces one cumulative artifact per publication date. Each artifact contains
the verified site and the release record with SHA-256 digests. The opening
artifact also contains the WordPress closing repost. A local
`npm run build:release` in the site directory uses the opening date by default.
Set `ANTINOMIA_RELEASE_DATE` to an approved date to build a later release.

| Date (Berlin) | New entry |
|---|---|
| January 1, 2027 | Bilingual manifesto |
| January 2, 2027 | What progress leaves behind |
| January 3, 2027 | Antinomies are dynamical systems |
| January 4, 2027 | The base has a topology |

## Automatic publication

**Publish scheduled blog releases** checks the release manifest on `main`
at 12:07 Berlin time, then hourly through 23:07. GitHub Actions can start a
run later than its scheduled minute. Each run selects the latest date due and
builds the cumulative release from the approved blobs. A newly merged entry
with a future date waits for that date. A missed run catches up on the next
successful check. Local clearance becomes eligible only after its dated
entry merges to `main`.

A release goes to the production branch of the Direct Upload Pages project
`antinomia-imediata`. The workflow compares the public release record before
uploading. After an upload, it verifies the record and all built assets on
the production hostname. The About, Research Programs, and LRx menu items
lead to the legacy pages until their replacements are reviewed.

The first verified release triggers **Close legacy WordPress**. The handoff
verifies the live bytes of both manifesto pages before publishing the
dedicated closing slug with Jetpack Social disabled. A later run can finish
the handoff if WordPress failed after the site went live. Retrying preserves
an already-public closing repost. Keep social delivery paused until it is
authorized under the [social cutover procedure](SOCIAL.md#production-queue-and-pause).

### One-time access setup

The `blog-production` GitHub environment allows deployments from `main`.
Store the Cloudflare account ID as environment variable `CLOUDFLARE_ACCOUNT_ID`
and a Cloudflare Pages Edit token for that account as environment secret
`CLOUDFLARE_API_TOKEN`. Use the GitHub workflow's **Check Cloudflare project
access without deploying or posting** option to verify the credential and
production project. The WordPress handoff uses the existing
`WORDPRESS_ACCESS_TOKEN` repository secret.

### Recovery

A failed run retries on the next scheduled check. To retry sooner, run
**Publish scheduled blog releases** from `main` with **Check Cloudflare
project access without deploying or posting** unchecked. The workflow still
honors the Berlin release cutoff.

To hold automatic publication during a rollback, disable **Publish scheduled
blog releases** first. Restore a verified Cloudflare deployment or use
the dated artifact from **Prepare blog release** with the
[Cloudflare Direct Upload procedure](https://developers.cloudflare.com/pages/get-started/direct-upload/).
Re-enable the workflow when the release manifest points to the intended
approved editions.
