"""臨時：探測櫃買指數與融資餘額的資料來源格式（確認後刪除）。"""
import json
import requests

H = {"User-Agent": "Mozilla/5.0 (twdaily report bot)"}
URLS = [
    "https://www.tpex.org.tw/openapi/v1/tpex_index",
    "https://www.tpex.org.tw/openapi/v1/tpex_mainborad_highlight",
    "https://www.tpex.org.tw/openapi/v1/tpex_mainboard_margin_balance",
    "https://www.tpex.org.tw/www/zh-tw/afterTrading/marketStat?response=json",
    "https://www.tpex.org.tw/www/zh-tw/indexInfo/inx?response=json",
    "https://www.tpex.org.tw/www/zh-tw/margin/balance?response=json",
    "https://www.tpex.org.tw/www/zh-tw/margin/sumBal?response=json",
    "https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?response=json&selectType=MS&date=20261204",
    "https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?response=json&date=20261204",
]
for u in URLS:
    try:
        r = requests.get(u, headers=H, timeout=30)
        t = r.text
        try:
            j = r.json()
            if isinstance(j, list):
                t = f"LIST len={len(j)} first={json.dumps(j[:2], ensure_ascii=False)} last={json.dumps(j[-1:], ensure_ascii=False)}"
            else:
                t = json.dumps(j, ensure_ascii=False)
        except ValueError:
            pass
        print(f"=== {u}\n{r.status_code} {t[:2500]}\n")
    except Exception as e:  # noqa: BLE001
        print(f"=== {u}\nERR {e}\n")
