# social distribution runbook

## Cycle 5 dry run

Run `uv run --locked pytest tests/test_social_rehearsal.py` to rehearse the
release trigger and archive queue with sample events. An eligible event
comes from the production release verifier after both localized pages are
available. Its proposed deliveries use the Portuguese URL on Facebook and
Threads and the English URL on X. Preview deployments, translations,
corrections, and the final WordPress repost produce no deliveries. The
same post generates one opening-series entry per destination.

The tests cover the proposed Tuesday and Thursday replay slots at local
noon, missed runs, and uncertain responses. An uncertain delivery holds
later entries for that destination until it is reconciled. The current
rehearsal writes sample delivery records to a temporary SQLite file, opens
it again, and checks what is due. Production storage, account authorization,
and a live runner remain pending.

The **Social schedule rehearsal** workflow runs the sample queue on pull
requests that change the rehearsal. After merge it also accepts manual
runs and is scheduled on Tuesdays and Thursdays at 12:07 Berlin time and
12:11 São Paulo time. The offsets from noon give the Actions runner time
to start outside the busiest part of the hour. The report records the
trigger cron and the runner's actual clock in both zones separately from
the sample queue time. Run the same command locally with
`uv run --locked python -m scripts.run_social_rehearsal`. An optional
`--as-of 2027-01-08T12:15:00+01:00` simulates a missed run.

