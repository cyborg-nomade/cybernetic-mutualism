# Cycle 5 Plan — Antinomia Imediata Relaunch

Proposed on 2026-12-07. Cycle 5 makes the blog easier to enter, read, and
follow in English and Brazilian Portuguese. The manifesto and its companion
essays provide the first reading path. January 1, 2027 is the tentative
relaunch date. Confirm it once both editions and the handoff are ready.
The August 30, 2026 manifesto opens the new blog. At launch, a fresh
repost of the manifesto closes the WordPress blog and points readers to
the new site. The new blog carries the manifesto and subsequent essays.
WordPress keeps the earlier archive and the original dated manifesto.
The [Cycle 4 research handoff](fourth-cycle-synthesis.md#research-handoff)
carries forward to the following cycle.

## 1. Mutualism Intake

The [cycle-opening rule](../../docs/WORKFLOW.md) is in effect. The first
pass screened 45 conversations in the ChatGPT Mutualism project and
reviewed 16 related conversations in more depth. The plan records topics
and assignments. Conversation references stay in the coordinating chat.

| Intake topic | Cycle 5 assignment |
| --- | --- |
| Mutualism, normativity, and morality, with the social dominance paradox | Finish a standalone essay on the social functions of morality, how systemic norms form, and how groups justify domination. Use the distinction between productive conflict and moral justification in point 7. |
| Land, affirmation, and the development of productive forces | Finish a standalone essay on how collective victories can open future possibilities, the relation between forces and relations of production, and what examples such as China and Vietnam can establish. Feed points 7–9. |
| The intellectual approaches behind Cybernetic Mutualism | Finish a short essay locating the project among evolutionary and empirical accounts, structural and relational approaches, the dialectical tradition, subjectivity and phenomenology, and functionalism. Discuss thinkers and methods through specific connections. |
| Lenin, historical trajectories, and communication substrates | Use the discussion of phases and substrates, from oral communication through networked media, in points 4–6. |
| Proudhon and Deleuze, Luhmann and historical direction, and the original circuit sketches | Use as source leads for points 1–2, 4, and 8–9. Verify attributions before using them in public text. |
| Veblen, cliodynamics, institutional adaptation, and population, scale, and coordination | Carry forward as research leads or source material. Keep them distinct from registered research questions until the next research cycle. |

The gig economy, revolutionary strategy, temporal sovereignty, and
macroeconomic discussions already assigned to Cycle 4 supply links and
background for the new reading path. At the end of Cycle 5, record where
each selected topic landed and carry any distinct unresolved question
into the next intake.

## 2. Site, Hosting, and Archive

**Proposed architecture.** Prototype a static Astro site on the
Cloudflare Pages Free plan. Keep reviewed Markdown in Git and read the
existing TOML front matter through the content loader. GitHub Actions
builds and checks release artifacts, with isolated previews and an
explicit production deploy.
Cloudflare Pages Direct Upload allows deployment of the artifact already
validated in CI. Use `antinomia-imediata.pages.dev` or
`antinomiaimediata.pages.dev` if available. Confirm the label at setup and
check the Free plan's 20,000-file limit and 25 MiB per-file limit against
the built site and its media. A custom domain is optional and any
registration is a separate decision. GitHub Pages on a public repository
is the free fallback if Cloudflare account access, naming, or media
limits block the prototype. Check its 1 GB site limit and test whether
its default address with the GitHub owner and repository name meets the
naming goal.

[Astro internationalization](https://docs.astro.build/en/guides/internationalization/) ·
[Cloudflare Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) ·
[Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/) ·
[Cloudflare custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/) ·
[GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) ·
[GitHub Pages custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)

**Inventory before migration.** Use the August 30 manifesto as the
inclusive starting point. Reconcile the public sequence and approved
essays held for relaunch. Record the WordPress status of any in-scope
post that was withdrawn or scheduled. Match WordPress IDs and slugs to
reviewed repository revisions and to both new locale URLs. Account for
the media, links, bylines, and dates those posts and the new fixed pages
need. Resolve mismatches and missing media before launch.

[Current WordPress archive](https://antinomiaimediata.wordpress.com/) ·
[WordPress export guide](https://wordpress.com/support/export/) ·
[Cycle 4 publication record](../../ROADMAP.md#fourth-research-cycle--complete)

**WordPress handoff.** Publish a new, launch-dated copy of the approved
manifesto on WordPress with a prominent link to the new bilingual
manifesto. Make the repost the final WordPress entry. Keep the original
August 30 post and earlier essays accessible from the legacy archive
link on the new site. At cutover, verify the later essays and their
translations on the new site and unpublish any copies still public on
WordPress. Export essays before withdrawing them and retain the export
privately for recovery. Legacy subscriptions stay on WordPress.

**Two reading editions.** Record original publication dates separately
from the new site's release dates. Carry bylines, original editions,
citations, and historical context for the manifesto-era posts. Use
existing Brazilian Portuguese originals where available and provide an
English and Brazilian Portuguese edition of each in-scope post and new
fixed page. Review translations for terminology, links, quotations, and
accessibility. Point links between republished essays to their new
localized URLs. Links to cited pre-manifesto texts resolve to their
original WordPress pages.

**Reader access.** Provide a short Start Here numbered reading path, a
manifesto-era archive, locale-specific search and RSS, and a language
switch to the equivalent item. Test keyboard navigation, visible focus,
heading order, contrast, language metadata, screen-reader use, and mobile
readability against WCAG 2.2 AA. Use localized titles, descriptions, feeds,
and alternate-language links. Review the design in both languages.
[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## 3. Fixed Pages and Motto

| Page | Proposed treatment |
| --- | --- |
| Manifesto | Publish the first post in both languages and use the same text and stable numbered anchors for the manifesto landing page. Link every point to its primary expansion and add selected companion reading. Link here from the launch-dated WordPress repost. |
| Antinomia Imediata | Recast the short founding statement as the About page and entry point. Explain the name, what the blog does today, and where to start reading. |
| LRx | Keep the historical statement available with its date and context. Write a short account of the move from left reaction to Cybernetic Mutualism, including the shift to an explicitly socialist project, and link it to the old text and the manifesto. |
| Research Programs | Replace the active overview with a reader-facing map of questions, evidence, and research status from the current roadmap. Keep the older program descriptions accessible as historical material. |
| Motto | Review “experiments in a reaction from the left” against the blog's current purpose and its Portuguese rendering. Test “experiments in collective power and social change” and “experimentos em poder coletivo e transformação social” as candidates for owner review. |

[Manifesto source](../../MANIFESTO.md) ·
[Antinomia Imediata](https://antinomiaimediata.wordpress.com/antinomia-imediata/) ·
[LRx](https://antinomiaimediata.wordpress.com/lrx/) ·
[Research Programs](https://antinomiaimediata.wordpress.com/research-programs/) ·
[After Dark Mutualism](../../posts/after-dark-mutualism.md)

## 4. Manifesto Series and Editorial Order

Each point needs an approved primary essay or an explicitly approved
section of an existing essay that makes the point on its own. Check
coverage first. Where a text falls short, decide whether to extend it
or commission a dedicated expansion. Review both language editions.

| Point | Primary expansion or starting text |
| --- | --- |
| 1. Mutualism is a theory of progress | Start with [After Dark Mutualism](../../posts/after-dark-mutualism.md) and its account of Proudhon. Check that the designated expansion explains how mutual excitation and antagonism can produce directions of development. |
| 2. Antinomies do not end | Start with [Antinomies Are Dynamical Systems](../../posts/antinomies-are-dynamical-systems.md). |
| 3. Communication is material | Start with [The Base Has a Topology](../../posts/the-base-has-a-topology.md). |
| 4. Society is a recursive circuit | Explain the five domains, causal passage around the circuit, and feedback from political organization into communication. |
| 5. Substrates define spaces and phases trace paths | Develop the distinction between feasible organizational forms and the paths societies take through them. |
| 6. Centralization and decentralization produce one another | Explain the emergence of hubs and the means by which concentration can generate fresh decentralization. |
| 7. Conflict can be productive | Develop the mechanisms and conditions that turn conflict into durable capabilities, and the conditions that lead to harm or exhaustion. |
| 8. Marx is necessary and insufficient | Explain what communication adds to historical materialism, with [Marx Against the Philosophy of Misery](../../posts/marx-against-the-philosophy-of-misery.md) as companion reading. |
| 9. Direction without a destination | Explain historically conditioned direction and the political stakes of shaping possible futures, with [Temporal Sovereignty](../../posts/temporal-sovereignty.md) as companion reading. |
| 10. No free will is required | Explain how reflexivity, political action, and changing institutions operate in a causal account. |
| 11. Control without a controller | Explain distributed control, feedback, and accountability through concrete political and organizational examples. |
| 12. The theory must risk being wrong | Explain the claims and what would count against them, using the existing evidence program as a source. |
| 13. Invitation to correction | Explain how readers can challenge a claim and how the project records a correction and revises a theory. |

The new blog's publication sequence, pinned reading path, and social
replay open with the manifesto and points 1–13. Put existing and newly
written point essays in their assigned positions. Republish the remaining
manifesto-era essays in their original relative order, then release the
three new intake essays. Use the new release sequence for the new blog's
listing and feeds. Preserve original dates in the post records. The
research archive remains available through the navigation.

For the new essays, state the hypothesis and causal sequence plainly.
Keep numbers that bear on the argument and link the rest from relevant
phrases or notes. Put detailed tests in supporting material where
appropriate. If a finding changes the argument after publication, add
a dated correction that explains what changed.

## 5. Approved Releases and Social Distribution

**Release gate.** For each release or scheduled revision, record the
exact approved commit and content revision of each language edition,
public URLs, and publication time. Build the public site from its
release manifest, which selects the last published revision of other
posts and only the approved revisions due for release. Check both
rendered versions in preview and verify against the live deployment
before recording a release as published. Cover
scheduled releases, corrections, multi-post PRs, and a later merge
arriving before a scheduled release. Hold new WordPress publication
during the relaunch preparation. Record any previously scheduled essays
and queue them for the new site at their approved revisions. The
[WordPress publishing runbook](../../docs/PUBLISHING.md) applies to the
final manifesto repost and other explicitly approved handoff actions.
At cutover, reconcile the approved queue with the new site's schedule.
Verify the new manifesto and republished essays in both languages before
publishing the final WordPress repost and unpublishing the later copies.
Keep the last verified deployment and the WordPress export available for
rollback.

**New posts and archive replay.** Send confirmed public releases in
Portuguese to Facebook and Threads and in English to X. The replay starts
with the manifesto and covers previously published essays through the
agreed cutoff, using the new site's localized URLs. For each destination,
queue the opening series in reading order, with one replay entry for each
republished post and the first announcement for each new point essay.
Hold later point announcements until earlier slots are dispatched or
explicitly rescheduled. After the opening series, use the normal
new-release trigger and resume the rest of the replay. The WordPress
closing repost and the new-site republications are part of the same
relaunch sequence. Suppress Jetpack Social sharing on the final WordPress
post and schedule the manifesto once per destination from the new site.
Separate announcements for deployments, migrations, translation updates,
or corrections require review.

Write a custom trigger and a due-time runner with a durable record of
destination, content, locale, purpose, delivery state, and platform post
ID. Protect delivery against concurrent worker runs, persist successful
sends independently of other platforms, and reconcile uncertain responses
before retrying. Include dry-run, pause, recovery, and a missed-run check.
Prototype the scheduler in GitHub Actions and verify its timezone and
inactivity behavior. Proposed archive cadence is two slots per week,
Tuesday and Thursday, at noon São Paulo time on Facebook and Threads
and noon Berlin time on X, adjusted around new releases. Confirm platform
accounts, content and cadence with the owner before activation.

Verify Page access and publishing permission on Facebook, Threads account
authorization, and X posting entitlement and cost against the existing
[social tooling decisions](../../docs/SOCIAL.md). Obtain a separate
decision before committing to any paid platform access. Check manual
recovery and the effect on each channel if a platform is unavailable.

[Facebook Page feed API](https://developers.facebook.com/docs/graph-api/reference/page/feed/) ·
[Threads API](https://www.postman.com/meta/threads/documentation/dht3nzz/threads-api) ·
[X create-post API](https://docs.x.com/x-api/posts/create-post) ·
[X API pricing](https://docs.x.com/x-api/getting-started/pricing) ·
[GitHub Actions schedule behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## 6. Review Sequence and Completion

1. **Inventory and design preview.** The manifesto-era inventory, URL map,
   and bilingual layout were approved in [PR #39](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/39).
   Refresh the inventory when the WordPress hold and cutover status are known.
2. **Hosting and social triggers.** Verify the hosting account and site
   address, and put the reviewed prototype on a hosted preview. Demonstrate
   exact-revision builds and rollback. Validate account access for each
   platform and rehearse the release trigger and replay queue with test
   inputs. Keep production social delivery paused until cutover.
3. **Editorial and translation batches.** Resume essay work once the
   hosted preview and social trigger rehearsal have passed. Review the
   fixed pages and motto, complete the manifesto expansions in point
   order, and review the Brazilian Portuguese editions. Prepare the
   three intake essays for the later part of the release sequence. Keep
   editorial approval and publication dates as separate decisions.
4. **Final launch rehearsal.** Verify the approved bilingual release set,
   localized URLs and feeds, WordPress handoff, replay cutoff and cadence,
   and recovery. Confirm or revise the tentative January 1, 2027 launch
   date.
5. **Relaunch and verify.** Open the new blog with the bilingual manifesto
   and republish the manifesto-era essays in the planned order. Verify
   their new editions, publish the final manifesto repost on WordPress
   with its link to the new site, and unpublish later WordPress copies
   still public at cutover. Release the remaining approved Cycle 5 essays
   in order. Verify the social channels after activation, the queued
   archive dates and languages, and any due entries. Record remaining
   replay slots, delivery state, and how to resume them.
6. **Close the cycle.** Verify every manifesto-era post and new fixed
   page has both editions. Verify that the new blog begins with the
   manifesto and that the launch-dated WordPress repost is the last entry
   and points to the new edition. Verify that the earlier archive and
   original manifesto remain readable and that the later essays are now
   public on the new blog only. Verify all thirteen point links, the
   release records, and the published intake essays.

## Conclusions and Next Steps

The manifesto defines the starting point for republication. The Mutualism
intake establishes the editorial scope. The approved inventory and design
provide the sample for the next implementation item. Set up and verify
the hosted preview and rehearse social distribution before resuming the
editorial batches.

Carry the existing seven research briefs and new intake leads into the
next research cycle. This cycle includes source verification for
publication and research-page maintenance. Research execution, including
the R2 feasibility work, R5 simulator redevelopment and results, and
new empirical comparisons, resumes after the relaunch.
