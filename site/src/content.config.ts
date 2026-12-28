import { existsSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { defineCollection, z } from "astro:content";
import { parse } from "smol-toml";
import inventory from "../../research/data/cycle-5/wordpress-inventory-2026-12-07.json";
import { editions, locales } from "./editions";
import { archiveEssays, essayOrder } from "./essay-order";
import { previewLink } from "./preview-links";
import { isRelease, readApproved, releaseEntries } from "./release";

const root = new URL("../../", import.meta.url);
const repository = "https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/";
const pathsBySource = new Map(archiveEssays.map((post) => [post.source.path, post.proposedPaths]));
const legacySources = new Map<string, string>();
for (const post of inventory.publicWordPressPosts) {
  legacySources.set(post.wordpressUrl, post.source.path);
  legacySources.set(`${inventory.sourceSite}?p=${post.wordpressId}`, post.source.path);
}
legacySources.set(`${inventory.sourceSite}?p=4315`, "posts/the-symmetrical-macroeconomic-constitution-for-brazil.md");

const preview = defineCollection({
  schema: z.object({
    kind: z.enum(["manifesto", "essay", "about"]),
    locale: z.enum(locales),
    key: z.string(),
    path: z.string(),
    title: z.string(),
    excerpt: z.string(),
    published_at: z.iso.date().optional(),
    released_at: z.iso.date().optional(),
    canonical_url: z.url().optional(),
  }),
  loader: {
    name: "reviewed-markdown-preview",
    async load({ store, parseData, renderMarkdown }) {
      store.clear();
      const release = isRelease ? releaseEntries(essayOrder) : [];
      const selected = new Map(release.map((entry) => [entry.key, entry]));
      const editorialKeys = essayOrder.filter((key) => (
        existsSync(new URL(`site/content/essays/${key}.pt-BR.md`, root))
      ));
      const sampleKey = "after-dark-mutualism";
      const sampleFile = "site/content/after-dark-mutualism.pt-BR.md";
      const includeSample = !isRelease && !editorialKeys.includes(sampleKey) && existsSync(new URL(sampleFile, root));
      const essays = isRelease ? release.slice(1).map((entry) => entry.key)
        : includeSample ? [...editorialKeys, sampleKey] : editorialKeys;

      const entries = await Promise.all(locales.flatMap((locale) => {
        const copy = editions[locale];
        const files = [
          { kind: "manifesto", key: "manifesto", source: "MANIFESTO.md", file: locale === "en" ? "MANIFESTO.md" : "site/content/manifesto.pt-BR.md" },
          { kind: "about", key: "about", source: "about", file: `site/content/about.${copy.lang}.md` },
          ...essays.map((key) => ({
            kind: "essay",
            key,
            source: `posts/${key}.md`,
            file: locale === "en" ? `posts/${key}.md`
              : includeSample && key === sampleKey ? sampleFile
              : `site/content/essays/${key}.pt-BR.md`,
          })),
        ] as const;

        return files.filter(({ kind }) => !isRelease || kind !== "about").map(async ({ kind, key, source, file }) => {
          const fileURL = new URL(file, root);
          const approved = selected.get(key);
          const markdown = (approved ? readApproved(approved, locale, file) : await readFile(fileURL, "utf8")).replaceAll("\r\n", "\n");
          const match = markdown.match(/^\+\+\+\n([\s\S]*?)\n\+\+\+\n([\s\S]*)$/);
          if (!match) throw new Error(`Missing TOML front matter in ${file}`);

          const frontMatter = parse(match[1]);
          let body = match[2].trimStart().replace(/^# .+\n+/, "");
          const legacySample = includeSample && key === sampleKey;
          if (legacySample && locale === "en") {
            body = body.split("\n## what the darkness was trying to name")[0];
          }
          if (kind === "manifesto") {
            if (locale === "en") body = body.replace(/^## a provisional manifesto\n+/, "");
            const points = [...body.matchAll(/^## (\d+)\. /gm)];
            if (points.length !== copy.points.length || points.some((point, index) => Number(point[1]) !== index + 1)) {
              throw new Error(`The manifesto points in ${file} must be numbered in order.`);
            }
            body = body
              .replace(/^## (\d+)\. /gm, (_prefix, point) => (
                `<div id="point-${point}" class="manifesto-anchor"></div>\n\n## ${point}. `
              ));
          }

          let path: string;
          if (kind === "essay") {
            const slug = legacySample && locale === "pt-br" ? "depois-do-mutualismo-sombrio" : frontMatter.slug;
            if (typeof slug !== "string" || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)) {
              throw new Error(`Invalid slug in ${file}`);
            }
            path = `${copy.essayDirectory}/${slug}`;
            const inventoryPath = pathsBySource.get(source)?.[copy.lang];
            if (inventoryPath && inventoryPath !== `/${locale}/${path}/`) {
              throw new Error(`The slug in ${file} does not match the recorded archive URL.`);
            }
          } else {
            path = copy[kind];
          }

          const date = inventory.publicWordPressPosts.find((post) => post.source.path === source)?.originalPublishedAtUtc;
          const id = `${locale}/${key}`;
          const data = await parseData({
            id,
            data: { ...frontMatter, kind, key, locale, path, released_at: approved?.date, published_at: frontMatter.published_at ?? date?.slice(0, 10) },
          });
          return { id, data, source, fileURL, rendered: await renderMarkdown(body, { fileURL }) };
        });
      }));

      const bySource = new Map(entries.map((entry) => [`${entry.data.locale}/${entry.source}`, entry]));
      for (const entry of entries) {
        const { locale, path } = entry.data;
        const html = entry.rendered.html.replace(/<a\b([^>]*?)href="([^"]+)"([^>]*)>([\s\S]*?)<\/a>/g, (original, before: string, href: string, after: string, label: string) => {
          if (href.startsWith("#")) return original;
          const url = new URL(href.replaceAll("&amp;", "&"), entry.fileURL);
          const hash = url.hash;
          url.hash = "";
          const localFile = url.href.startsWith(root.href) && url.protocol === "file:";
          const source = localFile ? url.href.slice(root.href.length)
            : url.href.startsWith(repository) ? url.href.slice(repository.length)
            : legacySources.get(url.href);
          if (!source) return original;

          const target = bySource.get(`${locale}/${source}`);
          if (!target) {
            if (isRelease && source.startsWith("posts/")) return label;
            return localFile ? `<a${before}href="${repository}${source}${hash}"${after}>${label}</a>` : original;
          }

          let fragment = hash;
          if (source === "MANIFESTO.md") {
            fragment = hash.replace(/^#(\d+)\..*|^#(\d+)-.*/, (_match, dot, dash) => `#point-${dot ?? dash}`);
          } else if (hash && locale === "pt-br") {
            const englishHeadings = bySource.get(`en/${source}`)?.rendered.metadata?.headings ?? [];
            const index = englishHeadings.findIndex((heading) => heading.slug === decodeURIComponent(hash.slice(1)));
            const translated = target.rendered.metadata?.headings?.[index];
            if (translated) fragment = `#${encodeURIComponent(translated.slug)}`;
          }
          const link = previewLink(`/${locale}/${path}/`, `/${locale}/${target.data.path}/`);
          return `<a${before}href="${link}${fragment}" data-preview-link${after}>${label}</a>`;
        });
        store.set({ id: entry.id, data: entry.data, rendered: { ...entry.rendered, html } });
      }
    },
  },
});

export const collections = { preview };
