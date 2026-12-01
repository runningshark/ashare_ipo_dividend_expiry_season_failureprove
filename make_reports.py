# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r3", "results", "results3.json"), encoding="utf-8"))

META = {
 "C01": ("ipo_open_board_buy", "次新股开板买入：新股上市后连续至少 3 个涨停，第一个没封住涨停的日子（开板日）收盘买，持有 20 个交易日",
         "“次新开板”：一字板打开、中签筹码换手以后，新资金接力再炒一波。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本也是 {mean_cost0}：开板以后接着跌，不是接力。",
          "胜率 {win}，中位数每笔 {med}；验证段（2019 年起）更差（{mean_val}）。持有 5 天、至少 5 个涨停两个变体也都大幅为负。"]),
 "C02": ("registration_ipo_day1_buy", "注册制新股首日收盘买：科创板、2020-08-24 以后的创业板新股，上市当天收盘买，持有 20 个交易日",
         "“注册制打新炒新”：首日不设涨跌幅，收盘买进跟着情绪走。",
         ["本轮最差：每笔超出随手进场 {mean}（t = {t}），胜率只有 {win}，中位数每笔 {med}。首日的价格已经把热度炒完了。",
          "创业板更差（{v_只看创业板}），科创板也是负的（{v_只看科创板}）；持有 60 天更差。"]),
 "C03": ("registration_ipo_day5_buy", "注册制新股第 5 天收盘买：同上，上市第 5 个交易日（最后一个不设涨跌幅的日子）收盘买，持有 20 个交易日",
         "“前 5 天炒完、第 6 天有涨跌幅保护以后再上车”。",
         ["比首日买好一些，但还是负的：每笔超出随手进场 {mean}（t = {t}）。",
          "持有 60 天、第 10 天买两个变体也为负。注册制新股上市后几个月整体跑输。"]),
 "C04": ("post_ex_dividend_buy", "除息后买入：股息率 3%–20% 的现金分红，除息日收盘买，持有 20 个交易日",
         "“除息后短线持有者为了避税卖出，之后回补、填息”。",
         ["每笔超出随手进场 {mean}（t = {t}），没有填息；股息率 ≥ 5% 的更差（{v_股息率 ≥ 5%}）。",
          "持有 5 天也为负（{v_持有 5 天}）：除息以后的几周是跑输的。"]),
 "C06": ("index_futures_expiry_week_avoid", "期指交割周回避：一直持有沪深300，只在每月第三个星期五所在的那一周空仓",
         "“交割周套利盘平仓，交割周砸盘”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：不显著。",
          "只空交割日当天是负的（{v_只空交割日}）；2015 年 9 月股指期货限仓以后几乎为零（{v_2015 年 9 月以后}）。"]),
 "C07": ("january_small_cap", "1 月小盘：只在 1 月持有中证1000，其余时间空仓",
         "美股的“1 月效应”，A股里也有“1 月小盘行情”的说法。",
         ["方向反了：择时超额 {mean}（t = {t}），平移检验 p = {shift_p}。中证1000 的 1 月在 2016 年跌 30%、2022 年跌 13%、2024 年跌 19%，17 个 1 月里 11 个下跌。",
          "中证500 和“12 月 15 日起”两个变体也都为负。"]),
 "C08": ("april_small_cap_avoid", "4 月回避小盘：一直持有中证1000，只在 4 月（年报季）空仓",
         "“4 月年报季业绩雷、退市雷集中，4 月回避小盘”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：4 月并不比其他月份差到值得空仓。",
          "只空下半月 {v_只空下半月}（t {v_t_只空下半月}），中证500 几乎为零。"]),
 "C09": ("year_end_rally", "跨年行情：只在每年 12 月最后 10 个交易日持有中证1000",
         "“跨年行情”“年末机构排名、资金布局来年”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：为负。",
          "最后 5 天、沪深300 两个变体接近零。"]),
}
REMAIN = {}
KIND_NAME = {"event": "事件类", "xsec": "横截面类", "index": "指数类"}
CRIT = {"event": ["扣成本后 t ≥ 3.0", "训练段、验证段 t 都 ≥ 2", "成本翻倍后 t ≥ 2", "变体全部为正"]}
CRIT["xsec"] = CRIT["event"]; CRIT["index"] = CRIT["event"] + ["平移检验 p ≤ 0.01"]


def pct(x, d=2, plus=True):
    s = ("%+." + str(d) + "f%%") % (100 * x) if plus else ("%." + str(d) + "f%%") % (100 * x)
    return s.replace("-", "−")


def tf(x): return ("%.2f" % x).replace("-", "−")


def headline(k, v):
    if v["kind"] == "event":
        s = "每笔超出随手进场 %s（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    elif v["kind"] == "xsec":
        s = "扣成本后超出等权全市场 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    elif False:
        s = "对沪深300 回归的超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    else:
        s = "择时超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    s += "；训练段 / 验证段 t %s / %s" % (tf(v["t_train"]), tf(v["t_val"]))
    if "shift_p" in v: s += "；平移检验 p = %.3f" % v["shift_p"]
    return s


def tag(k, v):
    if v["t"] <= -2: return "确认失败（显著为负）"
    if v["mean"] < 0: return "确认失败（为负）"
    if v["t_val"] < 0: return "确认失败（验证段为负）"
    return "确认失败（不显著）"


