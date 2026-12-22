"""光熱費の読み物10本（2026-12-22 運営者承認「この10本で書く」）。build.py が毎日の実行で呼ぶ。

言い回しは固定で、数字と表は毎回データから計算する（新しい月が公表されると自動で変わる）。
読み物ごとに make_*(b, D) が {"desc", "prose", "body"} を返す。b は build.py そのもの（部品を借りる）、D はデータ。
データが足りない・言い回しが成り立たないときは ValueError を出す＝build.py がその読み物だけ前の版のまま残して知らせる。
"""

import html
from datetime import date

E = html.escape
PUBLISHED = "2026-12-22"
CHECKED = "2026年12月22日"

EFTC = "https://www.eftc.or.jp/qa/"
METI_LPG = "https://www.meti.go.jp/press/2025/04/20250402001/202500402001.html"
KANAGAWA_LPG = "https://www.kanagawalpg.or.jp/lpg/01.html"
KAKEI_GAIYOU = "https://www.stat.go.jp/data/kakei/2025np/pdf/gaiyou.pdf"
KAKEI_ESTAT = "https://www.e-stat.go.jp/stat-search/files?toukei=00200561&amp;tstat=000000330001"
TEPCO_DAYS = "https://support.tepco.co.jp/hc/ja/articles/360039603553"
TEPCO_STOP = "https://support.tepco.co.jp/hc/ja/articles/360039603593"
TEPCO_VISIT = "https://support.tepco.co.jp/hc/ja/articles/360039108814"
KEPCO_MOVE = "https://kepco.jp/service/move/"
DELONGHI = ("https://www.delonghi.com/ja-jp/faqs/%E3%81%94%E8%B3%BC%E5%85%A5%E5%89%8D%E3%81%AE%E3%82%88%E3%81%8F"
            "%E3%81%82%E3%82%8B%E3%81%94%E8%B3%AA%E5%95%8F/a/253341")
PANA_AIRCON = "https://panasonic.jp/aircon/products/CS-C226D/spec.html"
MITSUBISHI_AIRCON = "https://www.mitsubishielectric.co.jp/home/kirigamine_setsubi/product/2026_gv/index.html"
PANA_BLANKET = "https://panasonic.jp/danbo/products/DB-U12T/spec.html"
PANA_CARPET = "https://panasonic.jp/danbo/products/DC-2NKB1/spec.html"
DAINICHI_SAFETY = "https://www.dainichi-net.co.jp/support/safty/fanheater/"
DAINICHI = "https://www.dainichi-net.co.jp/products/fanheater/lineup/ke2026/"

# 公式の仕様（2026-12-22 に各社のページで確認）
MEYASU = 31                                    # 全国家庭電気製品公正取引協議会の目安単価（円/kWh・税込）
FAN = {"kw": 3.30, "l": 0.321, "w": 99, "l_min": 0.072, "w_min": 52}   # ダイニチ FW-3326KE
AIRCON = [("パナソニック CS-C226D", 2.2, 420), ("三菱電機 MSZ-GV2226", 2.2, 470)]  # 暖房能力kW・消費電力W（定格）
MJ_PROPANE, MJ_CITY = 99 * 10, 1465.12          # 小売物価統計の使用量（プロパン10m3・都市ガス1465.12MJ）の熱量


def page(pid, name, h1, title, lead, keywords=(), heading=""):
    return {"id": pid, "out": f"yomimono/{pid}/index.html", "path": f"/yomimono/{pid}/", "name": name, "h1": h1,
            "title": title, "desc": "", "lead": lead, "keywords": list(keywords), "heading": heading,
            "published": PUBLISHED}


PROPANE = page("propane-heikin", "プロパンガスの料金", "プロパンガスの料金は平均いくら？",
               "プロパンガスの料金は平均いくら？47都道府県の県庁所在市別・10立方メートルの料金を毎月更新",
               "総務省の毎月の調査をもとに、10立方メートル使ったときのプロパンガスの料金を47の県庁所在市で並べました。")
GAS_HIKAKU = page("propane-toshigas-hikaku", "プロパンガスと都市ガスの比較", "プロパンガスと都市ガスはどっちが高い？",
                  "プロパンガスと都市ガスの料金比較｜どっちが高い？熱の量をそろえて47都市で計算",
                  "同じ量の熱を使うのにかかる料金に直して、プロパンガスと都市ガスを47の県庁所在市で比べました。")
HITORI = page("hitorigurashi-denkidai", "一人暮らしの電気代", "一人暮らしの電気代は月いくら？",
              "一人暮らしの電気代は平均いくら？年齢別・男女別・季節別｜総務省の家計調査で更新",
              "一人暮らしの世帯が実際に支払った電気代を、年齢別・男女別・季節別に並べました。")
KWH = page("denkidai-1kwh", "電気代の1kWhあたりの値段", "電気代の1kWhは何円？",
           "電気代の1kWhは何円？47都市の単価と、家電の消費電力から電気代を計算する早見表",
           "目安の単価と、47の県庁所在市の1kWhあたりの電気代、家電の電気代の計算のしかたをまとめました。",
           ["ワットチェッカー"], "家電の電気代を測るときに選ばれているもの")
KOUNETSU = page("kounetsuhi-heikin", "光熱費の平均", "光熱費の平均は月いくら？",
                "光熱費の平均は月いくら？一人暮らし・2人・3人・4人家族の電気・ガス・水道の内訳",
                "電気・ガス・灯油など・水道の1か月の支払いを、一人暮らしから6人以上まで人数別に並べました。")
NANGATSU = page("denkidai-takai-tsuki", "電気代が高い月", "電気代は何月が一番高い？",
                "電気代は何月が一番高い？月ごとの平均を人数別に比較｜総務省の家計調査の3年分",
                "2人以上の世帯が支払った電気代を3年分平均して、高い月と安い月を並べました。")
HIKKOSHI = page("hikkoshi-denki", "引っ越しの電気の手続き", "引っ越しの電気の契約はいつまでに？",
                "引っ越しの電気の契約はいつまでに？何日前から申し込めるか・立ち会い・停止日の使える時間",
                "電気の使用開始と停止の申し込みの時期、立ち会いの要・不要を、電力会社の公式の案内で確かめました。")
DANBOU_DENKI = page("danbou-kigu-denkidai", "暖房器具の電気代", "暖房器具の電気代を比較",
                    "暖房器具の電気代を比較｜エアコン・オイルヒーター・電気毛布・石油ファンヒーターの1時間と1か月",
                    "メーカーが公表している消費電力から、暖房器具ごとの1時間と1か月の費用を計算しました。",
                    ["電気毛布", "セラミックヒーター", "石油ファンヒーター"], "冬の暖房に選ばれているもの")
TOUYU_EAKON = page("touyu-eakon-dotchi", "灯油とエアコンの比較", "灯油とエアコンの暖房はどっちが安い？",
                   "灯油とエアコンの暖房はどっちが安い？同じ熱を出す費用を47都市の値段で計算",
                   "灯油の値段と電気代を47の県庁所在市でそろえ、同じ量の熱を出す費用を比べました。",
                   ["石油ファンヒーター", "灯油タンク"], "灯油の暖房に選ばれているもの")
SUIDOU = page("suidoudai-takai-ken", "水道代の比較", "水道代が高い県はどこ？",
              "水道代が高い県はどこ？47都道府県の県庁所在市ランキングと、人数別の水道代の平均",
              "上下水道を20立方メートル使ったときの料金を47の県庁所在市で並べ、人数別の支払いの平均も載せました。")

PAGES = [PROPANE, GAS_HIKAKU, HITORI, KWH, KOUNETSU, NANGATSU, HIKKOSHI, DANBOU_DENKI, TOUYU_EAKON, SUIDOU]
SIZE_NAMES = {"2": "2人", "3": "3人", "4": "4人", "5": "5人", "6": "6人以上"}


