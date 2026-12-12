import inventory from "../../research/data/cycle-5/wordpress-inventory-2026-12-07.json";
import order from "./essay-order.json";

export const pointEssays = order.points;
export const archiveEssays = [
  ...inventory.publicWordPressPosts.filter((post) => post.source.path.startsWith("posts/")),
  ...inventory.scheduledWordPressPostsToReconcile,
];

export const essaySlug = (path: string) => path.replace(/^posts\//, "").replace(/\.md$/, "");

export const essayOrder = [
  ...pointEssays,
  ...archiveEssays.map((post) => essaySlug(post.source.path)).filter((slug) => !pointEssays.includes(slug)),
  ...order.intake,
];
