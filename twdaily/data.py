"""資料抓取：上市櫃股票清單、產業別、日線價格、三大法人、櫃買指數、融資融券。"""
import logging
import time

import pandas as pd
import requests

log = logging.getLogger(__name__)
HEADERS = {"User-Agent": "Mozilla/5.0 (twdaily report bot)"}

TWSE_DAY_ALL = "https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL"
TPEX_DAY_ALL = "https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes"
TWSE_COMPANY = "https://openapi.twse.com.tw/v1/opendata/t187ap03_L"
TPEX_COMPANY = "https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_O"
TWSE_INSTITUTIONAL = "https://www.twse.com.tw/rwd/zh/fund/BFI82U"
TWSE_MARGIN = "https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN"
TPEX_MARGIN = "https://www.tpex.org.tw/www/zh-tw/margin/balance"
TPEX_INDEX = "https://www.tpex.org.tw/www/zh-tw/indexInfo/inx"
TWSE_MARKET = "https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK"

INDUSTRY = {
    "01": "水泥", "02": "食品", "03": "塑膠", "04": "紡織纖維", "05": "電機機械",
    "06": "電器電纜", "08": "玻璃陶瓷", "09": "造紙", "10": "鋼鐵", "11": "橡膠",
    "12": "汽車", "14": "建材營造", "15": "航運", "16": "觀光餐旅", "17": "金融保險",
    "18": "貿易百貨", "19": "綜合", "20": "其他", "21": "化學", "22": "生技醫療",
    "23": "油電燃氣", "24": "半導體", "25": "電腦週邊", "26": "光電", "27": "通信網路",
    "28": "電子零組件", "29": "電子通路", "30": "資訊服務", "31": "其他電子",
    "32": "文化創意", "33": "農業科技", "34": "電子商務", "35": "綠能環保",
    "36": "數位雲端", "37": "運動休閒", "38": "居家生活",
}

# 開放資料抓不到時的備援清單（大型權值股與熱門股）
FALLBACK = {
    "2330": "台積電", "2317": "鴻海", "2454": "聯發科", "2308": "台達電", "2382": "廣達",
    "2412": "中華電", "2881": "富邦金", "2882": "國泰金", "2891": "中信金", "3711": "日月光投控",
    "2303": "聯電", "2886": "兆豐金", "2357": "華碩", "3231": "緯創", "2345": "智邦",
    "6669": "緯穎", "2884": "玉山金", "2892": "第一金", "1216": "統一", "2002": "中鋼",
    "1303": "南亞", "1301": "台塑", "2603": "長榮", "2609": "陽明", "2615": "萬海",
    "3008": "大立光", "2379": "瑞昱", "3034": "聯詠", "2395": "研華", "4938": "和碩",
    "2301": "光寶科", "3017": "奇鋐", "2376": "技嘉", "2356": "英業達", "2327": "國巨",
    "3037": "欣興", "2408": "南亞科", "2344": "華邦電", "3443": "創意", "3661": "世芯-KY",
    "5269": "祥碩", "2207": "和泰車", "1101": "台泥", "2912": "統一超", "5880": "合庫金",
    "2880": "華南金", "2885": "元大金", "2887": "台新金", "2890": "永豐金", "1590": "亞德客-KY",
}


def _get_json(url, params=None, retries=3):
    for i in range(retries):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:  # noqa: BLE001 - 公開資料源偶有不穩，重試即可
            log.warning("GET %s failed (%s), retry %d", url, e, i + 1)
            time.sleep(2 ** i)
    return None


def _num(v):
    try:
        return float(str(v).replace(",", ""))
    except ValueError:
        return 0.0


def _pick(row, *keys):
    for k in keys:
        if k in row and row[k] not in (None, ""):
            return row[k]
    return None


