"""第 1 步練習：切塊（Chunking）——把每日摘要的 Markdown 變成一張張「重點卡」。

怎麼做：
1. 依序完成「任務 1 → 4」，把每個 `raise NotImplementedError` 換成你的程式。
2. 每完成一個任務就跑一次測試（在 Anne 資料夾執行）：
       python -m pytest practice/test_step1.py -q
   一開始全部失敗是正常的；完成任務 1，任務 1 的測試就會變綠。
3. 卡住時先看每個任務下的「提示」；真的不行再看參考解答 airag/corpus.py。

你會處理的資料長這樣（digests/2026-11-17.md 的片段）：

    ### [多代理設計模式、反模式與製造業經驗](https://aws.amazon.com/blogs/...)
    *AWS Machine Learning Blog · 2026-11-16 · 相關度 13.57 · 必讀*

    - **內容**：AWS 整理一套實戰過的 multi-agent 設計模式…
    - **對你的意義**：明確把 multi-agent 定位成分散式系統問題…
    - **今天可以做**：讀完後製作一頁 Markdown 決策表…
    - **原文標題**：Taxonomy of multi-agent design patterns…
    - `#multi-agent` `#系統設計` `#AWS`

我們的目標：把上面這一整段變成「一個 Chunk 物件」。
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Chunk:
    """一張重點卡。這部分已經幫你寫好了，直接用就好。"""
    date: str               # 這份摘要的日期，例如 "2026-11-17"
    kind: str               # "article"（文章卡）或 "briefing"（當日重點）
    title: str
    url: str = ""
    source: str = ""        # 例如 "AWS Machine Learning Blog"
    priority: str = ""      # "must_read" / "skim" / "reference"
    summary: str = ""       # 「內容」那一行
    why: str = ""           # 「對你的意義」那一行
    action: str = ""        # 「今天可以做」那一行
    tags: tuple[str, ...] = ()


# 中文標籤 → 英文代碼（任務 2 會用到）
PRIORITY_BY_LABEL = {"必讀": "must_read", "快速瀏覽": "skim", "存參考": "reference"}

# 「- **內容**：...」裡的中文欄位名 → Chunk 的欄位名（任務 3 會用到）
FIELD_KEYS = {"內容": "summary", "對你的意義": "why", "今天可以做": "action"}


# =============================================================================
# 任務 1：認出「文章標題行」
# =============================================================================

def parse_heading(line: str) -> tuple[str, str] | None:
    """如果這一行是文章標題，回傳 (標題, 網址)；不是的話回傳 None。

    例子：
        parse_heading("### [MCP 實戰](https://example.com/a)")  →  ("MCP 實戰", "https://example.com/a")
        parse_heading("## 🔥 今日必讀（6）")                     →  None   （這是區塊標題，不是文章）
        parse_heading("- **內容**：xxx")                          →  None

    提示：
    - 用正規表示式 re.match。格式是：### 空白 [標題](網址)
    - 方括號和小括號在正規表示式裡有特殊意義，要寫成 \\[ \\] \\( \\)
    - 用「具名群組」最好讀：(?P<title>.+?) 會把那一段存成 m.group("title")
    - 參考寫法的骨架：  m = re.match(r"^###\\s+\\[(?P<title>.+?)\\]\\((?P<url>...)\\)", line)
      網址那段 ... 可以用 [^)]+  意思是「一直吃到右括號之前」
    """
    raise NotImplementedError("任務 1：請完成 parse_heading")


# =============================================================================
# 任務 2：解析「來源 · 日期 · 相關度 · 優先度」那一行
# =============================================================================

def parse_meta(line: str) -> dict | None:
    """解析標題下方那行斜體的 metadata。不是這種格式就回傳 None。

    例子：
        parse_meta("*AWS Machine Learning Blog · 2026-11-16 · 相關度 13.57 · 必讀*")
        →  {"source": "AWS Machine Learning Blog", "priority": "must_read"}

        parse_meta("*直接補上你轉職缺的能力*")  →  None   （只有一段，不是 metadata）

    提示：
    - 先確認這行是 * 開頭、* 結尾，再把頭尾的 * 去掉：line.strip().strip("*")
    - 用 " · " 切開（注意中間是「·」不是英文句點），應該剛好切出 4 段
    - 第 1 段是來源；第 4 段是「必讀 / 快速瀏覽 / 存參考」，用上面的 PRIORITY_BY_LABEL 轉成英文
    - 切出來不是 4 段，就回傳 None
    """
    raise NotImplementedError("任務 2：請完成 parse_meta")


# =============================================================================
# 任務 3：把一整份摘要切成 Chunk 清單（這一步最重要）
# =============================================================================

def parse_digest(markdown: str, date: str) -> list[Chunk]:
    """把一整份每日摘要切成 Chunk 清單：
    - 每天的「今日重點」→ 1 個 kind="briefing" 的 Chunk（title 用 f"{date} 今日重點"，內容放 summary）
    - 每張文章卡 → 1 個 kind="article" 的 Chunk

    提示（這是最經典的「逐行掃描 + 狀態機」寫法，DE 解析 log 時天天在用）：

        chunks = []
        current = None          # 目前正在收集的文章；None 代表「現在不在任何一張文章卡裡」

        for line in markdown.splitlines():
            1. 如果 parse_heading(line) 有結果 → 新文章開始了！
               先把「上一張」存進 chunks（如果有的話），再讓 current = 新的 dict
            2. 如果這行是 "## " 開頭或剛好是 "---" → 區塊結束，一樣先把 current 存起來，再設成 None
            3. 如果 current 是 None → 這行不屬於任何文章，跳過
            4. 否則，看這行是不是 metadata（parse_meta）、欄位（- **內容**：...）或標籤（`#xxx`）
               是的話就塞進 current 這個 dict

        迴圈結束後，別忘了把最後一張也存起來！（最常見的 bug）

    小技巧：
    - 「存起來」的動作會用到好幾次，可以寫成內部函式 def flush(): ...
      用 dict 收集，最後一次轉成 Chunk(date=date, kind="article", **current)，前提是 dict 的 key 跟 Chunk 欄位同名
    - 欄位行的正規表示式：r"^-\\s+\\*\\*(?P<key>.+?)\\*\\*：(?P<value>.*)$"，再用 FIELD_KEYS 對應欄位名
    - 標籤：re.findall(r"`#([^`]+)`", line) 會回傳 ["multi-agent", "系統設計", "AWS"]，記得轉成 tuple
    - 今日重點：第一個 "> " 開頭、而且不含 "⚠️" 的那一行（最下面還有一行 > ⚠️ 是警告，不要抓錯）
    """
    raise NotImplementedError("任務 3：請完成 parse_digest")


# =============================================================================
# 任務 4：讀整個資料夾，並去掉重複
# =============================================================================

def load_corpus(directory: str | Path) -> list[Chunk]:
    """讀取資料夾裡所有「YYYY-MM-DD.md」，回傳全部的 Chunk。

    兩個資料工程的眉角：
    1. 只讀檔名是日期的檔案。latest.md 跟某一天的內容完全重複，讀進來會讓每篇文章出現兩次。
    2. 同一個網址可能在連續兩天都被收錄，只保留「日期最新」的那一張。
       （briefing 沒有網址，每天一張，全部保留）

    提示：
    - Path(directory).glob("*.md") 列出所有 .md，再用 re.match(r"^\\d{4}-\\d{2}-\\d{2}\\.md$", p.name) 過濾
    - 日期可以直接從檔名拿：p.stem 就是 "2026-11-17"
    - 去重用 dict：key 是網址，value 是 Chunk；遇到同網址時比較日期，留新的
      （"2026-11-17" > "2026-11-16" 這種字串比較剛好就是日期先後，不用轉型）
    - 檔案記得用 encoding="utf-8" 讀，不然在 Windows 上中文會爆炸
    """
    raise NotImplementedError("任務 4：請完成 load_corpus")


if __name__ == "__main__":
    # 全部完成後，直接執行這個檔案看看成果：python practice/step1_corpus.py
    corpus = load_corpus(Path(__file__).resolve().parent.parent / "digests")
    articles = [c for c in corpus if c.kind == "article"]
    print(f"共 {len(corpus)} 個 chunk：文章 {len(articles)} 張、今日重點 {len(corpus) - len(articles)} 張")
    print("隨便看一張：", articles[0])
