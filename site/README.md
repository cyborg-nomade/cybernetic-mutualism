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

Open the address printed by Astro. The root opens the English manifesto
excerpt in the selected terminal layout. The centered masthead uses the
original WordPress phi image and the lowercase site name. The moon button
at the top right toggles dark mode. Beside it, `en | pt-br` links to the
other edition and keeps the selected theme. The centered hamburger button
opens the fixed-page menu.

The archive sidebar groups the inventory by original publication month.
Prototype categories are Project, Theory, Political economy, and Political
strategy. Tags demonstrate filtering across those categories. The
classifications and the Portuguese archive labels are for review. The
manifesto and point 1 companion open inside the preview. The other archive
links open their WordPress originals. On a narrow screen, the top Menu
contains the archive and the floating In this text control opens the outline.

The preview loads the English manifesto and companion excerpts directly
from the repository's TOML-fronted Markdown. The Brazilian Portuguese
excerpts and sample About pages are editorial drafts. The build marks the
sample pages `noindex`. A production deployment and the final address,
canonical URLs, complete translations, and the other point links require
separate work.

See the [inventory and handoff note](../research/decisions/cycle-5-inventory-and-preview.md)
for the WordPress snapshot, URL map, and cutover checks.