def load_universe(top_n: int = 800) -> pd.DataFrame:
    """回傳欄位 code, name, market, symbol, value 的股票清單，依當日成交金額取前 top_n 檔。"""
    rows = []
    for item in _get_json(TWSE_DAY_ALL) or []:
        code = str(_pick(item, "Code") or "")
        rows.append({"code": code, "name": _pick(item, "Name"), "market": "上市",
                     "symbol": f"{code}.TW", "value": _num(_pick(item, "TradeValue") or 0)})
    for item in _get_json(TPEX_DAY_ALL) or []:
        code = str(_pick(item, "SecuritiesCompanyCode", "Code") or "")
        rows.append({"code": code, "name": _pick(item, "CompanyName", "Name"), "market": "上櫃",
                     "symbol": f"{code}.TWO",
                     "value": _num(_pick(item, "TransactionAmount", "TradeValue") or 0)})

    df = pd.DataFrame(rows)
    if df.empty:
        log.warning("開放資料無法取得，改用備援清單")
        return pd.DataFrame([{"code": c, "name": n, "market": "上市", "symbol": f"{c}.TW", "value": 0}
                             for c, n in FALLBACK.items()])
    # 只保留一般股票：4 碼數字且非 00 開頭（排除 ETF、權證、特別股）
    df = df[df["code"].str.fullmatch(r"[1-9]\d{3}")]
    return df.sort_values("value", ascending=False).head(top_n).reset_index(drop=True)


def load_industries() -> dict:
    """股票代號 -> 產業別中文名稱。"""
    result = {}
    for url in (TWSE_COMPANY, TPEX_COMPANY):
        for item in _get_json(url) or []:
            code = _pick(item, "公司代號", "SecuritiesCompanyCode")
            ind = _pick(item, "產業別", "SecuritiesIndustryCode")
            if code and ind:
                ind = str(ind).zfill(2)
                result[str(code)] = INDUSTRY.get(ind, ind)
    return result


def load_prices(symbols, period="9mo", chunk=100) -> dict:
    """回傳 symbol -> DataFrame(Close, Volume)。"""
    import yfinance as yf

    out = {}
    for i in range(0, len(symbols), chunk):
        batch = list(symbols[i:i + chunk])
        try:
            data = yf.download(batch, period=period, interval="1d", group_by="ticker",
                               auto_adjust=True, threads=True, progress=False)
        except Exception as e:  # noqa: BLE001
            log.warning("yfinance batch %d failed: %s", i, e)
            continue
        for sym in batch:
            try:
                sub = data[sym] if isinstance(data.columns, pd.MultiIndex) else data
                sub = sub[["Close", "Volume"]].dropna(subset=["Close"])
                if not sub.empty:
                    out[sym] = sub
            except KeyError:
                continue
        time.sleep(1)
    return out


def load_institutional(date_str: str):
    """三大法人買賣金額（上市）。date_str: YYYYMMDD。回傳 list[dict] 或 None。"""
    data = _get_json(TWSE_INSTITUTIONAL, {"response": "json", "dayDate": date_str, "type": "day"})
    if not data or data.get("stat") != "OK":
        return None
    rows = []
    for r in data.get("data", []):
        rows.append({"name": r[0], "buy": _num(r[1]) / 1e8, "sell": _num(r[2]) / 1e8,
                     "net": _num(r[3]) / 1e8})
    return rows


def _table(data):
    """證交所／櫃買中心新版網站 JSON 的第一個資料表。"""
    for t in (data or {}).get("tables") or []:
        if t and t.get("data"):
            return t
    return None


def parse_tpex_index(rows, date_str):
    """rows: [[YYYY/MM/DD, 開, 高, 低, 收, 漲跌], ...]；回傳儀表板格式的一列或 None。"""
    target = date_str.replace("-", "/")
    closes = sorted((r[0], _num(r[4])) for r in rows if r and r[0] <= target)
    return _row("櫃買指數", closes, closes[-1][0]) if closes else None


def _prev_months(date_str: str):
    """date_str 所在月份與上一個月：[(年, 月), (年, 月)]。"""
    y, m = int(date_str[:4]), int(date_str[5:7])
    return [(y, m), (y - (m == 1), 12 if m == 1 else m - 1)]


def _row(name, series, date):
    """series: 依日期排序的 [(YYYY/MM/DD, 數值)]；回傳儀表板格式的一列或 None。"""
    if len(series) < 2:
        return None
    last = series[-1][1]
    base5 = series[-6][1] if len(series) >= 6 else None
    return {
        "name": name,
        "last": last,
        "d1": (last / series[-2][1] - 1) * 100,
        "d5": (last / base5 - 1) * 100 if base5 else None,
        "date": date[5:],
    }


