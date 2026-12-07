import { defineConfig } from "astro/config";

export default defineConfig({
  i18n: {
    defaultLocale: "en",
    locales: ["en", { path: "pt-br", codes: ["pt-BR"] }],
    routing: { prefixDefaultLocale: true },
  },
  build: { inlineStylesheets: "always" },
  trailingSlash: "always",
});
