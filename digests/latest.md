# AI & Data 每日摘要 2026-11-29（日）

> 今天的主軸是「Agent 進入生產環境之後的現實問題」：資安面出現 LLMJacking（算力與模型資產被盜用），維運面需要零信任與 AI 決策可追查；商業面則是 agentic commerce 開始真實檢驗 agent 的可靠度。技術實作面，TDS 的 StateBench 式測試文章最貼近你的轉職缺口——如何用一份 deployment log 驗證 LLM 是否真的在追蹤狀態，而不是只讀最後一行；這本質上就是 DE 熟悉的資料回放（replay）與資料品質測試搬到 LLM 評估上。工具面 Simon Willison 的 datasette-mcp / datasette-charts 展示了「把既有資料工具透過 MCP 開放給 LLM」的典型路徑，對 DE 背景是最短的切入點。硬體與地緣政治（NVIDIA 停止對東南亞四國出貨）則提醒你，算力供給與部署地點會直接影響推論架構選型。

## 🔥 今日必讀（3）

*直接補上你轉職缺的能力*

### [Google Cloud 2027 資安展望：LLMJacking 盜用算力](https://techorange.com/2026/11/28/cloud-ciso-perspectives/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-11-27 · 相關度 14.33 · 必讀*

- **內容**：Google Cloud/Mandiant 預測勒索集團轉向竊取模型參數、提示詞庫與雲端 GPU 算力，企業需把零信任細化到每筆交易並讓 AI 決策可追查。
- **對你的意義**：AI Engineer 的上線責任不只是回答品質，還包含 API key 管控、token 用量監控與 agent 行為稽核——這正是 DE 的 pipeline 監控思維可以直接遷移但需補上 LLM 特有風險的地方。
- **今天可以做**：列出你目前任何會呼叫 LLM API 的腳本，檢查 key 是否有用量上限與告警，寫成一份 3 點的最小防護清單。
- **原文標題**：【Google Cloud 2027 資安展望報告】勒索集團轉向盜用算力，「LLMJacking」數小時內讓企業雲端帳單暴增
- `#LLMOps` `#資安` `#Agent` `#監控`

### [用 StateBench 式部署日誌測試 LLM 狀態追蹤](https://towardsdatascience.com/how-to-test-llm-state-tracking-with-a-statebench-style-deployment-log/)
*Towards Data Science · 2026-11-28 · 相關度 8.25 · 必讀*

- **內容**：以九段升版歷史、Python replay 與含 UNKNOWN 選項的四種 prompt 變體，檢驗 release assistant 是真的追蹤狀態還是只讀最後一行。
- **對你的意義**：這是把 DE 熟悉的事件 log 回放與資料驗證，直接轉化為 LLM 評估方法論——是你從 DE 跨到 AI Engineer 最自然也最有差異化的切入點。
- **今天可以做**：抓一份自己的 Airflow 或 CI 部署紀錄，寫一個小 Python 腳本把事件依序餵給 LLM，問「目前版本是什麼」並加上 UNKNOWN 選項看它是否誠實。
- **原文標題**：How to Test LLM State Tracking With a StateBench-Style Deployment Log
- `#評估` `#Agent` `#狀態追蹤` `#實作`

### [datasette-mcp 0.4 釋出](https://simonwillison.net/2026/Nov/27/datasette-mcp/)
*Simon Willison's Weblog · 2026-11-27 · 相關度 7.14 · 必讀*

- **內容**：Simon Willison 更新 datasette-mcp 以相容 Datasette 1.0a44，摘要資訊有限，主要為版本相容性修正。
- **對你的意義**：MCP 是把既有資料庫/查詢服務包成 LLM 可呼叫 tool 的標準介面，對 DE 來說是把現有資料資產變成 agent 能力的最短路徑。
- **今天可以做**：花 15 分鐘讀 MCP 的 tool 定義規格，試著把一個你常用的 SQL 查詢描述成一個 MCP tool 的 schema。
- **原文標題**：datasette-mcp 0.4
- `#MCP` `#工具整合` `#開源`

## 👀 值得快速瀏覽（3）

*掃過標題與重點即可*

### [AI 購物助理迎假期大考，Amazon 築牆防守](https://techorange.com/2026/11/27/holidays-to-test-ai-shopping-bots-from-google-amazon-meta-openai/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-11-27 · 相關度 9.98 · 快速瀏覽*

- **內容**：Bloomberg 報導 Google、Amazon、Meta、OpenAI 的 AI 購物助理將在美國假期購物季接受考驗，Adobe 估 AI 輔助流量是去年兩倍以上。
- **對你的意義**：agentic commerce 是 agent 系統最大規模的真實戰場，顯示 agent 落地瓶頸在「表現時好時壞」——也就是評估與可靠度工程，正是你要補的核心能力。
- **今天可以做**：用 ChatGPT 或任一 LLM 做一次商品比價提問，記錄它哪裡出錯（幻覺價格、過期資訊），推論若要上線需要哪些 RAG 資料源。
- **原文標題**：AI 購物助理迎假期大考：Google、Meta、OpenAI 搶進，Amazon 築牆護今年逾 800 億美元廣告事業
- `#Agent` `#商務應用` `#產業動態`

