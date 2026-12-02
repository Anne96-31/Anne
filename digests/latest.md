# AI & Data 每日摘要 2026-12-02（三）

> 今天的主軸很清楚：Agent 正式從實驗走向 production。AWS 推出 1.1 兆參數的開放權重 Ergo，主打程式與 agent 任務，呼應地緣政治下「模型來源」也成為架構選型因素；KDnuggets 同時盤點 agentic 框架（LangGraph、MCP）與 Rust 生態，顯示 agent 工程化正在分層成熟。另一條線是「資料與治理決定 agent 上限」：Databricks Marketplace skills 與 Lakehouse//RT 把 agent 能力直接綁在資料平台上，而 AI 治理與 A/B testing 則補上評估與風險管理的另一半。對 DE 轉 AI Engineer 來說，今天最有價值的是 Enterprise RAG 24 天 pipeline 清單——它把你熟悉的 pipeline 思維直接對應到 RAG 的 parsing／retrieval／validated generation／controlled agent 四段。

## 🔥 今日必讀（4）

*直接補上你轉職缺的能力*

### [企業級 RAG 24 天 Pipeline 養成曆](https://towardsdatascience.com/enterprise-rag-advent-calendar-24-days-to-shape-a-perfect-pipeline/)
*Towards Data Science · 2026-12-01 · 相關度 13.4 · 必讀*

- **內容**：以 24 天行事曆形式帶過企業 RAG 全流程：文件 parsing、retrieval（從 keyword search 談起）、可驗證的生成、以及受控的 agent。
- **對你的意義**：這是把你的 ETL pipeline 心智模型直接平移到 RAG 的最佳橋樑，而且特別從 keyword search 切入，提醒不要一上來就迷信 embedding。
- **今天可以做**：照文章四階段畫出自己的 RAG 架構圖，並針對 retrieval 那段先實作一個 BM25 + vector 的 hybrid 最小範例。
- **原文標題**：Enterprise RAG Advent Calendar: 24 Days to Shape a Perfect Pipeline
- `#RAG` `#retrieval` `#pipeline` `#hybrid search`

### [2027 定義 Agentic AI 開發的框架](https://www.kdnuggets.com/frameworks-that-will-define-agentic-ai-development-in-2027)
*KDnuggets · 2026-12-01 · 相關度 11.28 · 必讀*

- **內容**：盤點從 LangGraph 到 MCP 的工具與協定，說明什麼區分了 production 級 agent 系統與昂貴的實驗品。
- **對你的意義**：轉職面試最常被問「你怎麼讓 agent 可靠上線」，這篇直接給你框架層的詞彙與選型邏輯。
- **今天可以做**：建立一份 agent 技術棧對照筆記，標出 orchestration、tool protocol、memory、observability 各自你會用什麼。
- **原文標題**：Frameworks That Will Define Agentic AI Development in 2027
- `#Agent` `#LangGraph` `#MCP` `#框架選型`

### [A/B 測試三種方法實戰解析](https://towardsdatascience.com/ab-testing-explained-three-methods-one-082-point-retention-drop/)
*Towards Data Science · 2026-12-01 · 相關度 8.82 · 必讀*

- **內容**：用 Cookie Cats 合成資料的 Python 案例，從 SRM 檢查、離群值處理到 bootstrap 信賴區間與 power analysis。
- **對你的意義**：LLM 應用上線後的改版效果要靠線上實驗驗證，這塊統計能力是 DE 轉 AI Engineer 常見的盲點。
- **今天可以做**：把 SRM check 與 power analysis 兩個步驟寫成可重用的 Python 函式骨架存進筆記。
- **原文標題**：A/B Testing Explained: Three Methods, One 0.82-Point Retention Drop
- `#A/B testing` `#評估` `#統計`

### [2026 年十大開放權重 LLM 架構](https://www.analyticsvidhya.com/blog/2026/12/open-weight-llm-architectures/)
*Analytics Vidhya · 2026-12-01 · 相關度 6.04 · 必讀*

- **內容**：回顧 2026 年十月「Open October」的十個開放權重模型釋出，重點不在 benchmark 而在架構演進：attention memory、稀疏啟用參數、層重用等推論效率手法。
- **對你的意義**：DE 常只會呼叫 API，這篇能補上「為什麼這個模型比較便宜／快」的底層直覺，對成本與部署決策很關鍵。
- **今天可以做**：挑其中兩個架構技巧（如 MoE 稀疏啟用、KV cache 優化）各寫三行筆記解釋它如何降低推論成本。
- **原文標題**：Top 10 Open-Weight LLM Architectures of 2026
- `#LLM 架構` `#推論效率` `#開放權重`

## 👀 值得快速瀏覽（6）

*掃過標題與重點即可*

### [AWS 推 1.1 兆參數開放權重模型 Ergo](https://techorange.com/2026/12/02/aws-launches-ergo-ai-model/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-12-02 · 相關度 15.22 · 快速瀏覽*

