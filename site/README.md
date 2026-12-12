# antinomia imediata editorial preview

Download `antinomia-imediata-editorial-preview` from the pull request's
**Bilingual site preview** check. Extract the entire ZIP and open the
top-level `index.html` in a browser. Keep the `en` and `pt-br` folders
next to it so the language switch and all sample pages work.

To build the same download locally with Node.js 24 and npm, run
`npm ci` and `npm run build:download` from this directory, then open
`download/index.html`.

To test the hosted build locally, use these commands.

```sh
npm ci
npm run build
npm run preview
```

Open the address printed by Astro. The root opens the complete English
manifesto in the selected terminal layout. The centered masthead uses the
original WordPress phi image and the lowercase site name. The moon button
at the top right toggles dark mode. Beside it, `en | pt-br` links to the
other edition and keeps the selected theme. The centered hamburger button
opens the fixed-page menu.

The archive sidebar groups republished material by recorded original
publication month. Essays without a recorded publication date appear
under Awaiting release. The classifications and Portuguese archive labels
are for review. On a narrow screen, the menu contains the archive and the
floating In this text control opens the outline.

The preview loads the complete manifesto and 26 essays in both languages.
The manifesto links to the thirteen primary expansions in
[the essay order](src/essay-order.json) and to *After Dark Mutualism*
as companion reading. The editorial order continues with the remaining archive
in its recorded order and then the three intake essays. English essay sources
are in [posts](../posts/) and the Brazilian Portuguese counterparts are in
[the translation directory](content/essays/). Both manifestos retain the shared
`#point-1` through `#point-13` anchors. Cross-references between included
texts open in the current edition. Original publication dates come from the
archive inventory. The preview leaves release dates unset.

The preview is for editorial review. The About pages are samples and the
content pages carry `noindex`. Use the separate release procedure at cutover.

## Cloudflare Pages preview rehearsal

The [review site](https://antinomia-imediata-review.pages.dev/) is a separate
Pages project. The launch hostname, `antinomia-imediata.pages.dev`, is reserved
and has no deployments. Cloudflare's dashboard requires a first deployment
before it offers a preview branch, so the review project has its own baseline.

Download `antinomia-imediata-hosted-preview` from the **Bilingual site preview**
check. For a merged revision, run the workflow from `main`. The artifact
contains the verified `dist` directory and a `revision.json` with the full
source commit and SHA-256 digest of each file. Pull request runs record
GitHub's test merge commit. The checks verify the language switches, manifesto
point links, local link targets, and dashboard upload limits.

In a [Direct Upload project](https://developers.cloudflare.com/pages/get-started/direct-upload/),
create a preview deployment on the `editorial` branch and upload the extracted
`dist` folder. Keep `revision.json` with the artifact and record the unique
deployment URL alongside it. Use [Cloudflare Access](https://developers.cloudflare.com/pages/configuration/preview-deployments/#customize-preview-deployments-access)
if the preview is for signed-in reviewers. Check the branch URL, the root
redirect, the two manifesto editions, and their language switch.

To rehearse recovery, upload a second verified artifact to `editorial`, then
upload the prior verified `dist` again. Confirm the branch alias serves the
earlier content and record the deployment alongside its original revision.
Cloudflare's [built-in rollback](https://developers.cloudflare.com/pages/configuration/rollbacks/)
applies to production deployments.

On December 7, 2026, the [original deployment](https://81305dec.antinomia-imediata-review.pages.dev/)
and the [restored editorial deployment](https://7cbd3570.antinomia-imediata-review.pages.dev/)
both served all nine files in the [CI artifact](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47811442723/artifacts/16055218030)
byte for byte. The restore removed a temporary marker that was served during
the rehearsal while the main review address continued to serve the baseline.

See the [inventory and handoff note](../research/decisions/cycle-5-inventory-and-preview.md)
for the WordPress snapshot, URL map, and cutover checks.
