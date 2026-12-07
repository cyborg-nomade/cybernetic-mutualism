# Cycle 5 Inventory and Bilingual Preview

This is the first implementation item in the [approved Cycle 5 plan](fifth-cycle-plan.md).
The launch target is January 1, 2027, subject to readiness. The inventory is
a December 7 baseline to refresh at cutover. The preview is a static build for
editorial review.

## Inventory and URL Map

The [snapshot and proposed locale paths](../data/cycle-5/wordpress-inventory-2026-12-07.json)
record the ten public posts from the August 30 manifesto through December 7,
three scheduled essays to reconcile, and three legacy fixed pages. The [public
WordPress posts endpoint](https://public-api.wordpress.com/wp/v2/sites/109675820/posts?after=2026-08-29T00%3A00%3A00&per_page=100&orderby=date&order=asc)
reported ten results on one page. The manifesto is WordPress post `4279`.
The proposed locale paths are independent of the final domain.

Match each public WordPress slug to its repository Markdown, then compare the
normalized visible text of WordPress's rendered body with the output of the
existing Markdown publisher. The nine essays after the manifesto matched their
recorded source blobs. The WordPress manifesto matched the earlier revision
at [386c786](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/386c78694a130164c5146d88b08a213c93d92612/MANIFESTO.md).
The repository [manifesto](../../MANIFESTO.md) includes the approved September 1
revision to point 2. Carry that reviewed text forward to the new site and the
final WordPress repost. Preserve the August 30 WordPress entry as it appeared.

The public sample had no featured media or embedded images, video, audio, or
frames in the ten posts and three fixed pages. Six links in three republished
essays point to four WordPress posts that will move. Rewrite those links to
their equivalent locale paths. Two links in *After Dark Mutualism* point to
pre-manifesto posts and stay on WordPress. Refresh the link and media checks for
the scheduled essays and the final translations.

## Preview and Cutover Checks

The [Astro preview](../../site/README.md) includes the paired manifesto excerpts,
the thirteen-point outline, a linked point 1 excerpt, and a sample About page.
It uses localized routes and one language switch per page. Review the
typography, terminology, and proposed URLs before extending the samples.

The preview was checked in Chromium at 320, 390, 768, and 1,440 pixels.
All six sample pages opened, switched to their equivalent language page,
and fit their viewport widths. The entry page's skip link and visible
keyboard focus worked, and both manifesto excerpts linked to their point 1
companion. After comparing two treatments, the owner chose the terminal
layout with a lowercase site name and the original WordPress phi by
itself. The archive classifications remain provisional. Confirm the
full media inventory and final build size before choosing the production
host.

At cutover, refresh the inventory and reconcile any still-scheduled posts with
their approved release times. Export the later WordPress posts for recovery and
record the source revisions and localized URLs. Verify the new blog's manifesto
and republished essays in both languages in the planned order. Publish the
approved final WordPress repost as a fresh entry with the new manifesto link
and automatic social sharing disabled. Unpublish the later WordPress copies only
after their replacements work. Verify the fresh post is last on WordPress and
that the original August 30 post and earlier archive remain readable.

## Conclusions and Next Steps

The public snapshot provides the first URL and revision map, and the preview
demonstrates how the two editions can share a reading path. The WordPress
manifesto's earlier wording makes the reviewed repository revision the source
for both copies at relaunch. The editorial order, release gate, and research
handoff remain as specified in the Cycle 5 plan. The next check is to audit the
thirteen primary expansions against the manifesto and confirm the wording and
links for the first bilingual editorial batch.
