"""data/kakei_denki.json を作り直す（家計調査の電気代。手元で一度だけ動かす。毎月の追加は build.py が行う）。

使い方: python scripts/make_kakei.py 2023-01
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import build as b


def main():
    start = sys.argv[1] if len(sys.argv) > 1 else "2023-01"
    today = datetime.now(b.JST).date()
    months, quarters = [start], [f"{start[:4]}Q{(int(start[5:]) - 1) // 3 + 1}"]
    while b.month_shift(months[-1], 1) < today.strftime("%Y-%m"):
        months.append(b.month_shift(months[-1], 1))
    while b.quarter_shift(quarters[-1], 1) < f"{today.year}Q{(today.month - 1) // 3 + 1}":
        quarters.append(b.quarter_shift(quarters[-1], 1))
    with ThreadPoolExecutor(3) as ex:  # 相手のサーバーに負担をかけないよう3つまで
        got_m = dict(zip(months, ex.map(b.fetch_kakei_month, months)))
        got_q = dict(zip(quarters, ex.map(b.fetch_kakei_quarter, quarters)))
    data = {"source": "総務省統計局「家計調査（家計収支編）」二人以上の世帯 第1-1表・第3-1表（月次）、単身世帯 第1表（四半期）",
            "months": {k: v for k, v in got_m.items() if v}, "single": {k: v for k, v in got_q.items() if v}}
    missing = [k for k, v in {**got_m, **got_q}.items() if not v]
    b.write(b.KAKEI_FILE, json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n")
    print(len(data["months"]), "か月", len(data["single"]), "四半期／無かった分:", missing)


if __name__ == "__main__":
    main()