- **內容**：AWS 在 re:Invent 2026 發表美國製開放權重模型 Ergo，MoE 架構、1.1 兆總參數、每 token 啟用 550 億、100 萬 token 上下文，主打程式開發與 agent 任務。
- **對你的意義**：AI Engineer 的選型除了 benchmark，還要考慮供應鏈與法規風險（中國模型可能被列實體清單）；這是 DE 很少碰到但上線後必問的決策維度。
- **今天可以做**：花 10 分鐘列一張自己的模型選型表：成本、上下文長度、開放權重與否、來源地緣風險，各填 3 個候選模型。
- **原文標題**：中國模型恐遭美管制，Amazon 推 1.1 兆參數開放權重模型 Ergo，主攻程式與 AI 代理
- `#開放權重` `#MoE` `#模型選型` `#AWS`

### [逾半美企評估用 AI 輔助核薪與調薪](https://techorange.com/2026/12/02/ai-tools-being-used-set-employee-salaries/?utm_source=rss&utm_medium=feed&utm_campaign=techorange_rss)
*TechOrange 科技報橘 · 2026-12-02 · 相關度 13.2 · 快速瀏覽*

- **內容**：Marsh 調查 450 家美企，超過半數正研究用 AI 協助薪資決策；IBM 有 Compensation Advisor、Booking.com 用 agent 分析面試回饋。
- **對你的意義**：這是高風險場景的 AI 應用案例，提醒你上線 LLM 系統時必須設計 human-in-the-loop 與公平性稽核，不只是準確率。
- **今天可以做**：寫一段 100 字筆記：若由你設計薪酬建議系統，需要哪三個 guardrail 與哪兩個監控指標。
- **原文標題**：逾半受訪美企評估用 AI 輔助核薪與調薪，IBM、Reddit 已上路，能讓薪酬更公平嗎？
- `#AI 治理` `#human-in-the-loop` `#產業動態`

### [GitHub Copilot Code Review 的多 agent 設計](https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/)
*GitHub Blog – AI & ML · 2026-11-30 · 相關度 8.01 · 快速瀏覽*

- **內容**：說明 Copilot code review 如何結合多個獨立 AI reviewer，在找出更多 bug 的同時降低雜訊。
- **對你的意義**：是「multi-agent 降低誤報」的真實 production 案例，可直接借用到你未來做 LLM 輸出品質把關的設計。
- **今天可以做**：讀完後寫下 multi-agent 投票／交叉驗證如何套用在 RAG 答案驗證上的一個具體構想。
- **原文標題**：More agents, fewer blind spots: Inside GitHub Copilot code review
- `#multi-agent` `#code review` `#production`

### [用 Databricks Marketplace skills 強化 Agent](https://www.databricks.com/blog/make-your-agents-experts-databricks-marketplace-skills)
*Databricks Blog · 2026-12-01 · 相關度 7.2 · 快速瀏覽*

- **內容**：介紹透過 Databricks Marketplace 的 skills 讓 agent 取得領域知識，核心論點是 agent 的能力上限取決於它知道什麼。
- **對你的意義**：對熟悉 Lakehouse 的 DE 是最短路徑：把既有資料資產包裝成 agent 可呼叫的 skill／tool，就是你的差異化優勢。
- **今天可以做**：挑一張自己維護過的核心資料表，寫出它若要變成 agent tool 的介面定義（輸入參數、回傳格式、使用說明）。
- **原文標題**：Make your agents experts with Databricks Marketplace skills
- `#Databricks` `#Agent tools` `#資料平台`

### [Aurasell 用 Lakehouse//RT 跑毫秒級銷售 Agent](https://www.databricks.com/blog/aurasell-runs-millisecond-ai-sales-agents-lakehousert)
*Databricks Blog · 2026-12-01 · 相關度 6.8 · 快速瀏覽*

- **內容**：案例介紹 Aurasell 如何以 Databricks Lakehouse//RT 支撐毫秒延遲的 AI 銷售 agent。
- **對你的意義**：直接把即時資料工程（你的強項）與 agent 延遲需求綁在一起，是 DE 背景最容易說服面試官的應用場景。
- **今天可以做**：對照自己做過的串流架構，寫下一個「即時特徵餵給 agent」的應用點與延遲預算。
- **原文標題**：Aurasell runs millisecond AI sales agents with Lakehouse//RT
- `#即時資料` `#Lakehouse` `#Agent 部署`

### [理解 AI 治理：框架、原則與最佳實踐](https://www.analyticsvidhya.com/blog/2026/12/understanding-ai-governance-frameworks-principles/)
*Analytics Vidhya · 2026-12-02 · 相關度 5.41 · 快速瀏覽*

- **內容**：概述 AI governance 的必要性與做法，透過政策、防護機制與明確問責來管理隱私外洩、不公平對待等風險。
- **對你的意義**：企業導入 LLM 時，治理文件往往是 AI Engineer 要一起產出的交付物，懂這套語言能讓你從工程師升級為可對話的系統負責人。
- **今天可以做**：把文中提到的治理原則濃縮成五條 checklist，貼到自己的 RAG 專案 README 當作上線前檢查。
- **原文標題**：Understanding AI Governance: Frameworks, Principles, and Best Practices
- `#AI 治理` `#合規` `#風險管理`

