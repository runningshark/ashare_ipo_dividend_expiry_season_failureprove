# ashare_ipo_dividend_expiry_season_failureprove

**次新股开板买入、注册制新股首日和第 5 天买入、除息后买入、期指交割周回避、1 月小盘、4 月回避小盘、跨年行情：A股第三轮的 8 条失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

同一轮的 C05 按登记的标准是“通过”，按合集的规矩不公开。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 30 | C01 | 次新股开板买入：新股上市后连续至少 3 个涨停，第一个没封住涨停的日子（开板日）收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −8.64%（t = −6.94）；训练段 / 验证段 t −3.70 / −8.97 | [详情](reports/C01_ipo_open_board_buy.md) |
| 31 | C02 | 注册制新股首日收盘买：科创板、2020-08-24 以后的创业板新股，上市当天收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −11.62%（t = −8.52）；训练段 / 验证段 t nan / −8.52 | [详情](reports/C02_registration_ipo_day1_buy.md) |
| 32 | C03 | 注册制新股第 5 天收盘买：同上，上市第 5 个交易日（最后一个不设涨跌幅的日子）收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −3.81%（t = −2.99）；训练段 / 验证段 t nan / −2.99 | [详情](reports/C03_registration_ipo_day5_buy.md) |
| 33 | C04 | 除息后买入：股息率 3%–20% 的现金分红，除息日收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −0.91%（t = −2.79）；训练段 / 验证段 t −2.24 / −1.69 | [详情](reports/C04_post_ex_dividend_buy.md) |
| 35 | C06 | 期指交割周回避：一直持有沪深300，只在每月第三个星期五所在的那一周空仓 | 确认失败（不显著） | 择时超额 +2.40%/年（t = 1.17）；训练段 / 验证段 t 0.64 / 1.12；平移检验 p = 0.090 | [详情](reports/C06_index_futures_expiry_week_avoid.md) |
| 36 | C07 | 1 月小盘：只在 1 月持有中证1000，其余时间空仓 | 确认失败（为负） | 择时超额 −3.80%/年（t = −1.69）；训练段 / 验证段 t −1.15 / −1.27；平移检验 p = 0.989 | [详情](reports/C07_january_small_cap.md) |
| 37 | C08 | 4 月回避小盘：一直持有中证1000，只在 4 月（年报季）空仓 | 确认失败（不显著） | 择时超额 +1.07%/年（t = 0.58）；训练段 / 验证段 t 0.23 / 0.64；平移检验 p = 0.283 | [详情](reports/C08_april_small_cap_avoid.md) |
| 38 | C09 | 跨年行情：只在每年 12 月最后 10 个交易日持有中证1000 | 确认失败（为负） | 择时超额 −1.49%/年（t = −1.50）；训练段 / 验证段 t −1.56 / −0.32；平移检验 p = 0.845 | [详情](reports/C09_year_end_rally.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r3/`（引擎沿用前两轮：`r3/engine1.py`、`r3/r2.py`）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove
cd ashare_ipo_dividend_expiry_season_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
