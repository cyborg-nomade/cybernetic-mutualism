# Antinomia Imediata editorial preview

Run the local preview with Node.js 24 and npm.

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

GitHub's **Bilingual site preview** check builds the sample and attaches
the static files to the workflow run. To view a downloaded build, serve
the extracted folder from the root of a local HTTP server.

See the [inventory and handoff note](../research/decisions/cycle-5-inventory-and-preview.md)
for the WordPress snapshot, URL map, and cutover checks.
