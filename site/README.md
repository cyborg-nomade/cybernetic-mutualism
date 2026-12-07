# Antinomia Imediata editorial preview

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
excerpt. The language switch links to the equivalent Brazilian Portuguese
page. Follow the point 1 companion and About links to try the other paired
sample pages. All thirteen points appear in the reading-path outline.

The preview loads the English manifesto and companion excerpts directly
from the repository's TOML-fronted Markdown. The Brazilian Portuguese
excerpts and sample About pages are editorial drafts. The build marks the
sample pages `noindex`. A production deployment and the final address,
canonical URLs, complete translations, and the other point links require
separate work.

See the [inventory and handoff note](../research/decisions/cycle-5-inventory-and-preview.md)
for the WordPress snapshot, URL map, and cutover checks.
