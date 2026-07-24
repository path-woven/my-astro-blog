import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const postsCollection = defineCollection({
  // 使用 Astro 5/6/7 標準的 glob loader
  loader: glob({ pattern: '**/[^_]*.{md,mdx}', base: "./src/content/posts" }),
  schema: z.object({
    title: z.string(),
    pubDate: z.date().or(z.string().transform((str) => new Date(str))),
    description: z.string(),
    tags: z.array(z.string()),
    cover: z.string().optional(),
    downloadUrl: z.string().optional(),
    buyUrl: z.string().optional(),
  }),
});

export const collections = {
  posts: postsCollection,
};