# ---------- 共通の部品 ----------
def table(caption, heads, rows, wide=True):
    """rows は [見出し, 値, 値, …]。値は書式を付けた文字（HTML可）。1つ目が (id, 見出し) なら行に id を付ける。"""
    out = []
    for r in rows:
        rid, first = r[0] if isinstance(r[0], tuple) else ("", r[0])
        attr = f' id="{rid}"' if rid else ""
        out.append(f'<tr{attr}><th scope="row">{first}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>")
    t = (f'<table class="cols">\n    <caption><span style="display:block;max-width:min(100%,calc(100vw - 48px))">{caption}</span></caption>\n    <thead><tr>'
         + "".join(f'<th scope="col">{h}</th>' for h in heads)
         + f'</tr></thead>\n    <tbody>\n      {"".join(out)}\n    </tbody>\n  </table>')
    return f'<div class="tablewrap">\n  {t}\n  </div>' if wide else t


def city_head(b, code):
    return (f"p{code}", f'{E(b.PREF[code])}<span class="sub">{E(b.CAPITALS[code][0])}</span>')


def yen(v):
    return f"{v:,}円" if v is not None else "—"


def yen1(v):
    return f"{v:,.1f}円"


def mean(vals):
    vals = list(vals)
    if not vals or any(v is None for v in vals):
        raise ValueError("平均に必要な値がそろっていません")
    return (2 * sum(vals) + len(vals)) // (2 * len(vals))  # 四捨五入（round() は .5 を偶数へ丸めるので使わない）


def city_name(b, code):
    return f"{b.CAPITALS[code][0]}（{b.PREF[code]}）"


def differ(now, old):
    d = now - old
    return f"{abs(d):,}円{'高い' if d > 0 else '安い'}" if d else "同じ"


def map_html(b, name, values, digits=0):
    metric = {"name": name, "scale": ("heat",), "digits": digits, "unit": "円"}
    rows = [{"pref": b.PREF[c], "code": c, "val": v, "label": f"{v:,.{digits}f}"} for c, v in values.items()]
    low, high = min(values.values()), max(values.values())
    return (f'<div class="mapwrap">{b.japan_map_svg(rows, metric, low, high)}</div>\n'
            f'  <p class="mapkey"><span>{low:,.{digits}f}円</span>{b.legend_svg(metric, low, high)}'
            f'<span>{high:,.{digits}f}円</span></p>\n'
            '  <p class="note">都道府県をおおよその位置に並べたもので、実際の面積や形とは異なります。'
            'マス目の数字は、その都道府県の県庁所在市の値です。マス目を押すと<a href="#hyou">下の表</a>の該当する行に移動します。</p>')


def related(b, *items):
    lis = "".join(f'<li><a href="{p["path"]}">{E(p["h1"])}</a>{E(why)}</li>' for p, why in items)
    return f'<h2>あわせて見られるページ</h2>\n  <ul class="links">{lis}</ul>'


def src_kouri(b, items):
    return (f'出典：総務省統計局「小売物価統計調査（動向編）」主要品目の都市別小売価格（{items}）'
            f'（<a href="https://www.e-stat.go.jp/" rel="noopener">政府統計の総合窓口 e-Stat</a>）を加工して作成。'
            f'使用量の決まりは<a href="{b.KOURI_HINMOKU}" rel="noopener">調査品目及び基本銘柄</a>によります。')


def src_kakei(tables):
    return (f'出典：総務省統計局「家計調査（家計収支編）」{tables}（<a href="{KAKEI_ESTAT}" rel="noopener">'
            '政府統計の総合窓口 e-Stat</a>）を加工して作成。平均は当サイトの計算です。')


def stamp(text):
    return f'<p class="stamp">{E(text)}／公開 2026年12月22日</p>'


def wrap(first, prose, rest):
    return f"  {first}\n\n  <p class=\"lede\">{E(prose)}</p>\n\n  {rest}\n"


# ---------- 1 プロパンガスの平均 ----------
def make_propane(b, D):
    M = D["ryokin"]["months"]
    k = max(M)
    if len(M[k]["3615"]) != 47:
        raise ValueError("プロパンガスの料金が47市そろいません")
    cur, avg = M[k]["3615"], mean(M[k]["3615"].values())
    y1, y5 = b.month_shift(k, -12), b.month_shift(k, -60)
    a1, a5 = mean(M[y1]["3615"].values()), mean(M[y5]["3615"].values())
    order = sorted(cur, key=lambda c: (cur[c], c))
    lo, hi = order[0], order[-1]
    prose = (f"プロパンガスを1か月に10立方メートル使ったときの料金は、47都道府県の県庁所在市の平均で{avg:,}円です（{b.month_text(k)}）。"
             f"最も安いのは{city_name(b, lo)}の{cur[lo]:,}円、最も高いのは{city_name(b, hi)}の{cur[hi]:,}円で、"
             f"{cur[hi] - cur[lo]:,}円の差があります。平均は1年前（{a1:,}円）より{differ(avg, a1)}、"
             f"5年前（{a5:,}円）より{differ(avg, a5)}金額です。総務省の調査をもとにした当サイトの計算で、毎月入れ替えます。")
    rows = [[city_head(b, c), yen(cur[c]), b.signed_yen(cur[c] - avg), yen1(cur[c] / 10),
             b.signed_yen(cur[c] - M[y1]["3615"][c])] for c in order]
    keys = sorted(M)
    vals = [mean(M[x]["3615"].values()) for x in keys]
    chart = b.line_chart_svg(vals, {i: x[:4] for i, x in enumerate(keys) if x.endswith("-01")}, 500, 0,
                             f"プロパンガス10立方メートルの料金の47市平均の推移（{b.month_text(keys[0])}〜{b.month_text(k)}）")
    body = wrap(stamp(f"総務省 小売物価統計調査／{b.month_text(k)}分"), prose, f"""<h2>全国の分布（10立方メートル・{b.month_text(k)}分）</h2>
  {map_html(b, "プロパンガスの料金（10立方メートル）", cur)}

  <h2 id="hyou">都道府県別 プロパンガスの料金</h2>
  {table(f"1か月に10立方メートル使った場合の料金（安い順）。平均との差は47市の平均{avg:,}円との差、1立方メートルあたりは料金÷10、前年差は{b.month_text(y1)}分との差（どれも当サイトの計算）",
         ["都道府県", "10m³の料金", "平均との差", "1m³あたり", "前年差"], rows)}
  <p class="note">基本料金、従量料金、設備料金を合わせた金額です。基本料金が入っているので、使う量が10立方メートルと違うと、1立方メートルあたりの金額も変わります。{src_kouri(b, "プロパンガス")}</p>

  <h2>平均の推移（47市の平均）</h2>
  <div class="mapwrap">{chart}</div>
  <p class="note">{b.month_text(keys[0])}は{vals[0]:,}円、{b.month_text(k)}は{vals[-1]:,}円でした。</p>

  <h2>自分の家の料金が高いかを見る手順</h2>
  <p>検針票か請求書で、使った量（立方メートル）と請求額を見ます。使った量が10立方メートルに近い月なら、上の表の自分の県の金額とそのまま比べられます。</p>
  <p>2025年4月2日からは、プロパンガス（LPガス）の会社は、料金を「基本料金、従量料金、設備料金の3つに分けて通知すること」が義務になりました（<a href="{METI_LPG}" rel="noopener">経済産業省の発表</a>）。請求書で3つに分かれた金額を見ると、どの部分が高いのかが分かります。</p>
  <p>同じ発表では、電気エアコンやインターホンなど、ガスの消費と関係のない設備の費用をガス料金として請求することも禁止されました。こちらは2025年4月2日以降に結ばれた契約が対象です。</p>

  {related(b, (GAS_HIKAKU, "（熱の量をそろえた比較）"), (KOUNETSU, "（電気・ガス・水道の内訳）"), (b.TOUYU, "（同じ調査の灯油の値段）"))}""")
    return {"desc": f"プロパンガスの料金は、10立方メートルで平均{avg:,}円（{b.month_text(k)}・47の県庁所在市の平均）。最も安い{b.CAPITALS[lo][0]}は{cur[lo]:,}円、"
                    f"最も高い{b.CAPITALS[hi][0]}は{cur[hi]:,}円。都道府県別の表と2020年からの推移を毎月更新。", "prose": prose, "body": body}


# ---------- 2 プロパンガスと都市ガス ----------
def make_gas(b, D):
    M = D["ryokin"]["months"]
    k = max(M)
    pro, city = M[k]["3615"], M[k]["3605"]
    if len(pro) != 47 or len(city) != 47:
        raise ValueError("ガスの料金が47市そろいません")
    p100 = {c: pro[c] / MJ_PROPANE * 100 for c in pro}
    c100 = {c: city[c] / MJ_CITY * 100 for c in city}
    ratio = {c: p100[c] / c100[c] for c in pro if c in city}
    higher = sum(1 for v in ratio.values() if v > 1)
    if higher < len(ratio) * 0.7:
        raise ValueError(f"都市ガスのほうが高い市が増え、言い回しが成り立ちません（プロパンが高い市 {higher}/{len(ratio)}）")
    pa, ca = sum(p100.values()) / len(p100), sum(c100.values()) / len(c100)
    order = sorted(ratio, key=lambda c: (-ratio[c], c))
    count = "すべてで" if higher == len(ratio) else f"うち{higher}市で"
    prose = (f"同じ量の熱を使うなら、プロパンガスのほうが高くなります。100メガジュールあたりの料金に直すと、47の県庁所在市の平均は"
             f"プロパンガスが{pa:,.0f}円、都市ガスが{ca:,.0f}円で、プロパンガスは都市ガスの約{pa / ca:.1f}倍でした（{b.month_text(k)}・当サイトの計算）。"
             f"47市の{count}プロパンガスのほうが高く、差が最も大きいのは{city_name(b, order[0])}の約{ratio[order[0]]:.1f}倍、"
             f"最も小さいのは{city_name(b, order[-1])}の約{ratio[order[-1]]:.1f}倍です。")
    rows = [[city_head(b, c), yen(pro[c]), yen(city[c]), f"{p100[c]:,.0f}円", f"{c100[c]:,.0f}円", f"{ratio[c]:.1f}倍"] for c in order]
    body = wrap(stamp(f"総務省 小売物価統計調査／{b.month_text(k)}分"), prose, f"""<h2>同じ立方メートルでは比べられない理由</h2>
  <p>プロパンガスと都市ガスは、1立方メートルから出る熱の量が違います。神奈川県LPガス協会の説明では、プロパンガスは99メガジュール、都市ガスは大手の会社の場合で45メガジュールです（<a href="{KANAGAWA_LPG}" rel="noopener">神奈川県LPガス協会</a>・{CHECKED}確認）。</p>
  <p>プロパンガスは都市ガスの約2.2倍の熱が出るので、請求書の「1立方メートルあたりの金額」をそのまま比べると、プロパンガスが実際より高く見えます。このページでは、熱の量をそろえて比べています。</p>

  <h2 id="hyou">47都市のプロパンガスと都市ガスの料金</h2>
  {table(f"{b.month_text(k)}分。100MJあたりは、料金を熱の量（プロパンガス10立方メートル＝990MJ、都市ガス1465.12MJ）で割って100倍した値。差が大きい順（当サイトの計算）",
         ["都道府県", "プロパン10m³", "都市ガス1465MJ", "プロパン100MJ", "都市ガス100MJ", "プロパン÷都市ガス"], rows)}
  <p class="note">元の調査は、プロパンガスが10立方メートル（990メガジュール）、都市ガスがその約1.5倍の熱量を使った場合の料金です。どちらの料金にも使う量によらない基本料金が入っていて、使う量が多いほど1メガジュールあたりは安くなります。そのため、実際に同じ量を使った場合の差は、この表より小さくなると考えられます。都市ガスの1立方メートルあたりの熱量は、会社によって違います。{src_kouri(b, "都市ガス代・プロパンガス")}</p>

  <h2>都市ガスの検針票と比べるとき</h2>
  <p>プロパンガスで10立方メートルを使う家が都市ガスにした場合、同じ熱を出すのに必要な量は約22立方メートルです（99÷45×10）。引っ越しの前に比べるときは、使う量をこのように読みかえてください。</p>

  {related(b, (PROPANE, "（都道府県別の料金と推移）"), (KOUNETSU, "（ガス代の人数別の平均）"), (HIKKOSHI, "（電気の手続き）"))}""")
    return {"desc": f"同じ熱の量で比べると、プロパンガスは都市ガスの約{pa / ca:.1f}倍（{b.month_text(k)}・47の県庁所在市の平均）。1立方メートルの熱量の違いと、"
                    "47都市の料金を並べた表を毎月更新。", "prose": prose, "body": body}


# ---------- 3 一人暮らしの電気代 ----------
def make_hitori(b, D):
    S = D["kakei"]["single"]
    qs = sorted(S)[-4:]
    if len(qs) < 4 or b.quarter_shift(qs[0], 3) != qs[3]:
        raise ValueError("一人暮らしの電気代が続けて4つの期そろいません")
    avg = mean(S[q]["all"] for q in qs)
    g = {n: mean(S[q]["group"][n] for q in qs) for n in b.SINGLE_GROUPS}
    winter = max(qs, key=lambda q: S[q]["all"])
    low = min(qs, key=lambda q: S[q]["all"])
    ages = [("34歳以下", "34歳以下"), ("35～59歳", "35〜59歳"), ("60歳以上", "60歳以上")]
    span = f"{qs[0][:4]}年{int(qs[0][-1]) * 3 - 2}月〜{qs[-1][:4]}年{int(qs[-1][-1]) * 3}月"
    prose = (f"一人暮らしの電気代は、1か月の平均で{avg:,}円です。年齢別では、34歳以下が{g['34歳以下']:,}円、35〜59歳が{g['35～59歳']:,}円、"
             f"60歳以上が{g['60歳以上']:,}円でした。男性の平均は{g['(男)']:,}円、女性の平均は{g['(女)']:,}円です。"
             f"いちばん高い{b.quarter_text(winter)}は{S[winter]['all']:,}円、いちばん安い{b.quarter_text(low)}は{S[low]['all']:,}円でした。"
             f"総務省の家計調査で実際に支払われた金額を、直近1年（{span}）で平均しています（平均は当サイトの計算）。")
    age_rows = [["全体", yen(avg)] + [yen(S[q]["all"]) for q in qs]]
    age_rows += [[label, yen(g[key])] + [yen(S[q]["group"][key]) for q in qs] for key, label in ages]
    sex_rows = [["男性", yen(g["(男)"])] + [yen(g["(男)" + a]) for a, _ in ages],
                ["女性", yen(g["(女)"])] + [yen(g["(女)" + a]) for a, _ in ages]]
    heads = [b.quarter_text(q).replace("年", "年<br>") for q in qs]

    def judge(v):
        near = [x for x in qs if S[x]["all"] >= v]
        if v >= S[winter]["all"]:
            return f"平均より{v - avg:,}円高く、いちばん高い{b.quarter_text(winter)}の平均も上回ります。"
        if v > avg:
            return f"平均より{v - avg:,}円高い金額です。ただし、{'・'.join(b.quarter_text(x) for x in near)}の平均よりは低く、冬なら平均の範囲です。"
        return f"平均より{avg - v:,}円安い金額です。" if v < avg else "平均と同じ金額です。"
    body = wrap(stamp(f"総務省 家計調査／{span}の平均"), prose, f"""<h2>年齢別・季節別の一人暮らしの電気代</h2>
  {table(f"1か月あたりの電気代。平均は{span}の4つの期の平均（当サイトの計算）", ["年齢", "1年の平均"] + heads, age_rows)}
  <p class="note">調査の結果は3か月ごとにまとめて公表されます。使った月ではなく支払った月で集計しているので、冬に使った分は少し遅れて表れます。</p>

  <h2>男女別・年齢別の一人暮らしの電気代</h2>
  {table(f"1か月あたりの電気代（{span}の平均・当サイトの計算）", ["", "全体", "34歳以下", "35〜59歳", "60歳以上"], sex_rows)}
  <p class="note">年齢と性別の両方で分けると、調べた世帯がとても少なくなります。2026年7〜9月の調査では、34歳以下の女性は12世帯、34歳以下の男性は52世帯でした。この表の34歳以下の男女の差は、世帯の選ばれ方で大きく動くので、目安としてご覧ください。</p>

  <h2>月5,000円は高い？安い？</h2>
  <p>{E(judge(5000))}34歳以下の平均（{g['34歳以下']:,}円）と比べると{E(differ(5000, g['34歳以下']))}金額です。</p>

  <h2>月1万円は高い？</h2>
  <p>{E(judge(10000))}高いときは、使った量（kWh）が多いのか、1kWhあたりの料金が高いのかを検針票で分けて見ると、理由が分かります。1kWhあたりの金額は<a href="{KWH['path']}">{E(KWH['h1'])}</a>で確かめられます。</p>

  <h2>学生の一人暮らしは含まれていません</h2>
  <p>家計調査は、学生の単身世帯を調査の対象にしていません（総務省統計局「<a href="{KAKEI_GAIYOU}" rel="noopener">家計調査の概要</a>」）。このページの34歳以下の金額は、学生を除いた世帯の平均です。</p>
  <p class="note">{src_kakei("単身世帯 第1表・第2表")}</p>

  {related(b, (b.DENKIDAI, "（2人以上の世帯と都道府県別）"), (KOUNETSU, "（ガス・水道も合わせた一人暮らしの平均）"), (KWH, "（家電ごとの計算）"))}""")
    return {"desc": f"一人暮らしの電気代は平均で月{avg:,}円。34歳以下{g['34歳以下']:,}円、35〜59歳{g['35～59歳']:,}円、60歳以上{g['60歳以上']:,}円、"
                    f"冬（{b.quarter_text(winter)}）は{S[winter]['all']:,}円（総務省の家計調査・直近1年）。", "prose": prose, "body": body}


# ---------- 4 1kWhは何円 ----------
def make_kwh(b, D):
    rows, latest, kwh = D["denki_rows"], D["denki_latest"], D["denki_kwh"]
    per = {r["code"]: r["val"] / kwh for r in rows if r["val"] is not None}
    if len(per) != 47:
        raise ValueError("電気代が47市そろいません")
    avg = sum(per.values()) / 47
    groups = b.denki_groups(rows)
    lo, hi = groups[0], groups[-1]
    lo1, hi1 = lo[0] / kwh, hi[0] / kwh
    prose = (f"電気代の1kWhあたりの値段は、家電のカタログなどで使われる目安が{MEYASU}円（税込）です。実際の料金は地域で違い、"
             f"1か月に{kwh}kWhを使った場合を1kWhあたりに直すと、47の県庁所在市の平均は{avg:.1f}円、"
             f"最も安い{lo[1][0]['city']}などで{lo1:.1f}円、最も高い{hi[1][0]['city']}で{hi1:.1f}円でした（{b.month_text(latest)}・当サイトの計算）。"
             f"家電の電気代は「消費電力（kW）×使った時間×1kWhの値段」で計算できます。")
    g_rows = [[f"{v / kwh:.1f}円", yen(v), f'<span style="white-space:normal">{E("・".join(r["city"] for r in rs))}</span>'] for v, rs in groups]
    watts = [(50, "電気毛布など"), (100, ""), (300, ""), (500, "電気カーペット（2畳）など"), (600, ""), (1000, ""), (1200, "ドライヤー・電気ストーブなど"), (1500, "オイルヒーター（強）など")]
    w_rows = [[f"{w:,}W" + (f'<span class="sub">{E(n)}</span>' if n else ""), yen1(w / 1000 * MEYASU), yen1(w / 1000 * lo1),
               yen1(w / 1000 * hi1), yen(int(round(w / 1000 * MEYASU * 8 * 30)))] for w, n in watts]
    body = wrap(stamp(f"総務省 小売物価統計調査／{b.month_text(latest)}分"), prose, f"""<h2>目安の31円は誰が決めたもの？</h2>
  <p>家電メーカーなどでつくる全国家庭電気製品公正取引協議会が定めた「目安単価」です。協議会は「現在の目安単価は、令和4年7月22日に改定された31円/kWh(税込)です」と説明しています（<a href="{EFTC}" rel="noopener">協議会のよくある質問</a>・{CHECKED}確認）。協議会は、電力料金は契約する会社によって違うため、目安となる単価を定めているとしています。</p>

  <h2 id="hyou">47都市の1kWhあたりの電気代</h2>
  {table(f"1か月に{kwh}kWhを使った場合の料金を{kwh}で割った値（{b.month_text(latest)}分・安い順・当サイトの計算）", ["1kWhあたり", f"{kwh}kWhの料金", "県庁所在市"], g_rows)}
  <p class="note">基本料金も含めた金額を使用量で割っているので、使う量が違うと1kWhあたりの金額も変わります。地域の電力会社の料金で計算した調査で、ほかの会社や別のプランの料金とは違います。{src_kouri(b, "電気代")}</p>

  <h2>消費電力から電気代を計算する早見表</h2>
  {table(f"消費電力ごとの電気代。31円は目安単価、安い地域・高い地域は上の表の最も安い{lo1:.1f}円と最も高い{hi1:.1f}円で計算（当サイトの計算）",
         ["消費電力", "1時間（31円）", "1時間（安い地域）", "1時間（高い地域）", "1日8時間×30日（31円）"], w_rows)}
  <p class="note">表示どおりの電力を使い続けた場合の金額です。温度を自動で調節する家電は、使っている間に電力が下がるので、実際はこれより安くなることがあります。</p>

  <h2>自分の家の1kWhは何円？</h2>
  <p>検針票か会員ページで、1か月の請求額と使用量（kWh）を見て、請求額を使用量で割ります。たとえば請求額が12,000円、使用量が300kWhなら、12,000÷300で1kWhあたり40円です。</p>

  {related(b, (DANBOU_DENKI, "（器具ごとの1時間と1か月）"), (b.DENKIDAI, "（実際に支払った電気代）"), (HITORI, "（年齢別・男女別）"))}

  <h2>{E(KWH['heading'])}</h2>
  {b.items_html(KWH['keywords'], D['items'][KWH['id']])}
  <p class="note">{b.ITEMS_NOTE}</p>""")
    return {"desc": f"電気代の1kWhは目安で{MEYASU}円。47の県庁所在市では、{kwh}kWh使った場合で{lo1:.1f}円〜{hi1:.1f}円、平均{avg:.1f}円（{b.month_text(latest)}）。"
                    "50Wから1500Wまでの電気代の早見表も。", "prose": prose, "body": body}


# ---------- 5 光熱費の平均 ----------
def make_kounetsu(b, D):
    M, S = D["kakei"]["months"], D["kakei"]["single"]
    ks, qs = sorted(M)[-12:], sorted(S)[-4:]
    if len(ks) < 12 or b.month_shift(ks[0], 11) != ks[-1] or any("cost" not in M[k] for k in ks):
        raise ValueError("光熱費の内訳が続けて12か月そろいません")
    cols = ["光熱・水道", "電気代", "ガス代", "他の光熱", "上下水道料"]

    def two(size, cost):
        return mean((M[k]["size"][size] if size != "all" else M[k]["all"]) if cost == "電気代" else M[k]["cost"][size][cost] for k in ks)

    one = {c: mean(S[q]["all"] if c == "電気代" else S[q]["cost"][c] for q in qs) for c in cols}
    T = {s: {c: two(s, c) for c in cols} for s in ("all", *SIZE_NAMES)}
    tot = "光熱・水道"
    mon = {k: M[k]["cost"]["all"][tot] for k in ks}
    hi, lo = max(ks, key=mon.get), min(ks, key=mon.get)
    share = T["all"]["電気代"] / T["all"][tot] * 100
    span = b.kakei_span(ks)
    prose = (f"光熱費（電気・ガス・灯油など・水道）の平均は、1か月あたり、一人暮らしが{one[tot]:,}円、2人が{T['2'][tot]:,}円、3人が{T['3'][tot]:,}円、"
             f"4人が{T['4'][tot]:,}円、5人が{T['5'][tot]:,}円です。いちばん多いのは電気代で、2人以上の世帯では光熱費の約{share:.0f}%でした。"
             f"最も高かった月は{b.month_text(hi)}の{mon[hi]:,}円、最も安かった月は{b.month_text(lo)}の{mon[lo]:,}円です。"
             f"総務省の家計調査で実際に支払われた金額の、直近1年の平均です（当サイトの計算）。")
    rows = [["一人暮らし"] + [yen(one[c]) for c in cols]]
    rows += [[SIZE_NAMES[s]] + [yen(T[s][c]) for c in cols] for s in SIZE_NAMES]
    m_rows = [[b.month_text(k), yen(mon[k]), yen(M[k]["all"])] + [yen(M[k]["cost"]["all"][c]) for c in cols[2:]] for k in reversed(ks)]
    body = wrap(stamp(f"総務省 家計調査／{span}の平均"), prose, f"""<h2>人数別の光熱費と内訳</h2>
  {table(f"1か月あたりの平均。2人以上は{span}の12か月、一人暮らしは{b.quarter_text(qs[0])}から{b.quarter_text(qs[-1])}までの4つの期（当サイトの計算）",
         ["世帯の人数", "光熱費の合計", "電気", "ガス", "灯油など", "水道"], rows)}
  <p class="note">その費用の支払いが無かった世帯も含めた平均です。たとえばオール電化の家はガス代が0円、灯油を使わない家は灯油などが0円として入っています。ガス代は都市ガスとプロパンガスの両方です。</p>

  <h2>月別の光熱費（2人以上の世帯）</h2>
  {table(f"{span}に支払われた光熱費（1世帯あたり・新しい月から）", ["支払った月", "合計", "電気", "ガス", "灯油など", "水道"], m_rows)}
  <p class="note">使った月ではなく、支払った月で集計しています（総務省統計局「<a href="{KAKEI_GAIYOU}" rel="noopener">家計調査の概要</a>」）。</p>

  <h2>二人暮らしの光熱費は、一人暮らしの2倍になる？</h2>
  <p>2人の世帯の光熱費は、一人暮らしの約{T['2'][tot] / one[tot]:.1f}倍でした。電気代は約{T['2']['電気代'] / one['電気代']:.1f}倍、ガス代は約{T['2']['ガス代'] / one['ガス代']:.1f}倍、水道代は約{T['2']['上下水道料'] / one['上下水道料']:.1f}倍です。</p>

  <h2>平均より高いときに見るところ</h2>
  <p>合計ではなく、電気・ガス・水道に分けて上の表と比べると、どれが高いのかが分かります。ガスは、プロパンガスか都市ガスかで料金が大きく違います。</p>
  <p class="note">{src_kakei("二人以上の世帯 第3-1表、単身世帯 第1表")}</p>

  {related(b, (b.DENKIDAI, "（電気代の都道府県別）"), (GAS_HIKAKU, "（ガスの種類による違い）"), (SUIDOU, "（水道の都道府県別）"))}""")
    return {"desc": f"光熱費の平均は月に、一人暮らし{one[tot]:,}円、2人{T['2'][tot]:,}円、3人{T['3'][tot]:,}円、4人{T['4'][tot]:,}円（総務省の家計調査・直近1年）。"
                    "電気・ガス・灯油など・水道の内訳と、月別の表を毎月更新。", "prose": prose, "body": body}


# ---------- 6 電気代は何月が高い ----------
def make_nangatsu(b, D):
    M = D["kakei"]["months"]
    ks = sorted(M)[-36:]
    if len(ks) < 36 or b.month_shift(ks[0], 35) != ks[-1]:
        raise ValueError("電気代が続けて36か月そろいません")
    by = {m: [k for k in ks if int(k[5:]) == m] for m in range(1, 13)}
    avg = {m: mean(M[k]["all"] for k in by[m]) for m in by}
    sizes = {s: {m: mean(M[k]["size"][s] for k in by[m]) for m in by} for s in ("2", "3", "4")}
    order = sorted(avg, key=lambda m: -avg[m])
    top, second, third, bottom = order[0], order[1], order[2], order[-1]
    every = mean(M[k]["all"] for k in ks)
    if top not in (1, 2, 3):
        raise ValueError(f"いちばん高い月が冬でなくなり、言い回しが成り立ちません（{top}月）")
    summer = max((7, 8, 9, 10), key=avg.get)
    prose = (f"電気代の支払いがいちばん高いのは{top}月です。2人以上の世帯の3年分（{b.kakei_span(ks)}）を月ごとに平均すると、"
             f"{top}月が{avg[top]:,}円、次が{second}月の{avg[second]:,}円、その次が{third}月の{avg[third]:,}円でした。"
             f"いちばん安いのは{bottom}月の{avg[bottom]:,}円で、{top}月とは{avg[top] - avg[bottom]:,}円の差があります。"
             f"7〜10月で最も高い{summer}月は{avg[summer]:,}円で、冬のほうが高くなっています。"
             f"総務省の家計調査をもとにした当サイトの計算で、使った月ではなく支払った月の金額です。")
    rows = [[f"{m}月", f"{order.index(m) + 1}位", yen(avg[m]), b.signed_yen(avg[m] - every)] + [yen(sizes[s][m]) for s in ("2", "3", "4")]
            for m in range(1, 13)]
    chart = b.line_chart_svg([M[k]["all"] for k in ks], {i: k[:4] + "年1月" for i, k in enumerate(ks) if k.endswith("-01")}, 2000, 0,
                             f"2人以上の世帯が支払った電気代の推移（{b.kakei_span(ks)}）")
    S = D["kakei"]["single"]
    qs = sorted(S)[-12:]
    q_rows = []
    for n in range(1, 5):
        got = [S[q]["all"] for q in qs if q.endswith(str(n))]
        q_rows.append([f"{n * 3 - 2}〜{n * 3}月", yen(mean(got))])
    body = wrap(stamp(f"総務省 家計調査／{b.kakei_span(ks)}の3年分"), prose, f"""<h2>月ごとの電気代の平均（3年分）</h2>
  {table(f"2人以上の世帯が支払った電気代の、同じ月どうしの3年平均。平均との差は、3年全体の平均{every:,}円との差（当サイトの計算）",
         ["支払った月", "高い順", "全体", "平均との差", "2人", "3人", "4人"], rows)}

  <h2>3年間の動き</h2>
  <div class="mapwrap">{chart}</div>
  <p class="note">国の電気代の補助があった月や、料金の改定があった月も、そのままの支払額で入っています。</p>

  <h2>使った月と支払った月は、ずれます</h2>
  <p>家計調査は、支払った日（口座振替の場合は振替日）の月で集計しています。総務省は、8月の電気の使用量が多くても、その結果は支払月の9月分に表れると説明しています（「<a href="{KAKEI_GAIYOU}" rel="noopener">家計調査の概要</a>」）。{top}月の支払いが高いのは、その前の寒い時期に使った分が入っているためと考えられます。</p>

  <h2>一人暮らしの電気代が高い時期</h2>
  {table("一人暮らしが支払った電気代（1か月あたり・同じ時期どうしの3年平均・当サイトの計算）", ["時期", "1か月あたり"], q_rows, wide=False)}
  <p class="note">一人暮らしの調査の結果は、3か月ごとにまとめて公表されます。{src_kakei("二人以上の世帯 第1-1表・第3-1表、単身世帯 第1表")}</p>

  {related(b, (b.DENKIDAI, "（直近1年の人数別・都道府県別）"), (DANBOU_DENKI, "（冬の電気代の中身）"), (b.GUIDES[0], "（暖房を使い始める時期の目安）"))}""")
    return {"desc": f"電気代の支払いがいちばん高いのは{top}月（{avg[top]:,}円）、いちばん安いのは{bottom}月（{avg[bottom]:,}円）。2人以上の世帯の3年分の平均を、"
                    "1月から12月まで人数別に並べました（総務省の家計調査）。", "prose": prose, "body": body}


# ---------- 7 引っ越しの電気 ----------
def make_hikkoshi(b, D):
    rows, latest, kwh = D["denki_rows"], D["denki_latest"], D["denki_kwh"]
    groups = b.denki_groups(rows)
    prose = ("引っ越し先の電気は、使い始める日の前日までに申し込みます。関西電力は、使用開始も使用停止も「30日前から前日まで」と案内しています。"
             "東京電力エナジーパートナーは、ウェブでは原則として当日から31日先までの日を受け付けていますが、当日や翌日は申し込めない場合があります。"
             "電気は原則として立ち会いが要りませんが、ガスの使用開始は、2社とも立ち会いが必要としています。日にちが決まったら、早めに申し込むのが確実です。")
    t_rows = [
        ["使用開始の申し込み", "原則、当日〜31日間まで（ウェブ）。当日や翌日は申し込めない場合あり", "使い始める日の30日前から前日まで"],
        ["使用停止の申し込み", "原則、当日〜31日間まで（ウェブ）", "止める日の30日前から前日まで。日付をさかのぼることはできない"],
        ["使い始める日に使える時間", "（読んだページに記載を見つけられませんでした）", "手続きが済んでいれば、当日の朝から"],
        ["止める日に使える時間", "当日中は使える（夜0時に止まる）", "終日使える"],
        ["電気の立ち会い", "原則不要。設備の状況などで必要な場合あり", "原則不要。契約や設備の状況で必要な場合あり"],
        ["ガスの使用開始の立ち会い", "必要", "必要"],
    ]
    t_rows = [[f'<span style="white-space:normal;display:inline-block;vertical-align:top;min-width:5.5em">{E(r[0])}</span>']
              + [f'<span style="white-space:normal;display:inline-block;vertical-align:top;min-width:8em">{E(c)}</span>' for c in r[1:]] for r in t_rows]
    g_rows = [[f"{v / kwh:.1f}円", yen(v), f'<span style="white-space:normal">{E("・".join(r["city"] for r in rs))}</span>'] for v, rs in groups]
    lo, hi = groups[0], groups[-1]
    body = wrap(stamp(f"電力会社の公式の案内を{CHECKED}に確認"), prose, f"""<h2>東京電力と関西電力の案内を並べると</h2>
  {table(f"電気の使用開始・停止の案内（{CHECKED}に各社の公式ページで確認。2社だけを調べたもので、ほかの会社は違うことがあります）",
         ["", "東京電力<br>エナジーパートナー", "関西電力"], t_rows)}
  <p class="note">出典：東京電力エナジーパートナー（<a href="{TEPCO_DAYS}" rel="noopener">申し込みの時期</a>・<a href="{TEPCO_STOP}" rel="noopener">いつまで使えるか</a>・<a href="{TEPCO_VISIT}" rel="noopener">立ち会い</a>）、関西電力（<a href="{KEPCO_MOVE}" rel="noopener">引越し等に伴う電気・ガスのお手続き</a>のよくあるご質問）。</p>

  <h2>申し込みを忘れても、ブレーカーを上げれば使える？</h2>
  <p>使えることがありますが、手続きは必要です。関西電力は、ブレーカーを上げたら電気が使えた場合について「電気のご利用開始にあたっては、必ずお手続きが必要になります。」と案内しています。使えているからとそのままにせず、契約する会社に申し込んでください。</p>

  <h2>引っ越しの日までの流れ</h2>
  <ul class="links">
    <li>引っ越しの日が決まったら：新しい家の使用開始と、いまの家の使用停止を申し込む</li>
    <li>ガスを使う家なら：使用開始の立ち会いの日時も決める（2社とも立ち会いが必要と案内しています）</li>
    <li>いまの家を出る日：ブレーカーのスイッチを切る（2社とも案内しています）</li>
    <li>新しい家に入る日：ブレーカーを入れて、電気がつくかを確かめる</li>
  </ul>

  <h2 id="hyou">引っ越し先の地域で、電気代はどれくらい違う？</h2>
  <p>同じ{kwh}kWhを使っても、最も安い{E(lo[1][0]['city'])}などでは{lo[0]:,}円、最も高い{E(hi[1][0]['city'])}では{hi[0]:,}円です（{b.month_text(latest)}分）。</p>
  {table(f"1か月に{kwh}kWhを使った場合の料金（{b.month_text(latest)}分・安い順）。1kWhあたりは当サイトの計算", ["1kWhあたり", f"{kwh}kWhの料金", "県庁所在市"], g_rows)}
  <p class="note">{src_kouri(b, "電気代")}</p>

  {related(b, (HITORI, "（一人暮らしを始めるときの目安）"), (KOUNETSU, "（人数別の電気・ガス・水道）"), (GAS_HIKAKU, "（部屋を選ぶ前に）"))}""")
    return {"desc": "引っ越しの電気の申し込みは、関西電力が使用開始の30日前から前日まで、東京電力エナジーパートナーがウェブで原則当日から31日先まで。"
                    "立ち会いの要・不要、停止日に使える時間を公式の案内で確認しました。", "prose": prose, "body": body}


# ---------- 8 暖房器具の電気代 ----------
def make_danbou(b, D):
    t = D["touyu"]["months"]
    k = max(t)
    lit = mean(t[k].values()) / 18

    def fan(l, w):
        return l * lit + w / 1000 * MEYASU
    items = [
        ("電気しき毛布「3」", "パナソニック DB-U12T", 0.6, "約"), ("電気しき毛布「強」", "パナソニック DB-U12T", 1.0, "約"),
        ("石油ファンヒーター 最小", "ダイニチ FW-3326KE", fan(FAN["l_min"], FAN["w_min"]), ""),
        ("エアコン（6畳用）", "パナソニック CS-C226D・420W", 0.42 * MEYASU, ""),
        ("エアコン（6畳用）", "三菱電機 MSZ-GV2226・470W", 0.47 * MEYASU, ""),
        ("電気カーペット（2畳）", "パナソニック DC-2NKB1・490W", 0.49 * MEYASU, ""),
        ("オイルヒーター 弱", "デロンギ 1500Wタイプ", 19, "約"), ("オイルヒーター 中", "デロンギ 1500Wタイプ", 28, "約"),
        ("オイルヒーター 最大", "デロンギ 1500Wタイプ", 47, "約"),
        ("石油ファンヒーター 最大", "ダイニチ FW-3326KE", fan(FAN["l"], FAN["w"]), ""),
    ]
    items.sort(key=lambda x: x[2])
    blanket, oil = 1.0, 47
    prose = (f"1時間あたりの費用は、電気しき毛布が約0.6〜1円、6畳用のエアコンが約{0.42 * MEYASU:.0f}〜{0.47 * MEYASU:.0f}円、"
             f"オイルヒーターが約19〜47円、石油ファンヒーターが灯油と電気を合わせて約{fan(FAN['l_min'], FAN['w_min']):.0f}〜{fan(FAN['l'], FAN['w']):.0f}円です。"
             f"1日8時間を30日使うと、電気しき毛布の「強」は約{int(blanket * 240):,}円、オイルヒーターを最大で使い続けた場合は約{oil * 240:,}円になります。"
             f"メーカーが公表している消費電力と1kWh{MEYASU}円の目安単価、{b.month_text(k)}の灯油の値段（47の県庁所在市の平均）で計算しました。")
    rows = [[f'{E(n)}<span class="sub">{E(m)}</span>', f"{pre}{v:.0f}円" if pre and v >= 10 else f"{pre}{v:.1f}円", f"{pre}{int(round(v * 8)):,}円", f"{pre}{int(round(v * 240)):,}円"]
            for n, m, v, pre in items]
    body = wrap(stamp(f"各社の公式の仕様を{CHECKED}に確認／灯油は{b.month_text(k)}分"), prose, f"""<h2>暖房器具の1時間・1日・1か月の費用</h2>
  {table(f"1時間の費用が安い順。1日は8時間、1か月は8時間×30日。電気は1kWh{MEYASU}円、灯油は1リットル{lit:.1f}円（18リットル{mean(t[k].values()):,}円）で計算（当サイトの計算。「約」は、メーカーが公表している1時間の金額から計算）",
         ["暖房器具", "1時間", "1日（8時間）", "1か月"], rows)}
  <p class="note">エアコンは暖房の定格の消費電力、電気カーペットは定格の消費電力で使い続けた場合です。温度の調節で電力は上下し、エアコンの暖房はパナソニックの機種で125〜1,470W、三菱電機の機種で135〜1,315Wの幅があります。寒い日の立ち上がりは、この表より高くなります。</p>

  <h2>安い器具と、部屋が暖まる器具は別です</h2>
  <p>電気しき毛布は、ふとんの中だけを温める器具です。1時間の費用は小さくても、部屋の空気は暖まりません。部屋を暖めるエアコン・オイルヒーター・石油ファンヒーターとは、使う場面が違います。</p>
  <p>石油ファンヒーターの最大の火力は{FAN['kw']:.2f}kWで、6畳用エアコンの暖房の定格2.2kWの約1.5倍の熱が出ます。1時間の費用だけでなく、出る熱の量も合わせて見る必要があります。同じ熱の量にそろえた比較は<a href="{TOUYU_EAKON['path']}">{E(TOUYU_EAKON['h1'])}</a>にまとめました。</p>

  <h2>オイルヒーターの電気代が高いと言われる理由</h2>
  <p>消費電力が大きいためです。デロンギは、1500Wのタイプで最大のとき1時間約47円、中で約28円、弱で約19円と案内しています（1kWh31円の場合）。電気を直接熱に変える器具は、1kWの電力から1kWの熱しか出ません。エアコンは外の空気の熱を集めて使うので、420Wの電力で2.2kWの熱を出せます（パナソニックの機種の定格）。</p>

  <h2>自分の家の電気代で計算し直すには</h2>
  <p>表の電気の金額は、1kWh{MEYASU}円で計算しています。1kWhが40円の家なら、電気の金額に40÷{MEYASU}（約{40 / MEYASU:.2f}）をかけてください。地域ごとの1kWhの値段は<a href="{KWH['path']}">{E(KWH['h1'])}</a>で見られます。</p>
  <p class="note">出典：<a href="{DELONGHI}" rel="noopener">デロンギ よくあるご質問</a>、パナソニック（<a href="{PANA_AIRCON}" rel="noopener">エアコン CS-C226D</a>・<a href="{PANA_BLANKET}" rel="noopener">電気しき毛布 DB-U12T</a>・<a href="{PANA_CARPET}" rel="noopener">電気カーペット DC-2NKB1</a>）、<a href="{MITSUBISHI_AIRCON}" rel="noopener">三菱電機 GVシリーズ</a>、<a href="{DAINICHI}" rel="noopener">ダイニチ KE TYPE</a>、<a href="{EFTC}" rel="noopener">全国家庭電気製品公正取引協議会</a>、総務省統計局「小売物価統計調査（動向編）」（灯油）。電気しき毛布は室温10℃での1時間の標準電気料金です。</p>

  {related(b, (TOUYU_EAKON, "（同じ熱の量での比較）"), (NANGATSU, "（冬の支払いの目安）"), (b.TOUYU, "（都道府県別の灯油の値段）"))}

  <h2>{E(DANBOU_DENKI['heading'])}</h2>
  {b.items_html(DANBOU_DENKI['keywords'], D['items'][DANBOU_DENKI['id']])}
  <p class="note">{b.ITEMS_NOTE}</p>""")
    return {"desc": f"暖房器具の1時間の費用を比較。電気しき毛布 約0.6〜1円、6畳用エアコン 約{0.42 * MEYASU:.0f}〜{0.47 * MEYASU:.0f}円、オイルヒーター 約19〜47円、"
                    f"石油ファンヒーター 約{fan(FAN['l_min'], FAN['w_min']):.0f}〜{fan(FAN['l'], FAN['w']):.0f}円。1か月の金額も。", "prose": prose, "body": body}


# ---------- 9 灯油とエアコン ----------
def make_touyu_eakon(b, D):
    t, dm, kwh = D["touyu"]["months"], D["denki"]["months"], D["denki"]["kwh"]
    k = max(x for x in t if x in dm and kwh.get(x))
    codes = [c for c in b.PREF if c in t[k] and c in dm[k]]
    if len(codes) != 47:
        raise ValueError("灯油と電気代が47市そろいません")
    unit = {c: dm[k][c] / kwh[k] for c in codes}
    lit = {c: t[k][c] / 18 for c in codes}
    oil = {c: (lit[c] * FAN["l"] + FAN["w"] / 1000 * unit[c]) / FAN["kw"] for c in codes}
    ac1 = {c: unit[c] * AIRCON[0][2] / 1000 / AIRCON[0][1] for c in codes}
    ac2 = {c: unit[c] * AIRCON[1][2] / 1000 / AIRCON[1][1] for c in codes}
    even = {c: unit[c] / oil[c] for c in codes}
    cheap = sum(1 for c in codes if ac2[c] < oil[c])
    if cheap != 47:
        raise ValueError(f"エアコンのほうが安い市が{cheap}市になり、言い回しが成り立ちません")
    ao, a1, a2 = (sum(x.values()) / 47 for x in (oil, ac1, ac2))
    order = sorted(codes, key=lambda c: (-even[c], c))
    prose = (f"カタログの定格で比べると、エアコンのほうが安くなります。1kWh分の熱を出す費用は、47の県庁所在市の平均で、"
             f"6畳用のエアコンが{a1:.1f}〜{a2:.1f}円、石油ファンヒーターが{ao:.1f}円でした（{b.month_text(k)}の電気代と灯油の値段で計算）。"
             f"47市のすべてでエアコンのほうが安い結果です。ただし、エアコンは外が寒いほど効率が下がります。"
             f"エアコンが電力の何倍の熱を出せるかが、平均で約{sum(even.values()) / 47:.1f}倍を下回ると、石油ファンヒーターのほうが安くなります。")
    rows = [[city_head(b, c), yen(t[k][c]), yen1(unit[c]), yen1(oil[c]), f"{ac1[c]:.1f}〜{ac2[c]:.1f}円", f"{even[c]:.1f}倍"] for c in order]
    tk = "13"
    body = wrap(stamp(f"総務省 小売物価統計調査／{b.month_text(k)}分"), prose, f"""<h2>1kWh分の熱を出す費用の計算</h2>
  <p>使う器具を決めて、メーカーが公表している数字で計算しました。</p>
  {table(f"比べた器具と公表されている数字（{CHECKED}確認）。右の列は、電力の何倍の熱を出すか（当サイトの計算）", ["器具", "出る熱", "使う電気・灯油", "熱÷電力"],
         [[f'石油ファンヒーター<span class="sub">ダイニチ FW-3326KE・最大</span>', "3.30kW", "灯油 1時間0.321L＋電気99W", "—"]]
         + [[f'エアコン（6畳用）<span class="sub">{E(n)}・暖房の定格</span>', f"{q}kW", f"電気{w}W", f"{q * 1000 / w:.1f}倍"] for n, q, w in AIRCON])}
  <p>東京都区部の例では、灯油は18リットル{t[k][tk]:,}円なので1リットル{lit[tk]:.1f}円、電気は1kWh{unit[tk]:.1f}円です。石油ファンヒーターは1kWh分の熱に{oil[tk]:.1f}円、エアコンは{ac1[tk]:.1f}〜{ac2[tk]:.1f}円かかります。</p>

  <h2 id="hyou">47都市の灯油とエアコンの費用</h2>
  {table(f"{b.month_text(k)}分。電気は1か月{kwh[k]}kWhの場合の1kWhあたり。「分かれ目」は、エアコンが電力の何倍の熱を出せなくなると灯油のほうが安くなるか。分かれ目が大きい（灯油が有利になりやすい）順（当サイトの計算）",
         ["都道府県", "灯油18L", "電気1kWh", "灯油の費用", "エアコンの費用", "分かれ目"], rows)}
  <p class="note">費用は、どちらも1kWh分の熱あたりです。灯油は店頭価格で、配達の料金は含みません。{src_kouri(b, "灯油・電気代")}</p>

  <h2>寒い地域では、分かれ目に近づきます</h2>
  <p>カタログの定格の数字は、決められた条件で測ったものです。外の気温が低い日や、霜取りの運転が入る日は、エアコンが出せる熱が減り、同じ電力で出せる熱の倍率も下がります。表の「分かれ目」が大きい{E(b.CAPITALS[order[0]][0])}（{even[order[0]]:.1f}倍）などでは、寒い日に灯油のほうが安くなることがありえます。</p>
  <p>寒さが厳しい日の倍率は、6畳用の2機種の公表されている数字だけでは計算できませんでした。このページの結果は、定格どうしの比較としてご覧ください。</p>

  <h2>費用のほかに違うところ</h2>
  <p>石油ファンヒーターは、灯油を買って給油する手間がかかります。ダイニチは、使っている間は1時間に1〜2回の換気を必ずするように案内しています（<a href="{DAINICHI_SAFETY}" rel="noopener">家庭用石油ファンヒーターの安全な使い方</a>）。エアコンは給油が要りませんが、部屋に取り付ける工事が必要です。</p>
  <p class="note">器具の出典：<a href="{DAINICHI}" rel="noopener">ダイニチ KE TYPE</a>・<a href="{PANA_AIRCON}" rel="noopener">パナソニック CS-C226D</a>・<a href="{MITSUBISHI_AIRCON}" rel="noopener">三菱電機 GVシリーズ</a>。</p>

  {related(b, (DANBOU_DENKI, "（電気毛布・オイルヒーターも）"), (b.TOUYU, "（灯油の値段の推移）"), (KWH, "（1kWhの値段）"))}

  <h2>{E(TOUYU_EAKON['heading'])}</h2>
  {b.items_html(TOUYU_EAKON['keywords'], D['items'][TOUYU_EAKON['id']])}
  <p class="note">{b.ITEMS_NOTE}</p>""")
    return {"desc": f"同じ熱を出す費用は、6畳用エアコンが1kWh分で{a1:.1f}〜{a2:.1f}円、石油ファンヒーターが{ao:.1f}円（{b.month_text(k)}・47市平均・カタログの定格で計算）。"
                    "灯油のほうが安くなる分かれ目も都道府県別に。", "prose": prose, "body": body}


# ---------- 10 水道代 ----------
def make_suidou(b, D):
    M = D["ryokin"]["months"]
    newest = max(M)
    full = [x for x in M if len(M[x]["3800"]) == len(M[x]["4600"]) == 47
            and min(M[x]["3800"].values()) > 0 and min(M[x]["4600"].values()) > 0]
    k = max(full)
    if b.month_shift(k, 12) < newest:
        raise ValueError("水道料が47市そろう月が1年以上ありません")
    w, s = M[k]["3800"], M[k]["4600"]
    tot = {c: w[c] + s[c] for c in w}
    order = sorted(tot, key=lambda c: (-tot[c], c))
    avg = mean(tot.values())
    hi, lo = order[0], order[-1]
    KM, KS = D["kakei"]["months"], D["kakei"]["single"]
    ks, qs = sorted(KM)[-12:], sorted(KS)[-4:]
    one = mean(KS[q]["cost"]["上下水道料"] for q in qs)
    by = {z: mean(KM[x]["cost"][z]["上下水道料"] for x in ks) for z in SIZE_NAMES}
    y5 = max(x for x in full if x <= b.month_shift(k, -60))
    old = mean(M[y5]["3800"][c] + M[y5]["4600"][c] for c in tot)
    wa = mean(w.values())
    prose = (f"47都道府県の県庁所在市で比べると、水道代がいちばん高いのは{city_name(b, hi)}です。上水道と下水道をそれぞれ1か月に20立方メートル使った場合の合計は"
             f"{tot[hi]:,}円で、最も安い{city_name(b, lo)}の{tot[lo]:,}円の約{tot[hi] / tot[lo]:.1f}倍でした（{b.month_text(k)}）。"
             f"高い順に、{'、'.join(f'{b.CAPITALS[c][0]}{tot[c]:,}円' for c in order[:3])}です。47市の平均は{avg:,}円です。"
             f"総務省の調査をもとにした当サイトの計算で、県全体ではなく県庁所在市の料金です。")
    free_note = (f"{b.month_text(newest)}分は料金が0円になっている市がある（市が料金を免除した月とみられます）ため、"
                 f"47市がそろう{b.month_text(k)}分を載せています。" if k != newest else "")
    rows = [[city_head(b, c), f"{i + 1}位", yen(tot[c]), yen(w[c]), yen(s[c]), b.signed_yen(tot[c] - avg)] for i, c in enumerate(order)]
    size_rows = [["一人暮らし", yen(one)]] + [[SIZE_NAMES[z], yen(by[z])] for z in SIZE_NAMES]
    body = wrap(stamp(f"総務省 小売物価統計調査／{b.month_text(k)}分"), prose, f"""<h2>全国の分布（上下水道20立方メートル・{b.month_text(k)}分）</h2>
  {map_html(b, "上下水道の料金（20立方メートル）", tot)}

  <h2 id="hyou">水道代の都道府県ランキング（県庁所在市）</h2>
  {table(f"1か月に上水道と下水道をそれぞれ20立方メートル使った場合の料金（高い順）。合計・平均との差は当サイトの計算（47市の平均{avg:,}円）",
         ["都道府県", "順位", "合計", "上水道", "下水道", "平均との差"], rows)}
  <p class="note">{E(free_note)}同じ県でも、市町村によって料金は違います。{src_kouri(b, "水道料・下水道料")}</p>

  <h2>上水道だけで比べると</h2>
  <p>上水道だけの料金が最も高いのは{E(city_name(b, max(w, key=w.get)))}の{max(w.values()):,}円、最も安いのは{E(city_name(b, min(w, key=w.get)))}の{min(w.values()):,}円で、47市の平均は{wa:,}円です。下水道の料金が高いかどうかで、合計の順位は変わります。</p>

  <h2>{b.month_text(y5)}と比べると</h2>
  <p>上下水道の合計の47市平均は、{b.month_text(y5)}の{old:,}円から、{b.month_text(k)}は{avg:,}円になりました（{E(differ(avg, old))}）。</p>

  <h2>人数別の水道代の平均</h2>
  {table(f"実際に支払われた上下水道の料金（1か月あたり）。2人以上は{b.kakei_span(ks)}の12か月、一人暮らしは直近4つの期の平均（当サイトの計算）", ["世帯の人数", "1か月の平均"], size_rows, wide=False)}
  <p class="note">請求書の金額と比べるときは、2か月分がまとめて請求されている場合は2で割ってください。支払いが無かった月の世帯も0円として含めた平均です。{src_kakei("二人以上の世帯 第3-1表、単身世帯 第1表")}</p>

  {related(b, (KOUNETSU, "（電気・ガスも合わせた平均）"), (PROPANE, "（ガスの都道府県別）"), (b.DENKIDAI, "（電気の都道府県別）"))}""")
    return {"desc": f"水道代が最も高い県庁所在市は{b.CAPITALS[hi][0]}の{tot[hi]:,}円、最も安いのは{b.CAPITALS[lo][0]}の{tot[lo]:,}円（上下水道20立方メートル・{b.month_text(k)}）。"
                    "47都道府県のランキングと、人数別の水道代の平均。", "prose": prose, "body": body}


MAKERS = [(PROPANE, make_propane), (GAS_HIKAKU, make_gas), (HITORI, make_hitori), (KWH, make_kwh), (KOUNETSU, make_kounetsu),
          (NANGATSU, make_nangatsu), (HIKKOSHI, make_hikkoshi), (DANBOU_DENKI, make_danbou), (TOUYU_EAKON, make_touyu_eakon),
          (SUIDOU, make_suidou)]


def make_all(b, D):
    """[(ページ, できたもの または None, うまくいかなかった理由)]。1本の失敗でほかを止めない。"""
    out = []
    for p, f in MAKERS:
        try:
            out.append((p, f(b, D), ""))
        except Exception as err:  # データの形が変わったときも、その1本だけ前の版のまま残す
            out.append((p, None, f"読み物「{p['h1']}」を作れませんでした（{type(err).__name__}: {err}）"))
    return out


if __name__ == "__main__":
    print(date.today(), len(PAGES), "本")
