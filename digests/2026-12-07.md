# AI & Data 每日摘要 2026-12-07（一）

> 今天這批文章有三條主線：一是企業級 AI 架構與 GPU 資源共置（LiteLLM failover、MCP tool catalog、OPA 權限、NVIDIA MPS），顯示 LLM 應用正從 POC 走向「平台化／維運化」，這正是 DE 背景最容易切入的戰場。二是 Simon Willison 的 Datasette Advent 系列（Datasette Agent、datasette-llm、Datasette Apps），示範了「Agent + SQL 資料庫 + 視覺化」的最小可行架構，對熟 SQL 的你是絕佳的 Text-to-SQL Agent 參考實作。三是產業面訊號：台積電美國五廠動土、NVIDIA 延交季報與出貨合規複查，提醒算力供應鏈與合規風險；另有 OpenAI/Anthropic 聯合聲明指出 AI 協助發現既有密碼學弱點，屬於安全面的趨勢訊號。整體訊號：AI Engineer 的價值正從「會呼叫模型」轉向「會把模型安全、可稽核、可控成本地放進既有資料系統」。

## 🔥 今日必讀（2）

*直接補上你轉職缺的能力*

### [企業 AI 架構的 6 種實戰模式](https://towardsdatascience.com/a-practitioners-guide-to-6-enterprise-ai-architecture-patterns/)
*Towards Data Science · 2026-12-06 · 相關度 13.46 · 必讀*

- **內容**：針對已過 POC 階段的平台團隊，介紹 LiteLLM failover、MCP tool catalog、OPA Rego 政策等做法，讓 Agent 具可攜性與可稽核性。
- **對你的意義**：這是 DE 轉 AI Engineer 最有利的切入點：把你熟悉的平台治理、權限與可觀測性思維，直接套到 LLM/Agent 系統上，補足「只會寫 prompt、不會做平台」的落差。
- **今天可以做**：讀完後列出 6 個 pattern 名稱與一句話定義，並標記你現有資料平台上哪 2 個可以最快導入。
- **原文標題**：A Practitioner's Guide to 6 Enterprise AI Architecture Patterns
- `#Agent` `#架構模式` `#MCP` `#治理`

### [Datasette Agent：分析 SQLite 的 AI 助手](https://simonwillison.net/2026/Dec/5/datasette-agent/)
*Simon Willison's Weblog · 2026-12-05 · 相關度 8.03 · 必讀*

- **內容**：示範 Datasette Agent 如何查詢、探索 SQLite 資料，並與 Datasette Charts 整合、請 Agent 為圖表缺口加上註解。
- **對你的意義**：這是「Agent + SQL + 視覺化」的完整縮影，對 SQL 底子強的 DE 來說，是把既有技能直接轉成 Agent 產品的最短路徑參考。
- **今天可以做**：用 agent.datasette.io preview 登入，丟一份自己的小型 SQLite 問 2 題，記錄它生成的 SQL 與錯誤型態。
- **原文標題**：Datasette Agent - an AI assistant for analyzing data in SQLite (Datasette Advent Day 5)
- `#Agent` `#Text-to-SQL` `#SQLite` `#開源工具`

## 👀 值得快速瀏覽（3）

*掃過標題與重點即可*

### [用 NVIDIA MPS 讓推論與訓練共用 GPU](https://towardsdatascience.com/co-locate-llm-inference-and-training-on-shared-gpus-with-nvidia-mps/)
*Towards Data Science · 2026-12-06 · 相關度 10.53 · 快速瀏覽*

- **內容**：實測在 4 張 L40S 上讓 Qwen3.8-27B 推論與 ViT 訓練共置，代價是首 token 延遲 1.8 倍、訓練吞吐下降 12.9%。
- **對你的意義**：AI Engineer 需要懂推論資源配置與成本取捨，這正是 DE 原本不常碰的硬體層；有具體數字可當你談 SLA 與容量規劃的參考。
- **今天可以做**：把「memory cap、client priority、首 token 延遲、吞吐」四個概念寫成 10 行筆記，對照你現有批次任務排程的資源搶佔經驗。
- **原文標題**：Co-Locate LLM Inference and Training on Shared GPUs with NVIDIA MPS
- `#GPU` `#推論部署` `#效能` `#成本`

### [台積電美國五廠動土、NVIDIA 延交季報](https://techorange.com/2026/12/07/tsmc-arizona-fab5-nvidia-export-compliance/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-12-06 · 相關度 6.56 · 快速瀏覽*

- **內容**：台積電亞利桑那第五廠動土、規劃 4/3/2 奈米與 A14 製程；NVIDIA 揭露財報內控重大缺失並重查部分台灣受管制產品出貨。
- **對你的意義**：算力供應鏈與出口合規會直接影響你未來選擇雲端 GPU 或地端部署的成本與風險評估，是 AI Engineer 必備的產業判讀。
- **今天可以做**：花 5 分鐘掃過，並在筆記記下一句：目前專案若受 GPU 供給或合規影響，備援方案是什麼（雲端跨區 or 改用較小模型）。
- **原文標題**：【科技早餐】台積電美國第五座晶圓廠動土！NVIDIA 延交季報、重查部分台灣出貨
- `#產業動態` `#算力供應鏈` `#合規`

