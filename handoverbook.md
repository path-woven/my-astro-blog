# Handoverbook - Astro 傘型利基部落格 (Umbrella Niche Blog)

最後更新日期：2026-07-22

## 1. 專案概覽 (Project Overview)
本專案是專為 AuDHD（自閉症+過動症）多重潛能創作者設計的部落格，採用 **「傘型利基 (Umbrella Niche)」** 定位。創作者不自我設限於單一主題，而是以創作者個人為核心，整合哲學、經濟、編程、二創音樂等多個興趣領域。目前專案處於**點子驗證與內容規劃階段**。

---

## 2. 當前狀態 (Current Status)

### 2.1 內容與架構規劃
- [x] **定位調整**：將原本物理分類的欄目架構（Essays, Playbooks 等資料夾）調整為完全標籤驱动（Tag-Driven）的系統。
- [x] **商業與變現定位**：更新 `showcase` 標籤的變現流與漏斗邏輯（以 content 吸引讀者，以 `showcase` 轉化）。
- [x] **自我介紹撰寫**：完成第一篇自我介紹草稿 `posts/about-me-introduction.md`。
- [x] **寫作風格優化**：安裝並導入全域技能 `stop-slop`，完成自我介紹內容去 AI 化（消除贅詞與 False Agency，確保真實感）。
- [x] **樣式指南建立**：在 `posts/markdown-style-guide.md` 建立了對齊 Astro 規範的測試文檔，用以測試所有 Markdown 元素的渲染樣式。
- [x] **引進 Astro 官方整合**：在配置中完成了 `@astrojs/mdx` (解鎖富媒體組件與寫作擴展) 與 `@astrojs/sitemap` (自動生成搜尋引擎索引地圖) 的引入與配置。
- [x] **文章配圖優化**：為《數位衰退》文章補齊外部連結與實機運作截圖（`archiveteam-warrior-working-real.png`、新版 `pywb-replay.png` Collection 搜尋頁面、與 AI 生成對比封面 `digital-decay-cover.png`）。
- [x] **魔鬼編輯管道實測 (v4.0.0)**：對《數位衰退》文章執行 `blog-editor-pipeline` Step 4 五重審判庭審查（加權評分自 71.0/100 提升至 82.8/100 PASS，Anti-Slop 評分 36→43/50），並完成自癒式 AST Micro-Patching 修正。
- [x] **Step 5 視覺與發佈物料**：完成了 Mermaid.js 工具架構流程圖嵌入、ASCII 樹、資安與合規掃描、Astro SEO 驗證及 Threads/X 4-part 社群發佈串文物料。

---

## 3. 已修復的 Bug (Bug Fixes)
- *（無，目前尚未開始撰寫程式碼）*

---

## 4. 關鍵技術決策與 Gotchas (Key Technical Decisions & Gotchas)
- **單一 Collection 策略**：放棄原本規劃的多 Content Collection（`essays/`, `playbooks/`...），改為將所有 Markdown 文章統一放置在 `src/content/posts/` 中。這能最大程度免除創作者寫作前的「分類焦慮」（降低摩擦力）。
- **動態升級欄目**：前端導航欄不依賴硬編碼的資料夾路由，而是透過 Astro 的 `getStaticPaths()` 對 `tags` 進行篩選，若某個主題標籤的文章累積到一定數量，可在前端一鍵升級為主要導航項目。
- **引進 `stop-slop` 與魔鬼編輯審判庭**：為專案引進 `stop-slop` 規範與 `blog-editor-pipeline (v4.0.0)` 五重審判庭（Mobile Reader, Skeptical Tech Lead, Busy Executive, Security Officer, Voice Maestro），強化句子節奏變異度與去除 AI slop。
- **官方整合套件配置**：引入 MDX 以支援在未來寫作時直接寫入互動式組件與 Mermaid.js 流程圖，並配置 Sitemap。由於 Sitemap 套件在編譯時需要確切的基礎路徑，故在 `astro.config.mjs` 中新增了 `site` 配置項。
- **Astro v7 Content Layer 遷移**：由於相依套件強制升級（Astro 7.0.0+），舊版的 Content Collections 定義已被廢棄。故將設定檔自 `src/content/config.ts` 搬遷至 `src/content.config.ts`，並採用全新的 `glob` loader 載入 posts 資料。
- **配圖規範 (No AI Content Images)**：文章「內文」嚴格禁止使用 AI 生成圖片，必須採用真實運作畫面（如：Web UI、終端機 Log 等）以維護技術說服力；但「封面圖」允許使用 AI 生成高品質意境圖，以提升視覺吸引力。

---

## 5. 待辦事項 (Next Steps)
- [x] 執行 Astro 專案初始化與基本架構搭建（已手動完成配置檔佈署）。
- [x] 建立基礎目錄結構，包含配置 `src/content.config.ts` 定義 `posts` 集合。
- [x] 實作標籤彙整頁面（`/tags/`）與動態標籤頁面（`/tags/[tag]/`）。
- [x] 執行本地相依套件安裝與開發伺服器啟動（執行 `npm install` 與 `npm run dev`）。
- [x] 完成《數位衰退》文章的魔鬼編輯修復、Mermaid 圖表嵌入與 Step 5 發佈物料生成。
- [ ] 進行全站 UI / 霓虹發光樣式與 Markdown/MDX 渲染效果最終確認。
