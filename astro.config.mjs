import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import react from '@astrojs/react';
import keystatic from '@keystatic/astro';
import vercel from '@astrojs/vercel';

// https://astro.build/config
export default defineConfig({
  site: 'https://libering.vercel.app', // 已更新為正式部署網址，確保 Sitemap 與 RSS 隱私及 SEO 正確
  output: 'static', // 啟用混合渲染模式以支援 Keystatic API
  adapter: vercel(), // 載入 Vercel 伺服器轉接器
  integrations: [mdx(), sitemap(), react(), keystatic()],
});
