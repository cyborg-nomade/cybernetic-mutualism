# Repository instructions

## Prose style

Follow [the project style guide](docs/STYLE.md) only for prose intended for
publication on the blog, including files in `posts/`.

Research designs, case notes, evidence records, models, technical
documentation, and other scientific or repository prose use conventional
capitalization and whatever structures best fit their purpose. Tables and
lists are permitted in those files when they improve precision or readability.

## Writing in Uriel's voice

For blog-bound prose in Uriel's voice — `posts/`, essays from briefs, and
manifesto prose intended for publication — read and follow `VOICE.md` (repo
root) before drafting or revising, together with `docs/STYLE.md`. This does
not govern research designs, case notes, evidence records, models, technical
documentation, or other scientific/repository prose; those keep conventional
capitalization, tables/lists where useful, and their
`Conclusions and Next Steps` ending. In particular:

- Seed-first (VOICE.md §6): if the brief contains Uriel's seeded
  sentences, they are verbatim and load-bearing — never paraphrase,
  smooth, or "improve" them; expand the middle around them. If there
  is no seed, draft the opening and closing first and show them before
  writing the middle.
- Run the VOICE.md §8 de-AI pass as a separate final step, and report
  what it caught (banned phrases removed, "isn't X, it's Y" / triad
  counts, paragraph-variance fixes).
- Attribution never blurs: Uriel verbatim / Uriel endorsed / agent
  provisional / rejected stay distinct. Provisional claims are marked,
  never presented as Uriel's settled position.
- Record Uriel's revision minutes and before/after diff pairs in
  `VOICE-diffs.md` after each commissioned text (VOICE.md §7).
- Pre-2024 texts by Uriel are exemplars, never voice-rewritten.
- Canonical VOICE.md lives in Drive `docs/texts`; if the repo copy and
  Drive diverge, flag it instead of silently picking one. Sync happens
  at monthly curation.

## Approved blog drafts

Check the approved head and its validation, then merge the reviewed revision.
During the Cycle 5 publication pause, queue approved Markdown for the new blog.
Owner approval of an essay PR during this period authorizes the merge and
preserves the reviewed revision for release.

At cutover, use the new blog's release workflow. Follow the [WordPress
publishing runbook](docs/PUBLISHING.md) for the final manifesto repost and
other explicitly approved WordPress actions. Honor the owner's timing and
publication instructions and verify the resulting public URLs or schedules.

## Research artifact conclusions

Every case, experiment, and model note must end with a section titled
`Conclusions and Next Steps`. The section must state what the artifact warrants
now, what it changes or leaves unchanged in the wider research program, and the
next discriminating action. Limitations should bound those conclusions rather
than replace them.
