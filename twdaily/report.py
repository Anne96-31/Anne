"""產生 Markdown 日報。"""
from datetime import timedelta, timezone

TPE = timezone(timedelta(hours=8))

GUIDE = """\
### 📘 如何解讀這份清單（新手必讀）

| 欄位 | 意義 | 怎麼看 |
|---|---|---|
| 訊號 | **低檔金叉**：DIF 在零軸下方上穿 DEM，柱狀體 OSC 由綠翻紅；**DIF翻正**：DIF 由負轉正站上零軸 | 兩者同時出現（低檔金叉+DIF翻正）通常較強 |
| 評分 | 0–7 分：訊號數×2 + 站上月線 + 爆量(量比≥1.5) + RSI 40–65 未過熱 + OSC 連續放大 | 分數高代表「確認條件」多，不代表一定會漲 |
| 區間位置 | 收盤價在近 120 日高低區間的位置，0% = 最低、100% = 最高 | 越低越接近「低檔」，但也可能是弱勢股 |
| 量比 | 今日成交量 ÷ 前 20 日均量 | ≥1.5 代表有資金進場，<0.8 代表觀望 |
| 均額(百萬) | 近 20 日平均成交金額 | 越大流動性越好，新手建議優先挑 >1 億 |

**分析師提醒**：MACD 是落後指標，盤整時容易反覆金叉死叉。實務上建議搭配：
1. **基本面**：月營收年增、毛利率趨勢、EPS 是否成長（公開資訊觀測站查詢）
2. **籌碼面**：外資、投信是否同步買超；融資是否過度增加
3. **大盤環境**：加權指數本身的 MACD 方向、費半與台積電 ADR 走勢
4. **風險控管**：先設停損（例如跌破金叉當天低點或月線），單一個股不超過資金 10–20%
"""

DISCLAIMER = (
    "> ⚠️ 本報告由程式依公開資料自動產生，僅供學習與研究參考，不構成任何投資建議。"
    "技術訊號不保證未來報酬，投資前請自行判斷並承擔風險。"
)


def _fmt_pct(v):
    if v is None:
        return "—"
    arrow = "🔺" if v > 0 else ("🔻" if v < 0 else "▫️")
    return f"{arrow} {v:+.2f}%"


def _dashboard(rows):
    if not rows:
        return "_（今日無法取得市場數據）_\n"
    lines = ["| 指標 | 最新 | 日漲跌 | 5日漲跌 | 資料日 |", "|---|---:|---:|---:|---|"]
    for r in rows:
        lines.append(f"| {r['name']} | {r['last']:,.2f} | {_fmt_pct(r['d1'])} | {_fmt_pct(r['d5'])} | {r['date']} |")
    return "\n".join(lines) + "\n"


def _institutional(rows):
    if not rows:
        return "_（今日三大法人資料尚未公布或無法取得）_\n"
    lines = ["| 法人 | 買進(億) | 賣出(億) | 買賣超(億) |", "|---|---:|---:|---:|"]
    for r in rows:
        net = f"**{r['net']:+,.2f}**" if "合計" in r["name"] else f"{r['net']:+,.2f}"
        lines.append(f"| {r['name']} | {r['buy']:,.2f} | {r['sell']:,.2f} | {net} |")
    return "\n".join(lines) + "\n"


MARGIN_HINT = (
    "> 💡 **怎麼看融資**：融資是散戶借錢買股。指數跌、融資卻增加＝散戶逆勢攤平，籌碼變亂，"
    "反彈容易遇賣壓；指數跌、融資大減＝斷頭或主動去槓桿，賣壓宣洩後籌碼反而變乾淨。"
    "融券增加代表看空的人變多，但券多也可能在上漲時引發軋空。\n"
)


AFTER_CLOSE = """\
本日報在早上產生，內容是**前一個交易日**的資料。今天收盤（13:30）後，花 10 分鐘看**一篇**「台股收盤」新聞，抓三件事寫進當天的總結：

| # | 看什麼 | 為什麼重要 |
|---|---|---|
| 1 | **開盤與盤中走勢**：開高或開低？盤中有沒有翻紅或翻黑？ | 開低走高＝利空不跌，買盤轉強；開高走低＝利多不漲，要小心 |
| 2 | **漲跌家數**：上漲幾家、下跌幾家 | 指數小漲但多數股票上漲＝市場其實轉強，只是權值股拖累；反之＝只有少數股票在撐 |
| 3 | **誰領漲、誰拖累**：哪些類股或權值股影響最大 | 找出今天的「主因」，例如台積電一檔就占了大部分點數 |

🔗 快速入口：[Google 新聞「台股收盤」](https://news.google.com/search?q=%E5%8F%B0%E8%82%A1%E6%94%B6%E7%9B%A4&hl=zh-TW&gl=TW&ceid=TW:zh-Hant)｜[Yahoo 股市（漲跌家數）](https://tw.stock.yahoo.com/)｜[鉅亨網台股新聞](https://news.cnyes.com/news/cat/tw_stock)｜[證交所（官方數字）](https://www.twse.com.tw/)

判斷主因的小原則：前一晚美股發生的事通常是主因，盤中新聞多半是次因；至少兩家媒體說法一致、且法人與融資數字支持，才寫成主因；分清楚**事件**（已發生）、**傳言**（未證實）、**解讀**（某人的看法）。
"""


