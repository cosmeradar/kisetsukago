"""data/ryokin.json を作り直す（ガス・水道の47都市の料金。手元で一度だけ動かす。毎月の追加は build.py が行う）。

電気代と同じ「主要品目の都市別小売価格」の表なので、表の番号は data/denkidai.json の記録を使う。
古い年の表は .xls なので xlrd が要る。使い方: python scripts/make_ryokin.py
"""
import json
from concurrent.futures import ThreadPoolExecutor

import build as b
from make_touyu import rows_of


def one(item):
    key, sid = item
    return key, b.ryokin_prices(rows_of(b.get_bytes(b.ESTAT_FILE.format(sid=sid, kind=0))))


def main():
    with open(b.DENKI_FILE, encoding="utf-8") as f:
        statinf = json.load(f)["statinf"]
    with ThreadPoolExecutor(3) as ex:
        months = dict(ex.map(one, sorted(statinf.items())))
    data = {"source": "総務省統計局「小売物価統計調査（動向編）」主要品目の都市別小売価格",
            "items": {k: f"{n}（1か月・{a}）" for k, (n, a) in b.RYOKIN_ITEMS.items()}, "months": months}
    b.write(b.RYOKIN_FILE, json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n")
    print(len(months), "か月", min(months), max(months))


if __name__ == "__main__":
    main()
