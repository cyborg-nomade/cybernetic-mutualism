import { getCollection } from "astro:content";
import type { APIRoute } from "astro";
import { editions, locales, siteName, type Locale } from "../../editions";
import { isRelease, releaseOrigin } from "../../release";

export function getStaticPaths() {
  return isRelease ? locales.map((locale) => ({ params: { locale } })) : [];
}

const escape = (text: string) => text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");

export const GET: APIRoute = async ({ params }) => {
  const locale = params.locale as Locale;
  const entries = await getCollection("preview", ({ data }) => data.locale === locale && Boolean(data.released_at));
  const items = entries.sort((a, b) => b.data.released_at!.localeCompare(a.data.released_at!))
    .map(({ data }) => {
      const link = `${releaseOrigin}/${locale}/${data.path}/`;
      return `<item><title>${escape(data.title)}</title><link>${link}</link><guid>${link}</guid><description>${escape(data.excerpt)}</description><pubDate>${new Date(data.released_at!).toUTCString()}</pubDate></item>`;
    });
  const channel = `<title>${siteName}</title><link>${releaseOrigin}/${locale}/</link><description>${escape(editions[locale].motto)}</description><language>${editions[locale].lang}</language>`;
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>${channel}${items.join("")}</channel></rss>`, {
    headers: { "content-type": "application/rss+xml; charset=utf-8" },
  });
};
