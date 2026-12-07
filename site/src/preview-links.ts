import { posix } from "node:path";

export function previewLink(directory: string, route: string) {
  return import.meta.env.MODE === "download"
    ? posix.relative(directory, `${route}index.html`)
    : route;
}
