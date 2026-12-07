import { readFile } from "node:fs/promises";
import { defineCollection, z } from "astro:content";
import { parse } from "smol-toml";
import { editions, locales } from "./editions";

const samples = {
  manifesto: {
    en: {
      file: "../../MANIFESTO.md",
      end: "\n## 2. antinomies do not end",
      subtitle: "## a provisional manifesto\n",
    },
    "pt-br": { file: "../content/manifesto.pt-BR.md" },
  },
  essay: {
    en: {
      file: "../../posts/after-dark-mutualism.md",
      end: "\n## what the darkness was trying to name",
    },
    "pt-br": { file: "../content/after-dark-mutualism.pt-BR.md" },
  },
  about: {
    en: { file: "../content/about.en.md" },
    "pt-br": { file: "../content/about.pt-BR.md" },
  },
} as const;

const preview = defineCollection({
  schema: z.object({
    kind: z.enum(["manifesto", "essay", "about"]),
    locale: z.enum(locales),
    path: z.string(),
    title: z.string(),
    excerpt: z.string(),
    published_at: z.iso.date().optional(),
    canonical_url: z.url().optional(),
  }),
  loader: {
    name: "reviewed-markdown-preview",
    async load({ store, parseData, renderMarkdown }) {
      store.clear();
      for (const kind of ["manifesto", "essay", "about"] as const) {
        for (const locale of locales) {
          const sample = samples[kind][locale];
          const fileURL = new URL(sample.file, import.meta.url);
          const source = (await readFile(fileURL, "utf8")).replaceAll("\r\n", "\n");
          const match = source.match(/^\+\+\+\n([\s\S]*?)\n\+\+\+\n([\s\S]*)$/);
          if (!match) throw new Error(`Missing TOML front matter in ${sample.file}`);

          const [, frontMatter, markdown] = match;
          let body = markdown.trimStart().replace(/^# .+\n+/, "");
          if ("subtitle" in sample && body.startsWith(sample.subtitle)) {
            body = body.slice(sample.subtitle.length).trimStart();
          }
          if ("end" in sample) {
            const end = body.indexOf(sample.end);
            if (end < 0) throw new Error(`Excerpt boundary not found in ${sample.file}`);
            body = body.slice(0, end);
          }

          const id = `${locale}/${kind}`;
          const data = await parseData({
            id,
            data: { ...parse(frontMatter), kind, locale, path: editions[locale][kind] },
          });
          store.set({ id, data, rendered: await renderMarkdown(body, { fileURL }) });
        }
      }
    },
  },
});

export const collections = { preview };
