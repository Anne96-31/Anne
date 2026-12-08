"""執行：python -m twdaily [--top 800] [--out reports]"""
import argparse
import json
import logging
from datetime import datetime
from pathlib import Path

import pandas as pd

from . import data, market, news, report, screener

log = logging.getLogger("twdaily")


def build_summary(report_date, data_date, dashboard, institutional, picks_df, top=5):
    """日報重點數字，供 Notion 資料庫欄位使用。"""
    twii = next((r for r in dashboard if r["name"] == "台股加權指數"), None)
    foreign = next((r for r in institutional or [] if r["name"].startswith("外資")), None)
    top_picks = [] if picks_df.empty else [
        f"{r.code} {r.name}（{r.score}分）" for r in picks_df.head(top).itertuples()
    ]
    return {
        "report_date": report_date,
        "data_date": data_date,
        "picks": int(len(picks_df)),
        "twii": round(twii["last"], 2) if twii else None,
        "twii_d1": round(twii["d1"], 2) if twii else None,
        "foreign_net": round(foreign["net"], 2) if foreign else None,
        "top_picks": top_picks,
        "industries": [] if picks_df.empty else picks_df["industry"].value_counts().head(3).index.tolist(),
    }


def merge_taiwan_rows(dashboard, twse_rows, tpex_row):
    """用證交所／櫃買中心的資料取代 Yahoo 的加權指數，並依序放入成交金額、櫃買指數。"""
    taiwan = [r for r in twse_rows if r]
    if not any(r["name"] == "台股加權指數" for r in taiwan):
        taiwan = [r for r in dashboard if r["name"] == "台股加權指數"] + taiwan
    if tpex_row:
        taiwan.insert(1 if taiwan and taiwan[0]["name"] == "台股加權指數" else 0, tpex_row)
    return taiwan + [r for r in dashboard if r["name"] != "台股加權指數"]


def run(top_n: int, out_dir: Path):
    today = datetime.now(report.TPE)
    log.info("載入股票清單…")
    universe = data.load_universe(top_n)
    industries = data.load_industries()
    log.info("下載 %d 檔日線…", len(universe))
    prices = data.load_prices(universe["symbol"].tolist())

    picks, data_dates = [], []
    for row in universe.itertuples():
        df = prices.get(row.symbol)
        if df is None:
            continue
        data_dates.append(df.index[-1])
        res = screener.evaluate(df)
        if res:
            res.update(code=row.code, name=row.name, market=row.market,
                       industry=industries.get(row.code, "—"), value=row.value)
            picks.append(res)
    picks_df = pd.DataFrame(picks)
    if not picks_df.empty:
        picks_df = picks_df.sort_values(["score", "value"], ascending=False).reset_index(drop=True)
    data_date = max(data_dates).strftime("%Y-%m-%d") if data_dates else "N/A"

    log.info("市場儀表板、三大法人、新聞…")
    dashboard = market.load_dashboard()
    institutional = data.load_institutional(data_date.replace("-", "")) if data_dates else None
    margin = data.load_margin(data_date) if data_dates else None
    if data_dates:
        dashboard = merge_taiwan_rows(dashboard, data.load_twse_market(data_date),
                                      data.load_tpex_index(data_date))
    headlines = news.load_news()

    md = report.build(today.strftime("%Y-%m-%d"), data_date, dashboard, institutional,
                      picks_df, headlines, scanned=len(prices), margin=margin)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{today:%Y-%m-%d}.md"
    path.write_text(md, encoding="utf-8")
    (out_dir / "latest.md").write_text(md, encoding="utf-8")
    if not picks_df.empty:
        picks_df.to_csv(out_dir / f"{today:%Y-%m-%d}-picks.csv", index=False, encoding="utf-8-sig")
    summary = build_summary(today.strftime("%Y-%m-%d"), data_date, dashboard, institutional, picks_df)
    (out_dir / "latest.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("完成：%s（入選 %d 檔）", path, len(picks_df))
    return path


def main():
    parser = argparse.ArgumentParser(description="台股每日投資日報")
    parser.add_argument("--top", type=int, default=800, help="依成交金額掃描前 N 檔（預設 800）")
    parser.add_argument("--out", type=Path, default=Path("reports"))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    run(args.top, args.out)


if __name__ == "__main__":
    main()
