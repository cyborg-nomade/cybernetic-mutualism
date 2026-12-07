# Cycle 5 Plan — Antinomia Imediata Relaunch

Proposed on 2026-12-07. Cycle 5 makes the blog easier to enter, read, and
follow in English and Brazilian Portuguese. The manifesto and its companion
essays provide the first reading path. The full archive moves with the blog,
with clear historical context. The
[Cycle 4 research handoff](fourth-cycle-synthesis.md#research-handoff)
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

**Proposed architecture.** Prototype a static Astro site on Cloudflare
Pages. Keep reviewed Markdown in Git and read existing TOML front matter
through the content loader. GitHub Actions builds and checks release
artifacts, with isolated previews and an explicit production deploy.
Cloudflare Pages Direct Upload allows deployment of the artifact already
validated in CI. Use `antinomia-imediata.pages.dev` or
`antinomiaimediata.pages.dev` if available. Confirm the label at setup and
check storage and file limits against the exported media inventory. A
custom domain is optional and any registration is a separate decision.
GitHub Pages is the fallback if Cloudflare account access, naming, or
media limits block the prototype. Its default address includes the GitHub
owner, so test whether a branded repository path meets the naming goal.

[Astro internationalization](https://docs.astro.build/en/guides/internationalization/) ·
[Cloudflare Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) ·
[Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/) ·
[Cloudflare custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/) ·
[GitHub Pages custom domains](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)

**Inventory before migration.** The public WordPress snapshot on December 7
showed 111 published posts and three fixed pages. Reconcile a fresh
paginated inventory and export at cutover, including posts scheduled after
the snapshot, media, links, authorship, and dates. Match public WordPress
IDs and slugs to reviewed repository revisions and to both new locale
URLs. Resolve any mismatches and missing media before launch.

[Current WordPress archive](https://antinomiaimediata.wordpress.com/) ·
[WordPress export guide](https://wordpress.com/support/export/) ·
[Cycle 4 publication record](../../ROADMAP.md#fourth-research-cycle--complete)

**One historical record, two reading editions.** Keep the WordPress site
available as the legacy blog. Give pre-manifesto posts a labeled archive
in the new site, with an introduction explaining their place in the
project's history. Carry over post dates, bylines, original editions,
citations, and historical context. Use an existing Brazilian Portuguese
original when available and translate the remaining archive and fixed
pages into Brazilian Portuguese. Supply an English counterpart for
Portuguese-only items so both editions can cover the full corpus. Review
translations in batches for terminology, links, quotations, and accessibility.
Keep legacy comments and subscriptions on WordPress. Record old-to-new
URLs for readers and internal links, and preserve equivalent historical
paths on the new host where possible.

**Reader access.** Provide a short Start Here numbered reading path, an
archive by era, locale-specific search and RSS, and a language switch to
the equivalent item. Test keyboard navigation and visible focus, heading
order, contrast, language metadata, screen-reader use, and mobile
readability against WCAG 2.2 AA. Use localized titles, descriptions, feeds,
and alternate-language links. Review the design in both languages.
[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## 3. Fixed Pages and Motto

| Page | Proposed treatment |
| --- | --- |
| Manifesto | Publish the canonical text as a bilingual fixed page with stable numbered anchors. Link every point to its primary expansion and add selected companion reading. Keep the dated legacy post discoverable. |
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

The pinned reading path and social replay open with the manifesto and
points 1–13. Begin with any approved existing point essays in their
assigned positions. Release newly needed point essays in point order
before remaining Cycle 5 essays. Follow the point series with the
remaining manifesto-era archive in dated order for replay, and the
three completed intake essays for new publication. Preserve original
publication dates. The research archive remains available to readers
through the navigation throughout the relaunch.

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
arriving before a scheduled release. Keep pending WordPress publications
and the existing [publishing runbook](../../docs/PUBLISHING.md) in effect
through cutover. At cutover, reconcile pending releases and switch
production to the new workflow. Keep the last verified deployment
available for rollback.

**New posts and archive replay.** Send confirmed public releases in
Portuguese to Facebook and Threads and in English to X. The archive
queue starts with the August 30, 2026 manifesto and ends at an agreed
launch cutoff. Include only public items. For each destination, queue
the opening series in reading order, with replay entries for earlier
posts and the first announcement for each new point essay in its
place. Hold later point announcements until earlier slots are dispatched
or explicitly rescheduled. After the opening series, use the normal
new-release trigger and resume the rest of the replay. Deployments,
migrations, translation updates, and corrections
must leave the social queue unchanged unless a distinct announcement is
approved.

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

1. **Inventory and preview.** Produce the archive and URL manifest,
   identify material that needs export, and review a bilingual,
   accessible prototype and the proposed host, address, and legacy
   boundary. Use sample posts and pages to test the content model.
2. **Editorial and translation batches.** Review the new fixed pages and
   motto. Complete the point coverage audit and draft the missing
   expansions in series order. Review translations across the full
   archive and draft the three intake essays in parallel with site work.
3. **Release and distribution rehearsal.** Demonstrate exact-revision
   publishing, localized URLs and feeds, recovery and rollback, and
   staging or dry-run delivery for each platform. Agree on the address,
   platforms, launch cutoff, and scheduling details.
4. **Relaunch and verify.** Publish the reviewed bilingual site and the
   completed manifesto path. Release the remaining approved Cycle 5
   essays in order. Verify the social channels after activation, the
   queued archive dates and languages, and any due entries. Record
   remaining replay slots, delivery state, and how to resume them.
5. **Close the cycle.** Verify every public archive item and fixed page
   has the intended two versions, all thirteen points link to their
   approved expansions, legacy navigation works, release records match
   what readers received, and the completed intake essays are published.

## Conclusions and Next Steps

The archive snapshot and Mutualism intake establish the initial migration
and editorial scope. Start with a review-sized inventory and preview
pull request. Use the export and a bilingual sample to test whether
the proposed host, content model, and legacy boundary can carry the
whole archive.

Carry the existing seven research briefs and new intake leads into the
next research cycle. This cycle includes source verification for
publication and research-page maintenance. Research execution, including
the R2 feasibility work, R5 simulator redevelopment and results, and
new empirical comparisons, resumes after the relaunch.