def _roc(s):
    """民國日期 115/12/07 → 2026/12/07；格式不符回傳 None。"""
    try:
        y, m, d = str(s).split("/")
        return f"{int(y) + 1911}/{int(m):02d}/{int(d):02d}"
    except ValueError:
        return None


def parse_twse_market(rows, date_str):
    """證交所每日市場成交資訊 rows: [[民國日期, 成交股數, 成交金額, 成交筆數, 加權指數, 漲跌點數], ...]
    → [加權指數列, 成交金額(億)列]；資料不足回傳 []。"""
    target = date_str.replace("-", "/")
    parsed = sorted((day, _num(r[4]), _num(r[2]) / 1e8)
                    for r in rows if (day := _roc(r[0])) and day <= target)
    if len(parsed) < 2:
        return []
    date = parsed[-1][0]
    return [_row("台股加權指數", [(d, c) for d, c, _ in parsed], date),
            _row("上市成交金額(億，含零股盤後)", [(d, v) for d, _, v in parsed], date)]


def load_twse_market(date_str: str):
    """加權指數與成交金額（Yahoo 的 ^TWII 常延遲，改抓證交所）。date_str: YYYY-MM-DD。"""
    rows = []
    for yy, mm in _prev_months(date_str):
        data = _get_json(TWSE_MARKET, {"response": "json", "date": f"{yy}{mm:02d}01"})
        rows += (data or {}).get("data") or []
        target = date_str.replace("-", "/")
        if sum(1 for r in rows if (_roc(r[0]) or "9") <= target) >= 6:
            break
    return parse_twse_market(rows, date_str)


def load_tpex_index(date_str: str):
    """櫃買指數（Yahoo 沒有 ^TWOII 資料，改抓櫃買中心）。date_str: YYYY-MM-DD。"""
    rows = []
    for yy, mm in _prev_months(date_str):
        t = _table(_get_json(TPEX_INDEX, {"response": "json", "date": f"{yy}/{mm:02d}/01"}))
        rows += t["data"] if t else []
        if len([r for r in rows if r[0] <= date_str.replace("-", "/")]) >= 6:
            break
    return parse_tpex_index(rows, date_str)


def parse_twse_margin(data):
    """證交所信用交易統計 → {融資金額(億), 融資(張), 融券(張)} 各自的 (餘額, 增減)。"""
    t = _table(data)
    if not t:
        return None
    out = {}
    for r in t["data"]:
        prev, today = _num(r[4]), _num(r[5])
        if r[0].startswith("融資金額"):  # 單位：仟元
            out["融資金額(億)"] = (today / 1e5, (today - prev) / 1e5)
        elif r[0].startswith("融資"):
            out["融資(張)"] = (today, today - prev)
        elif r[0].startswith("融券"):
            out["融券(張)"] = (today, today - prev)
    order = ("融資金額(億)", "融資(張)", "融券(張)")
    return {k: out[k] for k in order if k in out} or None


def parse_tpex_margin(data):
    """櫃買中心逐檔融資融券餘額 → 全市場加總的 {融資(張), 融券(張)}。"""
    t = _table(data)
    if not t:
        return None
    f = t["fields"]
    try:
        i_fp, i_f, i_sp, i_s = (f.index(k) for k in ("前資餘額(張)", "資餘額", "前券餘額(張)", "券餘額"))
    except ValueError:
        log.warning("櫃買融資融券欄位改變：%s", f)
        return None
    fp = fin = sp = short = 0.0
    for r in t["data"]:
        fp += _num(r[i_fp]); fin += _num(r[i_f]); sp += _num(r[i_sp]); short += _num(r[i_s])
    return {"融資(張)": (fin, fin - fp), "融券(張)": (short, short - sp)}


def load_margin(date_str: str):
    """上市＋上櫃融資融券餘額。date_str: YYYY-MM-DD。回傳 {"上市": {...}, "上櫃": {...}} 或 None。"""
    twse = parse_twse_margin(_get_json(TWSE_MARGIN, {"response": "json", "selectType": "MS",
                                                     "date": date_str.replace("-", "")}))
    tpex = parse_tpex_margin(_get_json(TPEX_MARGIN, {"response": "json",
                                                     "date": date_str.replace("-", "/")}))
    out = {k: v for k, v in (("上市", twse), ("上櫃", tpex)) if v}
    return out or None
