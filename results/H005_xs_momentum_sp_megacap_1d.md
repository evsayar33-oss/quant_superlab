# H005 — xs_momentum on sp_megacap [1d]  🟡 WATCH

- Kind: strategy · Source: Jegadeesh & Titman (1993) Returns to Buying Winners and Selling Losers
- For system: `global_momentum_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `xs_momentum|lookback=252,skip=0,top_n=10`

## Verdict reasons
- with 2x costs it does not beat the equal-weight benchmark

## Walk-forward out-of-sample
![equity](charts/H005_xs_momentum_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.303 | 0.1999 |
| vol | 0.2575 | 0.1624 |
| sharpe | 1.157 | 1.204 |
| sharpe_excess_rf | 1.083 | None |
| sortino | 1.614 | 1.734 |
| max_dd | -0.2905 | -0.279 |
| max_dd_bars | 321 | 314 |
| calmar | 1.043 | 0.716 |
| ulcer | 0.0856 | 0.0442 |
| var95 | -0.0238 | -0.0148 |
| cvar95 | -0.0371 | -0.0242 |
| omega | 1.238 | 1.26 |
| tail_ratio | 1.036 | 0.968 |
| skew | 0.299 | -0.292 |
| kurtosis | 8.987 | 15.342 |
| hit_rate | 0.549 | 0.563 |
| turnover_ann | 7.13 | None |

- **Gate Sharpe (excess of T-bill): 1.083**
- Deflated Sharpe: **1.0** · PBO: **0.47** · Reality Check p: **0.002**
- PSR 1.0 · Info ratio 0.573 · Beta 1.153 · Up/Down capture 1.251/1.18
- Sharpe with 2× costs: 1.143 · Walk-forward efficiency: 0.77
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1894, 'maxdd_p05': -0.4646, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.1, '2015': 1.67, '2016': 1.64, '2017': 1.27, '2018': 0.39, '2019': 1.24, '2020': 1.09, '2021': 1.41, '2022': 0.79, '2023': 2.09, '2024': 2.12, '2025': 0.47, '2026': 0.24}

![monthly](charts/H005_xs_momentum_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.65, "ann_ret": 0.387, "bars": 2727}, "bear": {"sharpe": -0.49, "ann_ret": -0.1735, "bars": 516}, "calm": {"sharpe": 1.76, "ann_ret": 0.3681, "bars": 1688}, "stressed": {"sharpe": 0.74, "ann_ret": 0.2216, "bars": 1555}, "vix_lt_20": {"sharpe": 2.45, "ann_ret": 0.5361, "bars": 2353}, "vix_20_30": {"sharpe": -1.04, "ann_ret": -0.2898, "bars": 731}, "vix_ge_30": {"sharpe": -1.0, "ann_ret": -0.5259, "bars": 159}, "curve_inverted": {"sharpe": 1.6, "ann_ret": 0.4268, "bars": 614}, "curve_normal": {"sharpe": 1.05, "ann_ret": 0.2677, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00135, "1": 0.00102, "2": 0.00245, "3": 0.00065, "4": 0.00043}, "month": {"1": 0.00077, "2": 0.00113, "3": 0.00023, "4": 0.00077, "5": 0.00286, "6": 0.00164, "7": 0.00118, "8": 0.0017, "9": 0.00032, "10": 0.00146, "11": 0.00221, "12": -0.00017}}`

## Robustness
- **delay**: `{"sharpe": 1.204, "sharpe_delayed_1bar": 1.185, "retained": 0.985}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.165, "neighbour_median": 1.152, "share_positive": 1.0, "stability": 0.989}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.17, "sharpe_median": 1.2}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.157, "cagr": 0.303, "max_dd": -0.2905}, "vol_target_0.1": {"sharpe": 1.165, "cagr": 0.1305, "max_dd": -0.1205}, "vol_target_0.15": {"sharpe": 1.157, "cagr": 0.1931, "max_dd": -0.1777}, "vol_target_0.2": {"sharpe": 1.151, "cagr": 0.2551, "max_dd": -0.2327}, "dd_brake_0.1": {"sharpe": 1.101, "cagr": 0.2451, "max_dd": -0.2278}, "dd_brake_0.2": {"sharpe": 1.111, "cagr": 0.28, "max_dd": -0.2981}, "equity_ma_41": {"sharpe": 0.849, "cagr": 0.1519, "max_dd": -0.3356}, "equity_ma_125": {"sharpe": 0.851, "cagr": 0.1728, "max_dd": -0.3517}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +23.8%, Sharpe 1.204, maks. düşüş -28.2%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -15.0% | -16.0% |
| china_2015 | -3.8% | -11.5% |
| q4_2018 | -24.5% | -24.5% |
| covid_2020 | -21.0% | -28.2% |
| bear_2022 | -3.6% | -15.0% |
| tariff_apr_2025 | -1.4% | -10.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 1.093 · -18% / (0.1, 0.2): 5/6 · 1.166 · -20% / (0.12, 0.25): 4/6 · 1.174 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 1.262 · -11% / 0.15: 6/6 · 1.299 · -16% / 0.25: 3/6 · 1.269 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.764 · -20% / 60: 5/6 · 0.721 · -27% / 90: 5/6 · 0.953 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 1.146 · -28% / 0.05: 0/6 · 1.13 · -41% / 0.07: 0/6 · 1.166 · -38% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 1.155 · -37% / 0.06: 0/6 · 1.134 · -41% / 0.08: 0/6 · 1.166 · -38% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 1.113 / OOS 1.835 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.023 / OOS 0.942 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.308 / OOS -0.296 — `xs_momentum|lookback=252,skip=0,top_n=10`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.963 / OOS 1.673 — `xs_momentum|lookback=189,skip=0,top_n=3`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.032 / OOS 2.969 — `xs_momentum|lookback=252,skip=0,top_n=3`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.371 / OOS 1.419 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.414 / OOS 4.395 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.929 / OOS 0.434 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.72 / OOS 0.171 — `xs_momentum|lookback=252,skip=0,top_n=5`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.691 / OOS 0.456 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.503 / OOS -0.223 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 1.428 / OOS 1.294 — `xs_momentum|lookback=252,skip=0,top_n=10`

## Best variants (full sample, reference only)
- xs_momentum|lookback=252,skip=0,top_n=5: Sharpe 1.177
- xs_momentum|lookback=252,skip=0,top_n=10: Sharpe 1.165
- xs_momentum|lookback=252,skip=0,top_n=3: Sharpe 1.157
- xs_momentum|lookback=126,skip=0,top_n=10: Sharpe 1.152
- xs_momentum|lookback=126,skip=0,top_n=5: Sharpe 1.111
- xs_momentum|lookback=189,skip=0,top_n=10: Sharpe 1.103
- xs_momentum|lookback=189,skip=0,top_n=5: Sharpe 1.085
- xs_momentum|lookback=189,skip=21,top_n=10: Sharpe 1.083
- xs_momentum|lookback=126,skip=0,top_n=3: Sharpe 1.078
- xs_momentum|lookback=126,skip=21,top_n=10: Sharpe 1.06

## Current targets / signals
```json
{
 "V": 0.1,
 "XOM": 0.1,
 "JNJ": 0.1,
 "COST": 0.1,
 "LLY": 0.1,
 "MRK": 0.1,
 "KO": 0.1,
 "CVX": 0.1,
 "CSCO": 0.1,
 "ABBV": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).