### [機器人的 ChatGPT 時刻：三個關鍵拆解](https://techorange.com/2026/11/27/hhtd26-foxconn-itri-microsoft-nvidia/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-11-27 · 相關度 8.93 · 快速瀏覽*

- **內容**：工研院、微軟、NVIDIA 專家指出機器人落地需 Hybrid 雲地混合架構、模型蒸餾壓縮以及 domain know-how。
- **對你的意義**：「邊緣做即時反應、雲端做複雜推理」的分工，等同 LLM 應用中 small model routing 與 distillation 的成本架構決策，是 AI Engineer 的部署必修題。
- **今天可以做**：花 10 分鐘寫下一個「小模型先處理、大模型才升級」的 routing 規則草稿，套用在你想做的某個 LLM 功能上。
- **原文標題**：機器人 ChatGPT 時刻何時爆發？工研院、微軟、NVIDIA 深度拆解三個關鍵
- `#推論部署` `#模型壓縮` `#邊緣運算`

### [程式碼生成的 AI 插圖比影像模型更實用](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)
*Simon Willison's Weblog · 2026-11-28 · 相關度 6.23 · 快速瀏覽*

- **內容**：Simon Willison 觀察 2026 下半年前沿 LLM 的視覺推理與設計能力大幅提升，用程式碼定義的圖像可反覆精修，優於文生圖模型。
- **對你的意義**：提醒你「讓 LLM 輸出結構化可執行產物（code）而非非結構化結果」是提升可控性與可迭代性的通用設計原則，適用於報表、圖表、SQL 生成。
- **今天可以做**：請 LLM 用程式碼（如 SVG 或 matplotlib）畫一張你 pipeline 的架構圖，體驗 code-as-output 的可編輯性。
- **原文標題**：Code-driven AI illustrations are more useful than images from dedicated image models
- `#prompt設計` `#結構化輸出` `#LLM能力`

## 🗂️ 存起來參考（2）

*之後需要時再回頭看*

### [NVIDIA 暫停東南亞四國伺服器出貨](https://techorange.com/2026/11/27/nvidia-halts-southeast-asia-servers-export-controls/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-11-27 · 相關度 8.69 · 存參考*

- **內容**：美國新出口規定把「海外資料中心替誰提供算力」納入許可審查，NVIDIA 要求 Dell、Supermicro 暫停對馬來西亞等四國出貨。
- **對你的意義**：算力供給與部署地區受地緣政治影響，會左右你未來選擇自建推論、雲端 API 或地端部署的成本與合規評估。
- **今天可以做**：存檔即可；順手記下你公司或目標產業的資料是否有「不得出境」限制，作為日後選型依據。
- **原文標題**：NVIDIA 暫停東南亞四國伺服器出貨，美國新規把「算力給誰用」納入許可審查
- `#算力` `#地緣政治` `#合規`

### [datasette-charts 0.4a0 與 plugin hook 改良](https://simonwillison.net/2026/Nov/27/datasette-charts/)
*Simon Willison's Weblog · 2026-11-27 · 相關度 5.74 · 存參考*

- **內容**：新版改善圖表 plugin hook 的開發體驗，作者用 Claude Opus 5.5 實驗性開發 plugin 來找出設計摩擦點，並上線教學網站。
- **對你的意義**：亮點在於「用 LLM 當作自家 API 的第一位使用者來檢驗設計好不好用」，這個方法同樣適用於你設計 agent tool 介面時的驗證。
- **今天可以做**：挑你寫過的一個內部函式，請 LLM 只看 docstring 來呼叫它，記錄它誤用的地方並改善介面描述。
- **原文標題**：datasette-charts 0.4a0
- `#開源` `#工具設計` `#AI輔助開發`

## 🎯 今天的 30 分鐘學習計畫

1. （15 分）精讀 [5] StateBench 式測試文，把「用歷史事件 log 回放來測 LLM 狀態追蹤」的流程寫成筆記，並對照你現有 Airflow DAG run history，設計一題含 UNKNOWN 選項的評估 prompt。
2. （10 分）看 [6] datasette-mcp，動手把一個小 SQLite 當成 MCP server 掛給 LLM client，體會「資料庫即 agent tool」的介面設計。
3. （5 分）掃 [1] 的 LLMJacking 段落，列出你未來 LLM 服務要加的三項控制：API key 權限最小化、token 用量異常告警、agent 決策 log 留存。

---

掃描 20 篇，收錄 8 篇。來源分布：TechOrange 科技報橘 × 4、Simon Willison's Weblog × 3、Towards Data Science × 1

> ⚠️ [Uber Engineering Blog](https://www.uber.com/en-US/blog/engineering/)：官方無 RSS（robots.txt 禁止 API 抓取），請人工瀏覽；同性質內容已由 Netflix / Meta / Pinterest / Airbnb 工程部落格補上。

*由 ai-data-digest 於 2026-11-29 05:48 自動產生 · 摘要引擎：Claude（claude-opus-5）*