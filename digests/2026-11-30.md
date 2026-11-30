# AI & Data 每日摘要 2026-11-30（一）

> 今天只有一則來源，是 Simon Willison 發布 datasette-charts-pie 0.1a0 外掛，為 datasette-charts 補上圓餅、甜甜圈、旭日、玫瑰圖等圖表類型。摘要資訊有限，技術含量偏工具層面，與 LLM/RAG 核心能力沒有直接關聯。不過它示範了一個對 DE 轉 AI Engineer 很實用的模式：用「外掛介面」把核心系統的擴充點打開，這正是後續寫 RAG retriever plugin、Agent tool registry 時會重複用到的設計思維。另外 Datasette 生態（含 Datasette Lite、LLM CLI）是 Simon 長期在做的資料+AI 探索工具鏈，值得當作輕量 demo 平台認識。今日重點應放在「用最小成本摸一次外掛化架構」，其餘時間補自己的 LLM 主線學習。

## 👀 值得快速瀏覽（1）

*掃過標題與重點即可*

### [datasette-charts-pie 0.1a0 發布](https://simonwillison.net/2026/Nov/28/datasette-charts-pie/)
*Simon Willison's Weblog · 2026-11-28 · 相關度 4.19 · 快速瀏覽*

- **內容**：Simon Willison 釋出 datasette-charts 的新外掛，補上圓餅、甜甜圈、旭日與玫瑰圖，並提供 Datasette Lite 線上 demo。摘要資訊有限，主要是版本發布說明。
- **對你的意義**：重點不在圖表本身，而在它示範了「核心系統 + plugin hook」的擴充架構——你之後做 RAG 的 retriever/reranker 可插拔、或 Agent 的 tool registry 時，用的是同一套設計思維；同時 Datasette 生態是把 SQL 能力快速包成可探索介面的捷徑，很適合 DE 出身的人做 LLM demo。
- **今天可以做**：打開文中的 Datasette Lite demo 跑一次，再花 10 分鐘看 plugin 如何註冊新圖表類型，寫下與 RAG retriever 可插拔設計的三點類比筆記。
- **原文標題**：datasette-charts-pie 0.1a0
- `#datasette` `#open-source` `#visualization` `#plugin-architecture`

## 🎯 今天的 30 分鐘學習計畫

1. 花 10 分鐘打開 datasette-charts-pie 的 live demo（Datasette Lite，瀏覽器即可跑），用自己的一份 CSV 載入看看，體驗 zero-install 的資料探索介面。
2. 花 10 分鐘翻一下該 plugin 的原始碼或 plugin hook 設計，寫三行筆記：『擴充點長什麼樣、註冊機制怎麼做、如果換成 RAG retriever / Agent tool 要怎麼對應』。
3. 花 10 分鐘回到轉職主線：挑你現有的一張資料表，想一個「自然語言問句 → SQL/檢索 → 圖表呈現」的最小 LLM 應用構想，寫成 5 行的 spec。

---

掃描 5 篇，收錄 1 篇。來源分布：Simon Willison's Weblog × 1

> ⚠️ [Uber Engineering Blog](https://www.uber.com/en-US/blog/engineering/)：官方無 RSS（robots.txt 禁止 API 抓取），請人工瀏覽；同性質內容已由 Netflix / Meta / Pinterest / Airbnb 工程部落格補上。

*由 ai-data-digest 於 2026-11-30 05:51 自動產生 · 摘要引擎：Claude（claude-opus-5）*