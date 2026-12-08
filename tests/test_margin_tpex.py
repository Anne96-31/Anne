"""櫃買指數與融資融券解析（樣本取自 2026-12 證交所／櫃買中心實際回應）。"""
import pandas as pd
import pytest

from twdaily import data, report

DEC = [["2026/12/01", "305.59", "321.41", "305.59", "317.46", "14.37"],
       ["2026/12/02", "320.28", "329.05", "307.84", "310.92", "-6.54"],
       ["2026/12/03", "311.59", "324.94", "311.59", "324.92", "14.00"],
       ["2026/12/04", "326.04", "330.44", "317.67", "317.90", "-7.02"],
       ["2026/12/07", "315.46", "315.46", "297.17", "300.13", "-17.77"]]
NOV_TAIL = [["2026/11/30", "300.00", "305.00", "299.00", "303.09", "1.00"]]


def test_tpex_index_uses_previous_month_for_5day_change():
    row = data.parse_tpex_index(DEC + NOV_TAIL, "2026-12-07")
    assert row["name"] == "櫃買指數" and row["date"] == "12/07"
    assert row["last"] == pytest.approx(300.13)
    assert row["d1"] == pytest.approx((300.13 / 317.90 - 1) * 100)
    assert row["d5"] == pytest.approx((300.13 / 303.09 - 1) * 100)


def test_tpex_index_ignores_days_after_data_date_and_short_history():
    row = data.parse_tpex_index(DEC, "2026-12-04")
    assert row["last"] == pytest.approx(317.90) and row["d5"] is None
    assert data.parse_tpex_index(DEC[:1], "2026-12-01") is None


def test_twse_margin():
    payload = {"stat": "OK", "tables": [{"fields": ["項目", "買進", "賣出", "現金(券)償還", "前日餘額", "今日餘額"],
        "data": [["融資(交易單位)", "384,184", "493,367", "6,191", "8,595,096", "8,479,722"],
                 ["融券(交易單位)", "20,316", "26,910", "1,532", "206,446", "211,508"],
                 ["融資金額(仟元)", "26,230,236", "26,749,543", "391,562", "437,891,989", "436,981,120"]]}, {}]}
    m = data.parse_twse_margin(payload)
    assert list(m) == ["融資金額(億)", "融資(張)", "融券(張)"]
    assert m["融資金額(億)"][0] == pytest.approx(4369.8112)
    assert m["融資金額(億)"][1] == pytest.approx(-9.10869)
    assert m["融資(張)"] == (8479722, -115374)
    assert m["融券(張)"] == (211508, 5062)
    assert data.parse_twse_margin({"stat": "很抱歉，沒有符合條件的資料!"}) is None


def test_tpex_margin_sums_all_securities():
    fields = ["代號", "名稱", "前資餘額(張)", "資買", "資賣", "現償", "資餘額", "資屬證金", "資使用率(%)", "資限額",
              "前券餘額(張)", "券賣", "券買", "券償", "券餘額", "券屬證金", "券使用率(%)", "券限額", "資券相抵(張)", "備註"]
    rows = [["00411A", "x", "24,208", "147", "420", "0", "23,935", "99", "19.94", "120,019",
             "12", "0", "10", "0", "2", "0", "0.0", "120,019", "0", ""],
            ["9962", "有益", "446", "22", "0", "0", "468", "0", "2.07", "22,555",
             "0", "0", "0", "0", "0", "0", "0.0", "22,555", "0", ""]]
    m = data.parse_tpex_margin({"tables": [{"fields": fields, "data": rows}]})
    assert m["融資(張)"] == (24403, 24403 - 24654)
    assert m["融券(張)"] == (2, -10)