## 🗂️ 存起來參考（4）

*之後需要時再回頭看*

### [2026 年打造 AI Agent 的 7 個 Rust 套件](https://www.kdnuggets.com/7-best-rust-packages-for-building-ai-agents-in-2026)
*KDnuggets · 2026-12-01 · 相關度 10.7 · 存參考*

- **內容**：介紹 7 個 Rust 生態的 agent 相關函式庫，涵蓋 LLM 整合、MCP tools、multi-agent、RAG、memory 與 production workflow。
- **對你的意義**：對 Python 背景的 DE 不是必修，但顯示 agent runtime 正往高效能語言下沉，未來做低延遲推論服務時值得參考。
- **今天可以做**：收藏文章，僅掃一眼各套件對應的功能分類，確認你的 Python 技術棧有沒有缺哪一塊。
- **原文標題**：7 Best Rust Packages for Building AI Agents in 2026
- `#Rust` `#Agent` `#MCP`

### [DR Tulu 2：開源深度研究 Agent](https://huggingface.co/blog/allenai/dr-tulu2)
*Hugging Face Blog · 2026-12-01 · 相關度 7.4 · 存參考*

- **內容**：摘要資訊有限；僅知 AllenAI 發布 DR Tulu 2，是在多樣化模擬環境中訓練的開源 deep research agent。
- **對你的意義**：deep research agent 是目前 RAG 的進階形態（多輪檢索＋推理），開源版本讓你能實際讀程式碼理解其迴圈設計。
- **今天可以做**：打開 Hugging Face 頁面掃一下模型卡與訓練環境說明，記下它的 search-reason 迴圈大致幾步。
- **原文標題**：Introducing DR Tulu 2: An open deep research agent trained in diverse simulated environments
- `#deep research` `#Agent` `#開源`

### [GitHub 私密漏洞回報改變開源安全](https://blog.github.com/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/)
*GitHub Blog – AI & ML · 2026-11-30 · 相關度 6.54 · 存參考*

- **內容**：GitHub 數據顯示越來越多 repo 開啟私密漏洞回報通道，分析採用率、回應時間與 advisory metadata。
- **對你的意義**：與 AI 轉職能力關聯較弱，但你未來引入大量開源 LLM 套件時，供應鏈安全是必備的基本意識。
- **今天可以做**：花 5 分鐘確認自己 side project repo 是否已啟用 private vulnerability reporting 與 Dependabot。
- **原文標題**：Private vulnerability reporting is reshaping open source security on GitHub
- `#開源安全` `#GitHub`

### [Netflix 用 GlowNet 把低畫質素材轉 HDR](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da?source=rss----2615bd06b42e---4)
*Netflix TechBlog · 2026-11-30 · 相關度 6.39 · 存參考*

- **內容**：GlowNet 是影像／影片增強模型，能把壓縮過的低保真 SDR 素材重建為可進 production 的高位元深度 HDR 內容。
- **對你的意義**：示範大廠如何把深度學習模型嵌進既有媒體 pipeline 並滿足 production 品質門檻，這種「模型即 pipeline 元件」的思維可直接類比到 LLM 系統。
- **今天可以做**：快速瀏覽文章中模型如何定義品質驗收標準，記下一句可套用到 LLM 評估的啟發。
- **原文標題**：How Netflix Turns Low-Fidelity Media into Production-Grade HDR with GlowNet
- `#Netflix` `#模型上線` `#媒體 AI`

## 🎯 今天的 30 分鐘學習計畫

1. 先讀 [2] Enterprise RAG Advent Calendar，把 24 天目錄抄成一張四階段（parsing → retrieval → generation 驗證 → agent 控制）檢查表，並在每格標註「我現有 pipeline 已經會 / 完全不會」。
2. 再掃 [4] agentic 框架文，整理 LangGraph 與 MCP 的角色差異筆記（誰負責 state/流程、誰負責工具介面），用一句話寫下你下一個 side project 要選哪個。
3. 最後花 10 分鐘看 [6] A/B testing 文中的 SRM check 與 power analysis 流程，寫下「如果要上線一個新 retrieval 策略，我會怎麼設計線上實驗」。

---

掃描 65 篇，收錄 14 篇。來源分布：TechOrange 科技報橘 × 2、Towards Data Science × 2、KDnuggets × 2、GitHub Blog – AI & ML × 2、Databricks Blog × 2、Analytics Vidhya × 2、Hugging Face Blog × 1、Netflix TechBlog × 1

> ⚠️ [Uber Engineering Blog](https://www.uber.com/en-US/blog/engineering/)：官方無 RSS（robots.txt 禁止 API 抓取），請人工瀏覽；同性質內容已由 Netflix / Meta / Pinterest / Airbnb 工程部落格補上。

*由 ai-data-digest 於 2026-12-02 20:32 自動產生 · 摘要引擎：Claude（claude-opus-5）*