### [引述：OpenAI 與 Anthropic 密碼學聯合聲明](https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic/)
*Simon Willison's Weblog · 2026-12-05 · 相關度 4.04 · 快速瀏覽*

- **內容**：Simon Willison 轉引該聲明：研究者在測試未發布模型時發現既有網路密碼學的數學弱點，但不影響 NIST 後量子標準，亦非即時威脅。
- **對你的意義**：這是「前沿模型被用於科學/安全研究」的訊號，提醒你模型能力評估不只看 benchmark，也包含風險與安全面向。
- **今天可以做**：花 3 分鐘讀完，記下一句：若模型能發現安全弱點，企業導入時該加哪一層審核流程。
- **原文標題**：Quoting Joint statement from OpenAI and Anthropic
- `#AI 安全` `#模型能力` `#產業訊號`

## 🗂️ 存起來參考（3）

*之後需要時再回頭看*

### [datasette-llm 0.2a0 釋出](https://simonwillison.net/2026/Dec/5/datasette-llm/)
*Simon Willison's Weblog · 2026-12-05 · 相關度 6.58 · 存參考*

- **內容**：版本更新說明：datasette-llm 新增 `datasette llm` 子指令，讓 LLM CLI 的金鑰設定與指令可直接在 Datasette 環境使用。
- **對你的意義**：是上一篇 Agent 的底層依賴，理解它能讓你看懂「工具如何抽象多家模型 provider」，這是建置 LLM gateway 的基本功。
- **今天可以做**：執行 `uv tool install datasette` 並安裝 datasette-llm，用 `datasette llm keys set` 設好金鑰，跑一次最小查詢。
- **原文標題**：datasette-llm 0.2a0
- `#工具` `#LLM CLI` `#環境設定`

### [Datasette Apps：在資料上做自訂 HTML/JS 應用](https://simonwillison.net/2026/Dec/6/datasette-apps/)
*Simon Willison's Weblog · 2026-12-06 · 相關度 5.7 · 存參考*

- **內容**：Datasette Apps 讓你在沙箱環境中用 HTML+JavaScript 建立可受控查詢資料庫的應用，示範做出 iNaturalist 資料儀表板。
- **對你的意義**：展示「沙箱化的受控資料存取」設計，正是 Agent 工具權限邊界的實作範例，可借鏡到你未來設計 tool calling 的安全界線。
- **今天可以做**：快速看 README，寫下 3 行筆記：沙箱允許什麼、禁止什麼，對應到 Agent tool 權限該怎麼切。
- **原文標題**：Datasette Apps - build custom HTML+JS apps against your data in Datasette (Datasette Advent Day 6)
- `#資料應用` `#沙箱` `#權限設計`

### [OpenAI/Anthropic 密碼學進展聯合聲明原文](https://openai.com/index/joint-statement-recent-advances-cryptography)
*OpenAI News · 2026-12-05 · 相關度 3.86 · 存參考*

- **內容**：官方原文：兩家公司回報部分線上密碼學存在弱點，並支持加速採用未受影響的 NIST 後量子標準。
- **對你的意義**：與第 7 則同源，可當作一手資料存檔；對 AI Engineer 而言是理解「模型能力外溢到資安領域」的政策脈絡。
- **今天可以做**：加入書籤即可，若未來要寫 AI 安全治理文件再回來引用原文。
- **原文標題**：Joint statement from OpenAI and Anthropic on recent advances in cryptography
- `#AI 安全` `#官方聲明` `#後量子密碼`

## 🎯 今天的 30 分鐘學習計畫

1. 花 12 分鐘精讀企業 AI 架構 6 種 pattern，挑出 gateway/failover、tool catalog、policy 控管三項，對照你現有 Airflow/Spark pipeline 各寫一個可落地的應用點（含誰負責、資料從哪來）。
2. 花 10 分鐘實測 Datasette Agent preview 或本機 `uv tool install datasette` + datasette-llm，拿一份自己的 SQLite 資料問 2 個分析問題，記錄它產生的 SQL 正確與否，作為 Text-to-SQL Agent 評估筆記的第一筆。
3. 花 5 分鐘建立「LLM 服務成本/資源」筆記頁，記下 MPS 共置 GPU 的代價數字（首 token 慢 1.8×、訓練吞吐 -12.9%），並寫下你未來上線時會用什麼指標衡量推論延遲與吞吐。

---

掃描 16 篇，收錄 8 篇。來源分布：Simon Willison's Weblog × 4、Towards Data Science × 2、TechOrange 科技報橘 × 1、OpenAI News × 1

> ⚠️ [Uber Engineering Blog](https://www.uber.com/en-US/blog/engineering/)：官方無 RSS（robots.txt 禁止 API 抓取），請人工瀏覽；同性質內容已由 Netflix / Meta / Pinterest / Airbnb 工程部落格補上。

*由 ai-data-digest 於 2026-12-07 05:58 自動產生 · 摘要引擎：Claude（claude-opus-5）*