def test_report_shows_margin_and_blank_5day():
    dash = [{"name": "櫃買指數", "last": 300.13, "d1": -5.59, "d5": None, "date": "12/07"}]
    margin = {"上市": {"融資金額(億)": (4369.81, -9.11)}, "上櫃": {"融資(張)": (24403.0, -251.0)}}
    md = report.build("2026-12-08", "2026-12-07", dash, None, pd.DataFrame(), {}, scanned=0, margin=margin)
    assert "| 櫃買指數 | 300.13 | 🔻 -5.59% | — | 12/07 |" in md
    assert "| 上市 | 融資金額(億) | 4,369.81 | -9.11 |" in md
    assert "| 上櫃 | 融資(張) | 24,403 | -251 |" in md
    assert "融資融券資料尚未公布" in report.build("d", "d", [], None, pd.DataFrame(), {}, 0)


# 證交所 FMTQIK 實際回應（2026-12）
FMTQIK = [["115/12/01", "12,604,360,605", "1,042,833,122,430", "4,524,685", "41,540.04", "420.49"],
          ["115/12/02", "12,388,029,881", "1,022,452,984,539", "4,783,403", "41,252.01", "-288.03"],
          ["115/12/03", "10,118,164,570", "783,412,230,305", "3,662,339", "42,043.09", "791.08"],
          ["115/12/04", "10,774,189,769", "883,371,748,830", "4,398,910", "40,963.46", "-1,079.63"],
          ["115/12/07", "11,237,020,272", "691,408,209,105", "4,599,374", "38,886.28", "-2,077.18"]]
NOV = [["115/11/28", "9,000,000,000", "800,000,000,000", "4,000,000", "41,119.55", "100.00"]]


def test_twse_market_index_and_turnover():
    twii, value = data.parse_twse_market(NOV + FMTQIK, "2026-12-07")
    assert twii["name"] == "台股加權指數" and twii["date"] == "12/07"
    assert twii["last"] == pytest.approx(38886.28)
    assert twii["d1"] == pytest.approx(-5.0705, abs=1e-3)
    assert twii["d5"] == pytest.approx((38886.28 / 41119.55 - 1) * 100)
    assert value["name"] == "上市成交金額(億，含零股盤後)"
    assert value["last"] == pytest.approx(6914.08, abs=0.01)
    assert value["d1"] == pytest.approx((691408209105 / 883371748830 - 1) * 100)


def test_twse_market_stops_at_data_date_and_handles_bad_rows():
    twii, _ = data.parse_twse_market(FMTQIK + [["合計", "", "", "", "", ""]], "2026-12-04")
    assert twii["last"] == pytest.approx(40963.46) and twii["d5"] is None
    assert data.parse_twse_market(FMTQIK[:1], "2026-12-01") == []


def test_merge_taiwan_rows_replaces_yahoo_twii():
    from twdaily.__main__ import merge_taiwan_rows
    yahoo = [{"name": "台股加權指數", "last": 40963.46}, {"name": "費城半導體", "last": 1.0}]
    twse = [{"name": "台股加權指數", "last": 38886.28}, {"name": "上市成交金額(億)", "last": 6914.08}]
    tpex = {"name": "櫃買指數", "last": 300.13}
    names = [r["name"] for r in merge_taiwan_rows(yahoo, twse, tpex)]
    assert names == ["台股加權指數", "櫃買指數", "上市成交金額(億)", "費城半導體"]
    assert merge_taiwan_rows(yahoo, twse, tpex)[0]["last"] == 38886.28
    # 證交所抓不到時保留 Yahoo 的加權指數
    assert [r["name"] for r in merge_taiwan_rows(yahoo, [], tpex)] == ["台股加權指數", "櫃買指數", "費城半導體"]
    assert [r["name"] for r in merge_taiwan_rows([], [], None)] == []


def test_report_has_after_close_routine():
    md = report.build("d", "d", [], None, pd.DataFrame(), {}, 0)
    assert "## 5. ⏱️ 收盤後 10 分鐘" in md and "## 6. ✅ 每日盤後檢查清單" in md
    assert "漲跌家數" in md and "news.google.com/search?q=" in md
