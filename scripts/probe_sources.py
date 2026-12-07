"""臨時：探測櫃買指數與融資餘額的資料來源格式（確認後刪除）。"""
import json
import requests

H = {"User-Agent": "Mozilla/5.0 (twdaily report bot)"}
URLS = [
    "https://www.tpex.org.tw/www/zh-tw/indexInfo/inx?response=json&date=2026/11/01",
    "https://www.tpex.org.tw/www/zh-tw/indexInfo/inx?response=json&date=115/11/01",
    "https://www.tpex.org.tw/www/zh-tw/indexInfo/inx?response=json&date=20261101",
    "https://www.tpex.org.tw/www/zh-tw/margin/balance?response=json&date=2026/12/04",
    "https://www.tpex.org.tw/www/zh-tw/margin/balance?response=json&date=115/12/04",
    "https://www.tpex.org.tw/www/zh-tw/margin/balance?response=json&date=20261204",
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
        print(f"=== {u}\n{r.status_code} {t[:600]}\n")
    except Exception as e:  # noqa: BLE001
        print(f"=== {u}\nERR {e}\n")