Compare the first scheduled runs with the intended local clocks. Check
the workflow's state if a run is missing. GitHub may delay or drop runs
under load and may disable schedules in public repositories after 60 days
without repository activity. Use the manual run to recover the rehearsal.
[GitHub Actions scheduling](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

### Delivery records

Enqueue verified releases in approved reading order. SQLite retains their
source revision, localized URL, purpose, due time, and delivery outcome.
The pair of post and destination identifies one queue entry. Replaying the
same input preserves the recorded outcome. Changes to an existing entry
require a separate rescheduling procedure.

A worker reserves at most one due entry per destination in a transaction
before making any request. The reservation is already marked uncertain, so
a crash or timeout holds that destination. Other destinations can continue.
Record a confirmed platform post ID against the reservation. To retry,
first confirm that the previous attempt has finished and did not publish
anything. Then return that attempt to the queue. An old reservation cannot
change the result of a later attempt.

Local workers must share a persistent SQLite file. The temporary file in
the GitHub rehearsal is discarded after the run. Use the local tests to
rehearse overlapping workers and reopening the database:
`uv run --locked pytest tests/test_social_delivery_ledger.py`.

### Shared storage for the scheduled runner

Cloudflare D1 is the proposed shared store for the delivery records. It
keeps state across GitHub-hosted jobs, fits the current SQLite schema, and
has a free allowance well above the expected queue size. GitHub artifacts
can retain reports, but each upload is a separate snapshot. A persistent
file on a self-hosted runner would require keeping that runner available
and managing its backups. [Cloudflare D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/)

The D1 adapter uses the same SQL as the local ledger. One conditional SQL
statement claims the next eligible entry per destination. A timeout after
commit may leave a claim uncertain, so the adapter raises an error and
the next worker sees the held entries. It also checks that a submitted
batch preserved the existing entries and their approved revisions. Keep
the first hosted rehearsal on the primary database instance with sample
data. [Cloudflare D1 transaction behavior](https://developers.cloudflare.com/d1/sql-api/sql-statements/#transactions)

The December 7, 2026 console rehearsal used `antinomia-social-rehearsal`
and the merged queue SQL with six synthetic records. D1 kept the rows
after the console was reopened, rejected a conflicting append as a unit,
and returned zero rows on a duplicate claim. After a confirmed Facebook
result, only Facebook advanced. Reconciling the Threads attempt gave it
a new attempt ID, and the previous ID could not confirm the retry. The
database retained one sent, three uncertain, and two pending records.
The local API simulation also covers a response lost after commit.

The manual **Hosted D1 storage check** workflow verifies those six records
through the authenticated API from GitHub Actions. Configure the GitHub
environment `d1-rehearsal` for `main` with `D1_ACCOUNT_ID` and
`D1_DATABASE_ID` as environment variables and `D1_READ_TOKEN` as an
environment secret. The token needs D1 Read access for the Cloudflare
account holding the rehearsal database. The job reports the expected
counts and verifies that the recorded reading order and confirmation
match. The [first completed hosted check](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47900768780)
verified all six records through the authenticated API on December 7, 2026.
[D1 API permissions](https://developers.cloudflare.com/api/resources/d1/subresources/database/methods/query/) ·
[GitHub environment settings](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)

Keep the manual X procedure for public posts until API spending is approved.
X bills API writes per request and lists a separate rate for posts with a URL.
[X API pricing](https://docs.x.com/x-api/getting-started/pricing)

### Facebook and Threads account verification

Use the **Social account verification** workflow on `main` to read each
token's identity. Configure the GitHub environment `social-rehearsal`
with `FACEBOOK_PAGE_ID` and `THREADS_USER_ID` as variables and
`FACEBOOK_PAGE_TOKEN` and `THREADS_ACCESS_TOKEN` as environment secrets.
Run the manual check for each destination. It requires the returned ID
to match the configured Page or Threads profile.

Confirm posting permissions in Meta's access token debugger separately.
For Facebook, the Page token needs `pages_manage_posts`,
`pages_read_engagement`, and `pages_show_list`, and the account needs the
Page's content task. For Threads, grant `threads_basic` and
`threads_content_publish`. Use the intended Page and Threads profile
when authorizing the app. [Facebook Page publishing](https://developers.facebook.com/docs/graph-api/reference/page/feed/#publish) ·
[Meta Threads API](https://www.postman.com/meta/threads/documentation/dht3nzz/threads-api)

The posting adapters verify the account before sending an approved
Portuguese caption and launch-site URL. Facebook returns the new Page post
ID. Threads creates a text container and returns the post ID after
publication. The live identity checks passed for the
[Facebook Page](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48523749195)
and the [Threads profile](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48525085295).
These GitHub runs test account reads. Verify the granted publishing scopes
and credential expiry for cutover.

### Verify and queue a release

Save the exact approved source commit and the production build's
`revision.json`. Use the artifact from that build as the digest source.
The ordered post list is a JSON array with `post_id`, `kind`, `not_before`
(ISO 8601 with an offset), and `urls` (`en` and `pt-br`) for each post.
Use `announcement` for a new post, `replay` for an archive slot, and
`none` for a release with no separate announcement. The verifier checks
only posts whose release time has arrived. It reads both canonical public
pages, requires matching file sizes and SHA-256 digests, and checks their
languages, indexing directives, and alternate links. A failed page check
stops the batch.

```sh
uv run --locked python -m scripts.verify_social_release \
  --revision "$APPROVED_REVISION" --posts releases.json --build revision.json \
  > verified-queue.json
```

Keep the successful `verified-queue.json` with the release record. Reuse
that file when retrying an append so the saved due times stay stable. With
`D1_ACCOUNT_ID`, `D1_DATABASE_ID`, and `D1_API_TOKEN` set for the selected
queue, use `python -m scripts.manage_social_queue initialize` once, then
`python -m scripts.manage_social_queue append verified-queue.json`. Use
`python -m scripts.manage_social_queue list` to inspect the results. Use
the designated production queue only after the cutover decision.

### Production queue and pause

Cloudflare D1 `antinomia-social-production` is separate from the sample
database. The production database was initialized with the reviewed
`deliveries` schema on December 10, 2026. A query in the D1 console
returned zero rows. The account used two of its ten Workers Free
database slots. [Cloudflare D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/)

The GitHub environment `social-production` permits runs from `main`
only. Its database identifiers are configured. Add an account-scoped
Cloudflare D1 Write token as the environment secret `D1_API_TOKEN`. Set
`FACEBOOK_PAGE_ID` and `THREADS_USER_ID` as environment variables and
`FACEBOOK_PAGE_TOKEN` and `THREADS_ACCESS_TOKEN` as environment secrets.
Verify the Meta publishing scopes in the provider and run **Publish verified
social announcements** from `main` to check the queue and both identities
without writing any posts. Set `SOCIAL_DELIVERY_ENABLED=true` when the
credentials and automatic cutover are authorized.

### Scheduled announcements

After the scheduled website workflow deploys or finds the due release live,
it calls **Publish verified social announcements**, including during later
retry windows. The production runner checks both public editions against the
build's URLs and digests before appending the captioned entries to D1. The
opening date is January 1, 2027, at noon Berlin time, with the first website
check at 12:07. Announcements run only after the respective site release is
verified. The D1 record keeps its source revision and due time on retries.

The [reviewed caption list](../site/social-announcements.json) starts with
the manifesto and the three opening essays. Add a caption when approving a
later dated release that should receive an announcement. Facebook and Threads
send independently using the Portuguese edition. X keeps its English URL
in the manual queue. Archive replay still uses the separate verified import
procedure and requires dated replay entries.

### Check and run a due delivery

Keep the reviewed caption file with the release record. It uses the
verified queue rows plus a `caption` on each approved row. With the D1
settings above, `python -m scripts.run_due_social facebook --captions captions.json`
reports what the Facebook runner would do. Use `threads` for the other
destination. A dry run only needs D1 Read access. A live call also needs
D1 Write access, the platform account settings above, `--send`, and
`SOCIAL_DELIVERY_ENABLED=true`.

Use `--max-delay-minutes` to apply the approved posting window. An
overdue result leaves the entry pending for review. The first
[Berlin](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48174965895)
and [São Paulo](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48203282542)
rehearsals both succeeded but started more than ten hours after the
intended slots. A [manual missed-run rehearsal](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48530700941)
on December 10 started four seconds after dispatch and passed. Check
timing before selecting the production trigger.

If the run reports `unconfirmed` or `blocked`, check the queue and the
platform's post history. Use `manage_social_queue confirm DESTINATION
POST_ID ATTEMPT_ID PLATFORM_POST_ID` once the post is confirmed. Use
`manage_social_queue requeue DESTINATION POST_ID ATTEMPT_ID` only after
confirming the attempt finished without a post. Wiring the timed
production runner to the initialized queue is part of cutover setup.

### Cloudflare timer rehearsal

The [timing Worker](../scripts/social_timing_rehearsal.mjs) records the UTC
time in the cron event, the actual handler start, and the difference in
milliseconds. Its `workers.dev` and preview URLs are disabled. The timer
measurement uses no bindings or credentials. A local event in Cloudflare's
Wrangler emulator returned `ok` and produced the expected timing record.
In the Worker dashboard, temporarily
add `*/2 * * * *` under **Settings → Trigger events**, then click the
settings page's **Save** and reload to verify the trigger is present.
Under **Observability → Events**, compare unique scheduled times with the
corresponding handler starts. Remove the temporary trigger, save again,
and reload to verify its removal.
Cloudflare runs cron expressions in UTC and configuration changes can
take up to 15 minutes to propagate.
[Cloudflare Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/)

On December 10, 2026, deployed Worker version `05c67be7` recorded eight
consecutive hosted starts for the two-minute slots from 11:00 through
11:14 UTC. The handler began 33.907–34.294 seconds after the nominal
minute boundary. The event's own `scheduledTime` was 33 seconds after
each boundary. The handler started 907–1,294 milliseconds after that
timestamp. The first logs became visible roughly 30 minutes after Worker
creation. The temporary trigger was removed after the samples and the
settings still showed no triggers after reload. These measurements cover
Cloudflare timer execution. The end-to-end rehearsal must also measure
the handoff from the timer to the delivery runner before production use.

### Rehearse the handoff to GitHub Actions

The timing Worker sends `workflow_dispatch` to the **Social schedule
rehearsal** workflow on `main`. The runner reads a synthetic SQLite queue,
reports what the Facebook and Threads delivery code would do, and
verifies that both dry runs leave the sample records intact. It reports
the nominal UTC schedule, the timer's actual start, and the runner's
own clock separately from the sample release dates.

1. Review and merge both ends of the handoff. Keep the Worker web routes
   disabled and `SOCIAL_DELIVERY_ENABLED` set to `false` in `social-production`.
2. With the owner's approval, generate a fine-grained GitHub token for
   `cyborg-nomade/cybernetic-mutualism` only, with **Actions: Read and write**
   and the shortest available expiry. GitHub grants this permission for
   the whole selected repository. Save the token directly as the
   Cloudflare Worker secret `REHEARSAL_DISPATCH_TOKEN`.
3. Set `REHEARSAL_SLOT_UTC` to one future even UTC minute, in the form
   `YYYY-MM-DDTHH:mm:00Z`. Allow time for propagation. Add `*/2 * * * *`, save,
   and reload to check the settings. The Worker attempts a dispatch only
   when both it and the cron event are within that selected two-minute
   slot. An ambiguous response requires checking GitHub before choosing
   another slot.
4. Open the run ID logged by the Worker. Verify the run used `main`,
   completed successfully, and recorded a ready Facebook sample and a
   blocked Threads sample. Record the elapsed time from the nominal slot
   to GitHub's runner and the dispatch response time.
5. Remove the cron and the slot setting, save the changes, and verify
   their removal. Revoke the temporary token after the rehearsal.

[GitHub workflow dispatch permissions](https://docs.github.com/en/rest/actions/workflows?apiVersion=2026-03-10#create-a-workflow-dispatch-event) ·
[Cloudflare Worker secrets](https://developers.cloudflare.com/workers/configuration/secrets/)

On December 10, 2026, the 16:14 UTC slot reached the Worker at
16:14:45.410 UTC. The runtime compatibility date was December 10 and
the requested `error` redirect mode required an opt-in. The request
failed before dispatch and GitHub showed no run for the slot. The relay
now uses `manual` redirect handling and treats any response other than
HTTP 200 as a failed dispatch. This keeps the token from following a
redirect without depending on the opt-in flag.
[Cloudflare redirect compatibility](https://developers.cloudflare.com/workers/configuration/compatibility-flags/#reject-redirects-in-fetch)

The 16:24 UTC retry succeeded. Cloudflare started at 16:24:45.414 UTC
and logged GitHub's run ID at 16:24:47.121 UTC. The GitHub job started at
16:24:54 UTC. The delivery decision ran at 16:25:04.327 UTC, 64.3 seconds
after the slot. The runner reported a ready Facebook sample and a
blocked Threads sample, checked the SQLite queue was unchanged, and
completed successfully on the approved `main` revision. The temporary
cron and slot were removed and their absence verified after reloading
the Worker settings. [Verified GitHub run](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/48592396633)

## WordPress-era procedure

| Destination | Procedure | Cost |
| --- | --- | --- |
| Facebook Page | Jetpack Social, requested by the repository publisher | Included |
| X | Share the published post manually in the browser | Free |

WordPress.com supports automatic sharing to a Facebook Page but does not
currently support automatic posting to X. The project will not use a paid IFTTT
subscription merely to bridge that gap.

Official references:

- [WordPress.com automatic social posting](https://wordpress.com/support/post-automatically-to-social-media/)
- [Jetpack mobile social setup](https://apps.wordpress.com/support/mobile/posts-and-pages/share-posts-and-products-to-social-media/)
- [Jetpack Social troubleshooting](https://jetpack.com/support/jetpack-social/troubleshooting-jetpack-social/)
- [WordPress.com post API and its `publicize` control](https://developer.wordpress.com/docs/api/1/post/sites/%24site/posts/new/)

## Facebook: connection and repository publications

The Facebook Page is already connected. The manifesto nevertheless failed to
appear because the first version of the repository publisher used the Core-style
WordPress endpoint without explicitly requesting Jetpack Social distribution.
The publisher now uses WordPress.com's documented `publicize` control.

It requests Facebook sharing only when:

- a new post is created directly with status `publish`; or
- a repository-created draft is changed to `publish` for the first time.

Edits to an already-published post explicitly suppress social sharing, avoiding
duplicate Facebook posts. The manifesto should not be used to retest this
because it has already been published and shared manually; use the next new post.

On a phone, confirm the connection once in the Jetpack app:

1. Open **My Site → More → Social** for **Antinomia Imediata**.
2. Expand the Facebook connection and confirm that it names the intended Page.
3. If the option is available, enable **Mark the connection as shared**. This is
   important when an API or a WordPress user other than the connection owner
   performs the publication.
4. If the next new post still fails, disconnect and reconnect Facebook there,
   approve Page-posting permissions again, and test with a genuinely new post.

## X manual browser procedure

1. Open X in a browser and verify the intended account in the post
   composer. Use **Save** to keep a draft if rehearsing before cutover.
2. After the English edition is live, paste the approved English
   introduction and canonical English URL into the composer.
3. Review the content and link preview. At the approved release time,
   run `python -m scripts.manage_social_queue reserve-x POST_ID` on the
   shared queue. It returns an attempt ID and the English URL.
4. Publish using that URL, then record the post's numeric ID with
   `python -m scripts.manage_social_queue confirm x POST_ID ATTEMPT_ID PLATFORM_POST_ID`.
   Check the profile before retrying an uncertain result.
   [X desktop posting and drafts](https://help.x.com/en/using-x/how-to-post)

A useful default composition is:

```text
[One sentence stating the post's central claim or question.]

[Post title]
[Canonical URL]
```

This manual step is intentionally part of the editorial pass: it allows the X
message to fit the argument and avoids maintaining a brittle paid integration.
If WordPress.com restores native X support later, the procedure can be revisited.

## verification for the next new post

1. Run the repository workflow with `draft` first and review the rendered post.
2. Run it once with `publish`.
3. Confirm the post on the Facebook Page and inspect its link preview.
4. Share the post to X manually.
5. If Facebook is absent, record the WordPress post URL and publication time,
   then check the shared-connection setting before reconnecting Facebook.

Do not test by repeatedly reverting the same WordPress post to draft and
republishing it. Jetpack Social deliberately avoids auto-sharing republished
posts, and the repository publisher also suppresses sharing for an existing
published post.
