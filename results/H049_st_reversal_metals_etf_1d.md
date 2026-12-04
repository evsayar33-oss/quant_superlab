# H049 — st_reversal on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=21,top_n=3`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.472 < 0.5

## Walk-forward out-of-sample
![equity](charts/H049_st_reversal_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.1152 | 0.0503 |
| vol | 0.2764 | 0.2448 |
| sharpe | 0.532 | 0.323 |
| sharpe_excess_rf | 0.472 | None |
| sortino | 0.69 | 0.449 |
| max_dd | -0.428 | -0.5898 |
| max_dd_bars | 1113 | 2115 |
| calmar | 0.269 | 0.085 |
| ulcer | 0.1745 | 0.2754 |
| var95 | -0.0261 | -0.0237 |
| cvar95 | -0.0392 | -0.0364 |
| omega | 1.1 | 1.058 |
| tail_ratio | 1.023 | 1.013 |
| skew | 0.318 | -0.456 |
| kurtosis | 8.354 | 5.126 |
| hit_rate | 0.518 | 0.514 |
| turnover_ann | 34.14 | None |

- **Gate Sharpe (excess of T-bill): 0.472**
- Deflated Sharpe: **0.954** · PBO: **0.142** · Reality Check p: **0.02**
- PSR 0.98 · Info ratio 0.581 · Beta 1.023 · Up/Down capture 1.033/0.985
- Sharpe with 2× costs: 0.47 · Walk-forward efficiency: 0.847
- Bootstrap: {'p_sharpe_pos': 0.988, 'cagr_p05': 0.002, 'maxdd_p05': -0.7116, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.53, '2013': -0.96, '2014': -0.01, '2015': 0.26, '2016': 1.06, '2017': 1.89, '2018': -1.02, '2019': 0.92, '2020': 1.01, '2021': 0.31, '2022': 0.32, '2023': 0.79, '2024': 1.2, '2025': 2.69, '2026': -0.1}

![monthly](charts/H049_st_reversal_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.47, "ann_ret": 0.3832, "bars": 2182}, "bear": {"sharpe": -0.61, "ann_ret": -0.1822, "bars": 1564}, "calm": {"sharpe": 0.1, "ann_ret": 0.0226, "bars": 2005}, "stressed": {"sharpe": 0.88, "ann_ret": 0.2906, "bars": 1741}, "vix_lt_20": {"sharpe": 0.86, "ann_ret": 0.2167, "bars": 2813}, "vix_20_30": {"sharpe": -0.02, "ann_ret": -0.0046, "bars": 774}, "vix_ge_30": {"sharpe": -0.74, "ann_ret": -0.3454, "bars": 159}, "curve_inverted": {"sharpe": 0.74, "ann_ret": 0.1728, "bars": 614}, "curve_normal": {"sharpe": 0.5, "ann_ret": 0.1421, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0004, "1": 0.00069, "2": 0.00092, "3": 5e-05, "4": 0.00084}, "month": {"1": 0.00194, "2": 0.00059, "3": 0.00051, "4": 0.00091, "5": -0.00022, "6": -0.00019, "7": 0.00115, "8": 0.00058, "9": -0.00034, "10": 9e-05, "11": 0.00054, "12": 0.00158}}`

## Robustness
- **delay**: `{"sharpe": 0.513, "sharpe_delayed_1bar": 0.495, "retained": 0.965}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.511, "neighbour_median": 0.438, "share_positive": 1.0, "stability": 0.857}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.48, "sharpe_median": 0.524}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.532, "cagr": 0.1152, "max_dd": -0.428}, "vol_target_0.1": {"sharpe": 0.399, "cagr": 0.0381, "max_dd": -0.3017}, "vol_target_0.15": {"sharpe": 0.375, "cagr": 0.0487, "max_dd": -0.4256}, "vol_target_0.2": {"sharpe": 0.363, "cagr": 0.0563, "max_dd": -0.5324}, "dd_brake_0.1": {"sharpe": 0.555, "cagr": 0.0929, "max_dd": -0.3321}, "dd_brake_0.2": {"sharpe": 0.496, "cagr": 0.0898, "max_dd": -0.4127}, "equity_ma_41": {"sharpe": 0.288, "cagr": 0.0361, "max_dd": -0.4469}, "equity_ma_125": {"sharpe": 0.453, "cagr": 0.0702, "max_dd": -0.3455}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +11.7%, Sharpe 0.513, maks. düşüş -53.8%, MC P(≤−%50) 4.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -4.1% | -37.8% |
| euro_2011 | -25.3% | -25.7% |
| gold_crash_2013 | -24.4% | -28.4% |
| covid_2020 | -17.4% | -29.6% |
| rates_2022 | -21.6% | -30.6% |
| tariff_apr_2025 | -6.9% | -12.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.065 · -57% / (0.1, 0.2): 6/6 · 0.099 · -55% / (0.12, 0.25): 6/6 · 0.174 · -49% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 0.372 · -32% / 0.15: 6/6 · 0.378 · -45% / 0.25: 6/6 · 0.441 · -53% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.16 · -48% / 60: 6/6 · 0.013 · -62% / 90: 6/6 · 0.12 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/6 · 0.432 · -67% / 0.05: 3/6 · 0.467 · -59% / 0.07: 2/6 · 0.436 · -60% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/6 · 0.502 · -54% / 0.06: 0/6 · 0.504 · -55% / 0.08: 0/6 · 0.511 · -54% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 0.747 / OOS 1.409 — `st_reversal|lookback=21,top_n=5`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 0.87 / OOS -1.039 — `st_reversal|lookback=21,top_n=5`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 0.87 / OOS 0.554 — `st_reversal|lookback=10,top_n=3`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 0.949 / OOS 0.492 — `st_reversal|lookback=10,top_n=3`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 0.913 / OOS 0.163 — `st_reversal|lookback=10,top_n=3`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 0.728 / OOS 0.495 — `st_reversal|lookback=10,top_n=3`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS 0.547 / OOS 2.121 — `st_reversal|lookback=10,top_n=3`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS 0.542 / OOS 1.568 — `st_reversal|lookback=10,top_n=3`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.849 / OOS 2.442 — `st_reversal|lookback=10,top_n=3`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 1.151 / OOS 2.294 — `st_reversal|lookback=10,top_n=3`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.617 / OOS 0.27 — `st_reversal|lookback=10,top_n=3`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 1.477 / OOS -0.275 — `st_reversal|lookback=21,top_n=3`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=3: Sharpe 0.511
- st_reversal|lookback=21,top_n=5: Sharpe 0.476
- st_reversal|lookback=10,top_n=3: Sharpe 0.438
- st_reversal|lookback=5,top_n=5: Sharpe 0.394
- st_reversal|lookback=10,top_n=5: Sharpe 0.374
- st_reversal|lookback=5,top_n=3: Sharpe 0.305

## Current targets / signals
```json
{
 "SLV": 0.3333,
 "CPER": 0.3333,
 "COPX": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).