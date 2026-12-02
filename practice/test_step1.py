"""第 1 步的自動檢查。執行方式（在 Anne 資料夾）：

    python -m pytest practice/test_step1.py -q          # 全部任務
    python -m pytest practice/test_step1.py -q -k 任務1  # 只檢查任務 1

看到 NotImplementedError 代表那個任務還沒寫；看到 AssertionError 代表寫了但結果不對，
錯誤訊息會告訴你「期望的值」和「你回傳的值」差在哪。
"""

from pathlib import Path

import pytest

from practice.step1_corpus import Chunk, load_corpus, parse_digest, parse_heading, parse_meta

REPO = Path(__file__).resolve().parent.parent

SAMPLE = """# AI & Data 每日摘要 2026-11-17（二）

> 今天的重點是 Agent 與 RAG 評估。

## 🔥 今日必讀（2）

*直接補上你轉職缺的能力*

### [MoEngage 用 MCP 打造行銷 agent](https://example.com/moengage)
*AWS Machine Learning Blog · 2026-11-16 · 相關度 10.27 · 必讀*

- **內容**：把既有 API 包成 MCP tools，維持多租戶資料隔離。
- **對你的意義**：既有 API → MCP tool → agent。
- **今天可以做**：寫一份 MCP tool schema 草稿。
- **原文標題**：How MoEngage built agentic customer engagement
- `#MCP` `#Agent` `#多租戶`

### [本地 LLM 的 RAG 評估](https://example.com/local-rag)
*Towards Data Science · 2026-11-16 · 相關度 8.76 · 必讀*

- **內容**：比較五種設定的檢索與回答品質。
- `#RAG` `#評估`

## 👀 值得快速瀏覽（1）

*掃過標題與重點即可*

### [Spark 與 Flink 怎麼選](https://example.com/spark-flink)
*Databricks Blog · 2026-11-15 · 相關度 7.1 · 快速瀏覽*

- **內容**：多數團隊選 Spark 較合適。

## 🎯 今天的 30 分鐘學習計畫

1. 讀 [1]。

---

> ⚠️ [Uber Engineering Blog](https://example.com/uber)：官方無 RSS
"""


# ---------------------------------------------------------------- 任務 1

def test_任務1_認得文章標題():
    assert parse_heading("### [MCP 實戰](https://example.com/a)") == ("MCP 實戰", "https://example.com/a")


def test_任務1_標題裡有特殊符號也沒問題():
    line = "### [Agent 的 recall：用捕捉再捕捉法估計](https://x.com/p?a=1&b=2)"
    assert parse_heading(line) == ("Agent 的 recall：用捕捉再捕捉法估計", "https://x.com/p?a=1&b=2")


@pytest.mark.parametrize("line", ["## 🔥 今日必讀（6）", "- **內容**：xxx", "", "# 標題"])
def test_任務1_不是文章標題就回傳None(line):
    assert parse_heading(line) is None


# ---------------------------------------------------------------- 任務 2

def test_任務2_解析來源與優先度():
    meta = parse_meta("*AWS Machine Learning Blog · 2026-11-16 · 相關度 13.57 · 必讀*")
    assert meta is not None, "這行是 metadata，不應該回傳 None"
    assert meta["source"] == "AWS Machine Learning Blog"
    assert meta["priority"] == "must_read"


@pytest.mark.parametrize("label, code", [("必讀", "must_read"), ("快速瀏覽", "skim"), ("存參考", "reference")])
def test_任務2_三種優先度都要轉換(label, code):
    assert parse_meta(f"*某來源 · 2026-11-16 · 相關度 7.0 · {label}*")["priority"] == code


@pytest.mark.parametrize("line", ["*直接補上你轉職缺的能力*", "- **內容**：xxx", ""])
def test_任務2_不是metadata就回傳None(line):
    assert parse_meta(line) is None


# ---------------------------------------------------------------- 任務 3

def test_任務3_切出正確數量的chunk():
    chunks = parse_digest(SAMPLE, "2026-11-17")
    kinds = [c.kind for c in chunks]
    assert kinds.count("article") == 3, f"應該有 3 張文章卡，你切出 {kinds.count('article')} 張"
    assert kinds.count("briefing") == 1, "應該有 1 張今日重點"


def test_任務3_文章卡的每個欄位都正確():
    moe = next(c for c in parse_digest(SAMPLE, "2026-11-17") if "MoEngage" in c.title)
    assert moe == Chunk(
        date="2026-11-17", kind="article", title="MoEngage 用 MCP 打造行銷 agent",
        url="https://example.com/moengage", source="AWS Machine Learning Blog", priority="must_read",
        summary="把既有 API 包成 MCP tools，維持多租戶資料隔離。",
        why="既有 API → MCP tool → agent。", action="寫一份 MCP tool schema 草稿。",
        tags=("MCP", "Agent", "多租戶"),
    )


def test_任務3_最後一張卡沒有被漏掉():
    titles = [c.title for c in parse_digest(SAMPLE, "2026-11-17")]
    assert "Spark 與 Flink 怎麼選" in titles, "迴圈結束後要記得把最後一張文章存起來（flush）"


def test_任務3_欄位不會串到下一張卡():
    local = next(c for c in parse_digest(SAMPLE, "2026-11-17") if "本地 LLM" in c.title)
    assert local.why == "" and local.action == "", "這張卡沒有「對你的意義」，不應該沿用上一張的內容"
    assert local.tags == ("RAG", "評估")


def test_任務3_今日重點抓對行():
    briefing = next(c for c in parse_digest(SAMPLE, "2026-11-17") if c.kind == "briefing")
    assert briefing.summary == "今天的重點是 Agent 與 RAG 評估。", "不要抓到最下面那行 > ⚠️ 警告"
    assert briefing.title == "2026-11-17 今日重點"


# ---------------------------------------------------------------- 任務 4

def test_任務4_只讀日期檔名並去除重複(tmp_path):
    (tmp_path / "2026-11-16.md").write_text(SAMPLE, encoding="utf-8")
    (tmp_path / "2026-11-17.md").write_text(SAMPLE, encoding="utf-8")
    (tmp_path / "latest.md").write_text(SAMPLE, encoding="utf-8")       # 不該被讀
    (tmp_path / "state.json").write_text("{}", encoding="utf-8")        # 不該被讀
    corpus = load_corpus(tmp_path)
    articles = [c for c in corpus if c.kind == "article"]
    assert len(articles) == 3, f"兩天收錄同樣 3 篇，去重後應剩 3 篇，你有 {len(articles)} 篇"
    assert all(c.date == "2026-11-17" for c in articles), "重複時要保留日期最新的那張"
    assert sum(c.kind == "briefing" for c in corpus) == 2, "今日重點每天一張，兩天應該有 2 張"


def test_任務4_真實資料和參考解答切出一樣的數量():
    from airag.corpus import load_corpus as reference_load
    corpus_dir = REPO / "airag" / "eval" / "corpus"
    mine = load_corpus(corpus_dir)
    ref = reference_load(corpus_dir)
    assert len(mine) == len(ref), f"參考解答切出 {len(ref)} 個 chunk，你切出 {len(mine)} 個"
    assert {c.url for c in mine if c.url} == {c.url for c in ref if c.url}