def _margin(margin):
    if not margin:
        return "_（融資融券資料尚未公布或無法取得）_\n"
    lines = ["| 市場 | 項目 | 餘額 | 增減 |", "|---|---|---:|---:|"]
    for mkt, items in margin.items():
        for name, (bal, chg) in items.items():
            fmt = ",.2f" if "億" in name else ",.0f"
            lines.append(f"| {mkt} | {name} | {bal:{fmt}} | {chg:+{fmt}} |")
    return "\n".join(lines) + "\n\n" + MARGIN_HINT


def _picks(df, limit):
    if df is None or df.empty:
        return "_今日沒有符合「低檔翻揚、MACD 轉正」條件的個股。_\n"
    lines = [
        "| # | 代號 | 名稱 | 市場 | 產業 | 收盤 | 漲跌 | 訊號 | 評分 | 區間位置 | 量比 | RSI | 站上月線 | 均額(百萬) |",
        "|---:|---|---|---|---|---:|---:|---|:---:|---:|---:|---:|:---:|---:|",
    ]
    for i, r in enumerate(df.head(limit).itertuples(), 1):
        lines.append(
            f"| {i} | {r.code} | {r.name} | {r.market} | {r.industry} | {r.close:,.2f} | {r.chg_pct:+.2f}% "
            f"| {r.signals} | {'⭐' * min(r.score, 7)} {r.score} | {r.range_pos:.0f}% | {r.vol_ratio:.2f} "
            f"| {r.rsi14:.0f} | {'✅' if r.above_ma20 else '—'} | {r.avg_value_m:,.0f} |"
        )
    return "\n".join(lines) + "\n"


def _industry_summary(df):
    if df is None or df.empty:
        return ""
    counts = df["industry"].value_counts().head(8)
    parts = [f"{k}（{v}）" for k, v in counts.items()]
    return "**訊號集中產業**：" + "、".join(parts) + "\n\n> 若同一產業多檔同時翻揚，可能代表類股輪動資金進駐，值得進一步研究該產業的基本面催化劑。\n"


def _news(sections):
    out = []
    for title, items in sections:
        out.append(f"### {title}\n")
        if not items:
            out.append("_（暫無新聞）_\n")
            continue
        for it in items:
            t = it["time"].astimezone(TPE).strftime("%m/%d %H:%M") if it["time"] else ""
            src = f" — {it['source']}" if it["source"] else ""
            out.append(f"- [{it['title']}]({it['link']}){src} `{t}`")
        out.append("")
    return "\n".join(out) + "\n"


def build(report_date, data_date, dashboard, institutional, picks, news, scanned, limit=40,
          margin=None):
    n = 0 if picks is None else len(picks)
    parts = [
        f"# 📈 台股每日投資日報 — {report_date}\n",
        f"價格資料日：**{data_date}**｜掃描 {scanned} 檔高流動性上市櫃股票｜入選 **{n}** 檔\n",
        DISCLAIMER + "\n",
        "## 1. 市場儀表板（台股 × 國際）\n",
        _dashboard(dashboard),
        "## 2. 籌碼：三大法人與融資融券\n",
        "### 三大法人買賣超（上市）\n",
        _institutional(institutional),
        "### 融資融券餘額\n",
        _margin(margin),
        "## 3. 🎯 從低檔翻揚・MACD 轉正個股\n",
        "依評分高到低排序（同分時依成交金額）。\n",
        _picks(picks, limit),
        _industry_summary(picks),
        GUIDE,
        "## 4. 📰 每日必看：投資趨勢・產業資訊・國際新聞\n",
        _news(news),
        "## 5. ⏱️ 收盤後 10 分鐘：知道今天發生什麼\n",
        AFTER_CLOSE,
        "## 6. ✅ 每日盤後檢查清單\n",
        "- [ ] 加權指數與櫃買指數今天是漲是跌？量能是放大還是萎縮？\n"
        "- [ ] 外資、投信今天站在買方還是賣方？連續幾天？\n"
        "- [ ] 費半、台積電 ADR、那斯達克昨晚表現如何？（影響明天開盤）\n"
        "- [ ] 美元/新台幣：台幣升值通常有利外資匯入、貶值則相反\n"
        "- [ ] 今日入選股中，哪些產業重複出現？是否有新聞催化？\n"
        "- [ ] 挑 1–2 檔加入觀察名單，查它的月營收與法人籌碼，寫下進場理由與停損點\n",
    ]
    return "\n".join(parts)
