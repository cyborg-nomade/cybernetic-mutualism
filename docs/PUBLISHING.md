# publishing to antinomia imediata

## Cycle 5 publication pause

WordPress publication is on hold until the relaunch. The GitHub workflow
**Publish to WordPress** was disabled on December 7, 2026. A merged essay
belongs in the new site's release queue at its approved revision. The
manual procedure below applies to publication explicitly authorized by
the owner, including the final WordPress manifesto repost at cutover.
See the [Cycle 5 release runbook](RELEASE.md) for individual essay clearance,
the manifesto-only launch candidate, and the closing WordPress repost.

On December 7, 2026, the eleven public essays after the original manifesto
were made private. WordPress posts 4318 and 4321 were returned to drafts,
canceling their December 8 and 9 releases, both scheduled for noon Berlin
time. Keep their approved revisions and sequence for the new site's queue.
The original manifesto remains the newest public post on WordPress until
the cutover repost.

## outcome

Markdown in this repository is the source of truth. A local command or a manual
GitHub Actions run converts one document to HTML and creates or updates a post on
[Antinomia Imediata](https://antinomiaimediata.wordpress.com/).

Before the Cycle 5 pause, an essay PR approved and merged by the repository
owner published its reviewed essay files. Local publication and manual
GitHub runs default to a WordPress draft, and the manual workflow defaults
to a dry run.

## architecture

1. A publishable Markdown file carries TOML front matter.
2. `scripts/publish_wordpress.py` validates the metadata and renders Markdown to
   HTML, omitting a leading level-one heading because WordPress supplies the
   post title.
3. The publisher queries WordPress by slug.
   When the single-post lookup misses, it searches the authenticated post
   list for an exact slug, including drafts and scheduled posts.
4. It creates the post when the slug is new or updates the matching post when it
   already exists.
5. On the first transition to `publish`, it explicitly asks Jetpack Social to
   share the post; later edits suppress another share.
6. WordPress remains the public presentation layer; Git history remains the
   editorial record.

The integration uses the WordPress.com REST endpoint that exposes Jetpack
Social's `publicize` control:

```text
https://public-api.wordpress.com/rest/v1.1/sites/109675820/posts
```

The numeric site ID is public and stable. The access token is secret.

## one-time WordPress authentication

WordPress.com requires an OAuth2 bearer token for authenticated calls to
`public-api.wordpress.com`. This repository uses the production authorization
code flow:

1. Register a WordPress.com application with the repository URL as its website
   and exact redirect URI.
2. Open the WordPress.com authorization endpoint with a random `state` value,
   this site's hostname in `blog`, and the `global` scope.
3. Approve the application while logged into the publishing account.
4. Exchange the returned one-time code, client ID, and client secret at
   `https://public-api.wordpress.com/oauth2/token`.
5. Verify that the resulting bearer token can query editable posts for site ID
   `109675820`.
6. Send the token directly to GitHub as the Actions secret
   `WORDPRESS_ACCESS_TOKEN` without printing or committing it.

The configured token has the `global` scope and can act on other blogs belonging
to the same WordPress.com account. Publication routing is narrower: this
workflow is pinned to site ID `109675820`, and another repository must
deliberately configure its own target site ID.

Follow the official documentation rather than committing any credential:

- <https://developer.wordpress.com/docs/api/getting-started/>
- <https://developer.wordpress.com/docs/api/oauth2/>

The repository does not need the WordPress username, account password, client
ID, or client secret after the bearer token has been obtained. An application
password is not used by this flow.

## configure GitHub Actions

In the GitHub repository:

1. Open **Settings → Secrets and variables → Actions**.
2. Create a repository secret named `WORDPRESS_ACCESS_TOKEN`.
3. Paste the WordPress.com OAuth2 access token.

The site ID is already configured in the workflow and is not sensitive.

## local setup

```bash
uv sync --locked
```

Validate and preview the WordPress payload without credentials:

```bash
uv run --locked python scripts/publish_wordpress.py MANIFESTO.md --dry-run
```

Create or update a WordPress draft:

```bash
export WORDPRESS_ACCESS_TOKEN="..."
uv run --locked python scripts/publish_wordpress.py MANIFESTO.md
```

Publish immediately only after reviewing the draft or dry-run output:

```bash
uv run --locked python scripts/publish_wordpress.py MANIFESTO.md --status publish
```

The `WORDPRESS_SITE_ID` environment variable can override the configured site
ID if this tool is later reused for another site.

## publish an approved essay

Review the rendered draft and its sources in the essay PR. Owner approval
authorizes publication of the reviewed revision. Merge that revision into
`main` and confirm the **Publish to WordPress** run and the resulting post URL.
The merge-triggered workflow selects eligible Markdown essay files changed by
that PR under `posts/`. It verifies that each matches the PR's file content
and the current file on `main` before publishing. If a newer revision
superseded the approved file, verify and publish the newer approved revision.

Use the manual procedure to recover a failed run, publish an approved file
that was merged before automatic publication, or arrange a requested release
date. For an approved essay, supply the reviewed file's Git blob ID in
**reviewed_blob** to verify the exact content in the selected ref. Retrieve
the ID with `git rev-parse APPROVED_HEAD:posts/essay-slug.md` using the PR's
approved head SHA and path. For a requested schedule, run the manual workflow
on the approved source before merging. Automatic publication preserves an
existing WordPress schedule while updating the post to the approved content.
Use the WordPress confirmation and URL to verify the outcome.

## manual GitHub Actions procedure

1. Open **Actions → Publish to WordPress → Run workflow**.
2. Enter the repository-relative Markdown path.
3. Keep `draft` selected for an editorial preview.
4. Keep **Dry run** enabled for the first run.
5. Inspect the action log.
6. Run again with **Dry run** disabled to create the draft.
7. Review the draft in WordPress.
8. When the owner approves the essay, run with status `publish`, the reviewed
   file's blob ID, and **Dry run** disabled. To schedule, add **publish_at** in
   ISO 8601 with a UTC offset, for example `2026-12-03T12:00:00+01:00`. The
   workflow verifies WordPress returned the requested time and scheduled
   status. Record the scheduled time and confirm the public URL once it goes
   live.

Using a stable slug makes subsequent runs update the same post.
Facebook auto-sharing is requested only when a new post is published or an
existing draft is published for the first time. Updating an already-published
post does not create another social post.

## recovery and failure handling

- A failed API request does not modify the Markdown source.
- If rendering is wrong, fix the Markdown and rerun with the same slug.
- If the wrong status was selected, change it in WordPress or rerun with the
  intended status.
- If a token is exposed, revoke it in WordPress.com immediately and replace the
  GitHub secret.
- Do not change a published post's slug merely to revise its title; doing so
  creates a second post instead of updating the first.
