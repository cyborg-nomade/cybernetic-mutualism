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
Publication and release dates are managed at cutover.

## Package the release

The [release manifest](../site/release.json) lists the bilingual entries for
the next upload. Each entry supplies the approved Git commit, both blob IDs,
and its publication date. Builds read that revision from Git, even when a
later edit exists in the checkout. The release requires an initial manifesto
and then a gap-free prefix of the [essay order](../site/src/essay-order.json).
Keep earlier released entries in the manifest. Import cleared essay pairs
from their clearance commits into the corresponding release PR, preserving
both blobs and the clearance commit subject. Assign a release date when
preparing that upload. The approved revision must be in the history of the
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

## January 1 cutover

1. Select the successful **Prepare blog release** run for the approved
   manifest and keep its release record. Confirm the Berlin date and cutover
   time before uploading. Choose the January 1 artifact for the manifesto.
   The About, Research Programs, and LRx menu items lead to their legacy pages
   until their replacements are reviewed.
2. Upload the artifact's `site` directory to the reserved
   `antinomia-imediata` Cloudflare Pages project as its production deployment.
   Verify the root, `/en/manifesto/`, `/pt-br/manifesto/`, their language links,
   and `/en/feed.xml` and `/pt-br/feed.xml` on the production hostname. Record
   the deployment URL and actual publication time. Use the
   [Cloudflare Direct Upload procedure](https://developers.cloudflare.com/pages/get-started/direct-upload/).
3. After the new URLs work, use the generated `wordpress-closing-manifesto.md`
   to publish the final WordPress entry. It has a dedicated slug and points
   to both new editions. Dry-run it first and confirm that the slug is
   `cybernetic-mutualism-manifesto-relaunch` and `publicize` is false.
   After authorization, run the second command with the WordPress credential
   for the legacy site. Check that the original August 30 URL is still public
   and that the closing repost is the latest public WordPress entry.

   ```bash
   uv run --locked python scripts/publish_wordpress.py wordpress-closing-manifesto.md --status publish --no-publicize --dry-run
   uv run --locked python scripts/publish_wordpress.py wordpress-closing-manifesto.md --status publish --no-publicize
   ```

4. Keep social delivery paused until the production accounts and trigger are
   authorized and the live manifesto URLs have been verified. Use the
   verified deployment to prepare the manifesto announcements under the
   [social cutover procedure](SOCIAL.md#production-queue-and-pause).

If a production check fails, hold the closing repost and social delivery.
Upload the corrected artifact or restore the previously verified production
deployment where one exists. Keep the failed deployment and its build record
for diagnosis.

For each later release, select that day's artifact and verify its
`release-record.json` before uploading its `site` directory. Check both new
essay URLs, their language links, both feeds, and the previously released
entries. Prepare the next upload when the next bilingual pair is cleared
and recorded in a release PR.
