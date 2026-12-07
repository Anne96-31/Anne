"""臨時：用真實資料驗證櫃買指數與融資融券（確認後刪除）。"""
import pandas as pd
from twdaily import data, report

for d in ("2026-12-07", "2026-12-04", "2026-12-01"):
    print(d, data.load_tpex_index(d))
m = data.load_margin("2026-12-07")
print(m)
print(report.build("2026-12-08", "2026-12-07", [data.load_tpex_index("2026-12-07")], None,
                   pd.DataFrame(), {}, 0, margin=m).split("## 3.")[0])