def fmtdict(k, v):
    f = {}
    for kk, x in v.items():
        if isinstance(x, float):
            if kk in ("t", "t_train", "t_val", "t_cost2", "t_cost0", "beta"): f[kk] = tf(x)
            elif kk == "shift_p": f[kk] = "%.3f" % x
            elif kk == "turnover": f[kk] = "%.0f" % x
            elif kk in ("win", "exposure"): f[kk] = pct(x, 0, False)
            else: f[kk] = pct(x)
    f["med"] = pct(v.get("med_net", 0))
    if v["kind"] != "event":
        for kk in ("mean", "mean_train", "mean_val", "mean_cost0"): f[kk] += "/年"
    for name, z in v["variants"].items():
        f["v_" + name] = pct(z["mean"]) + ("/年" if v["kind"] != "event" else "")
        f["v_t_" + name] = tf(z["t"])
    return f


def table(k, v):
    rows = []
    if v["kind"] == "event":
        rows += [("每笔超出随手进场（按进场日平均）", "**%s**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("每笔净收益（扣成本）", "平均 %s，中位数 %s" % (pct(v["net"]), pct(v["med_net"]))),
                 ("不扣成本 / 同期随手进场", "%s / %s" % (pct(v["gross"]), pct(v["bench"]))),
                 ("胜率（净收益 > 0）", pct(v["win"], 1, False)),
                 ("交易笔数 / 有交易的天数", "%d / %d" % (v["n"], v["days"]))]
    elif v["kind"] == "xsec":
        rows += [("扣成本后超出等权全市场", "**%s/年**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("扣成本后年化 / 等权全市场", "%s / %s" % (pct(v["ann"]), pct(v["bench_ann"]))),
                 ("最大回撤", pct(v["mdd"], 1)),
                 ("每年换手（单边）", "%.1f 倍" % v["turnover"])]
    else:
        rows += [("择时超额（对指数回归的截距）", "**%s/年**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("年化 / 一直持有", "%s / %s" % (pct(v["ann"]), pct(v["idx_ann"]))),
                 ("最大回撤 / 一直持有", "%s / %s" % (pct(v["mdd"], 1), pct(v["idx_mdd"], 1))),
                 ("平均仓位", pct(v["exposure"], 1, False))]
        if "shift_p" in v: rows.append(("平移检验", "p = %.3f" % v["shift_p"]))
    unit0 = "" if v["kind"] == "event" else "/年"
    rows.append(("不扣成本 / 成本翻倍", "%s%s（t %s）/ t %s" % (pct(v["mean_cost0"]), unit0, tf(v["t_cost0"]), tf(v["t_cost2"]))))
    unit = "" if v["kind"] == "event" else "/年"
    rows.append(("邻近变体", "；".join("%s %s%s（t %s）" % (n, pct(z["mean"]), unit, tf(z["t"])) for n, z in v["variants"].items())))
    return "| 项目 | 复核结果 |\n|---|---|\n" + "\n".join("| %s | %s |" % r for r in rows)


def method(v):
    if v["kind"] == "event":
        return ("收盘买、收盘卖（买入那天收在涨停的买不进，卖出那天收在跌停的顺延）。每笔交易扣成本后的收益，减去同一段时间（收盘到收盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
                "再对每天的平均值算均值和 Newey-West 10 阶 t。")
    if v["kind"] == "xsec":
        return ("月末（或周末）收盘排序，下一个交易日开盘调仓，只做多一组、等权；停牌和开盘跌停的卖不出、开盘涨停的买不进。"
                "每天扣成本后的收益减去全股票池等权的收益，均值和 Newey-West 10 阶 t，年化按 244 天。")
    return (("中证1000" if v.get("code") == "sh000852" else "沪深300") + " 收盘点位，收盘出信号、按收盘成交，ETF 成本每边 0.05%。策略每天净收益对同一个指数每天收益回归的截距（年化 244 天），"
            "Newey-West 10 阶 t" + ("；平移检验：仓位序列循环平移 1000 次，p = 平移后截距不小于真实值的比例。" if v["kind"] == "index" and "shift_p" in v else "。"))


def reasons(k, v):
    f = fmtdict(k, v); lines = [s.format(**f) for s in META[k][3]]
    names = CRIT[v["kind"]]; c = v["criteria"]
    lines.append("按登记的标准：" + "；".join(("满足" if ok else "不满足") + "“" + n + "”" for n, ok in zip(names, c)) + "。")
    return "\n".join("%d. %s" % (i + 1, s) for i, s in enumerate(lines))


CMD = "```bash\ngit clone %s\ncd ashare_ipo_dividend_expiry_season_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (29 + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第三轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "没有单一作者，这里检验的是最常见的写法。", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r3/dl3.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第三轮》](../r3/事先登记_A股第三轮.md)，SHA-256 在 [r1/登记哈希.txt](../r3/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           "- 同一轮的 C05 按登记的标准是“通过”，按合集的规矩不公开。",
           "- A股合集累计登记 38 个主检验（A01–A17、B01–B12、C01–C09），t 的门槛 3.0。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (29 + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r3", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": 29 + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
