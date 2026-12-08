"""臨時：用真實資料驗證加權指數與成交金額（確認後刪除）。"""
from twdaily import data
from twdaily.__main__ import merge_taiwan_rows
from twdaily.report import _dashboard

for d in ("2026-12-08", "2026-12-04", "2026-12-01"):
    rows = merge_taiwan_rows([], data.load_twse_market(d), data.load_tpex_index(d))
    print(d); print(_dashboard(rows))
