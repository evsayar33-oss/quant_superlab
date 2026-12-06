# H049 — st_reversal on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=21,top_n=3`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.478 < 0.5

## Walk-forward out-of-sample
![equity](charts/H049_st_reversal_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.1169 | 0.0532 |
| vol | 0.2763 | 0.2448 |
| sharpe | 0.538 | 0.335 |
| sharpe_excess_rf | 0.478 | None |
| sortino | 0.699 | 0.465 |
| max_dd | -0.4296 | -0.5898 |
| max_dd_bars | 1113 | 2115 |
| calmar | 0.272 | 0.09 |
| ulcer | 0.1749 | 0.2756 |
| var95 | -0.026 | -0.0237 |
| cvar95 | -0.0391 | -0.0364 |
| omega | 1.101 | 1.06 |
| tail_ratio | 1.028 | 1.012 |
| skew | 0.318 | -0.457 |
| kurtosis | 8.357 | 5.119 |
| hit_rate | 0.518 | 0.515 |
| turnover_ann | 34.15 | None |

- **Gate Sharpe (excess of T-bill): 0.478**
- Deflated Sharpe: **0.957** · PBO: **0.154** · Reality Check p: **0.014**
- PSR 0.981 · Info ratio 0.571 · Beta 1.023 · Up/Down capture 1.032/0.985
- Sharpe with 2× costs: 0.476 · Walk-forward efficiency: 0.858
- Bootstrap: {'p_sharpe_pos': 0.991, 'cagr_p05': 0.0045, 'maxdd_p05': -0.7099, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.5, '2013': -0.96, '2014': -0.02, '2015': 0.26, '2016': 1.06, '2017': 1.89, '2018': -1.02, '2019': 0.91, '2020': 1.01, '2021': 0.3, '2022': 0.32, '2023': 0.79, '2024': 1.2, '2025': 2.69, '2026': -0.01}

![monthly](charts/H049_st_reversal_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.47, "ann_ret": 0.3832, "bars": 2182}, "bear": {"sharpe": -0.6, "ann_ret": -0.1781, "bars": 1566}, "calm": {"sharpe": 0.1, "ann_ret": 0.0219, "bars": 2005}, "stressed": {"sharpe": 0.9, "ann_ret": 0.2946, "bars": 1743}, "vix_lt_20": {"sharpe": 0.87, "ann_ret": 0.2191, "bars": 2815}, "vix_20_30": {"sharpe": -0.02, "ann_ret": -0.0061, "bars": 774}, "vix_ge_30": {"sharpe": -0.74, "ann_ret": -0.3455, "bars": 159}, "curve_inverted": {"sharpe": 0.74, "ann_ret": 0.1725, "bars": 614}, "curve_normal": {"sharpe": 0.51, "ann_ret": 0.144, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00039, "1": 0.00069, "2": 0.00095, "3": 7e-05, "4": 0.00083}, "month": {"1": 0.00191, "2": 0.00059, "3": 0.00051, "4": 0.00091, "5": -0.00022, "6": -0.00016, "7": 0.00115, "8": 0.00058, "9": -0.00034, "10": 9e-05, "11": 0.00054, "12": 0.00165}}`

## Robustness
- **delay**: `{"sharpe": 0.517, "sharpe_delayed_1bar": 0.499, "retained": 0.965}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.516, "neighbour_median": 0.445, "share_positive": 1.0, "stability": 0.863}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.49, "sharpe_median": 0.525}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.538, "cagr": 0.1169, "max_dd": -0.4296}, "vol_target_0.1": {"sharpe": 0.398, "cagr": 0.038, "max_dd": -0.3026}, "vol_target_0.15": {"sharpe": 0.376, "cagr": 0.0488, "max_dd": -0.4266}, "vol_target_0.2": {"sharpe": 0.365, "cagr": 0.0567, "max_dd": -0.5335}, "dd_brake_0.1": {"sharpe": 0.556, "cagr": 0.0931, "max_dd": -0.3292}, "dd_brake_0.2": {"sharpe": 0.503, "cagr": 0.0915, "max_dd": -0.3936}, "equity_ma_41": {"sharpe": 0.279, "cagr": 0.0344, "max_dd": -0.4526}, "equity_ma_125": {"sharpe": 0.452, "cagr": 0.0701, "max_dd": -0.3455}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +11.8%, Sharpe 0.517, maks. düşüş -53.8%, MC P(≤−%50) 4.2%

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
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 0.374 · -32% / 0.15: 6/6 · 0.381 · -45% / 0.25: 6/6 · 0.443 · -53% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.159 · -48% / 60: 6/6 · 0.013 · -62% / 90: 6/6 · 0.12 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/6 · 0.437 · -67% / 0.05: 3/6 · 0.472 · -59% / 0.07: 2/6 · 0.441 · -60% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/6 · 0.507 · -54% / 0.06: 0/6 · 0.509 · -55% / 0.08: 0/6 · 0.516 · -54% |

## Walk-forward windows
- 2020-12-17 00:00:00 → 2021-06-17 00:00:00: IS 0.774 / OOS 0.721 — `st_reversal|lookback=21,top_n=5`
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.784 / OOS -0.754 — `st_reversal|lookback=21,top_n=5`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.85 / OOS 0.646 — `st_reversal|lookback=10,top_n=3`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.945 / OOS 0.482 — `st_reversal|lookback=10,top_n=3`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.908 / OOS 0.152 — `st_reversal|lookback=10,top_n=3`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.72 / OOS 0.563 — `st_reversal|lookback=10,top_n=3`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.548 / OOS 2.016 — `st_reversal|lookback=10,top_n=3`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.527 / OOS 1.8 — `st_reversal|lookback=10,top_n=3`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.87 / OOS 2.3 — `st_reversal|lookback=10,top_n=3`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 1.145 / OOS 2.357 — `st_reversal|lookback=10,top_n=3`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.622 / OOS 0.14 — `st_reversal|lookback=10,top_n=3`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 1.435 / OOS 0.032 — `st_reversal|lookback=21,top_n=3`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=3: Sharpe 0.516
- st_reversal|lookback=21,top_n=5: Sharpe 0.484
- st_reversal|lookback=10,top_n=3: Sharpe 0.445
- st_reversal|lookback=5,top_n=5: Sharpe 0.403
- st_reversal|lookback=10,top_n=5: Sharpe 0.381
- st_reversal|lookback=5,top_n=3: Sharpe 0.313

## Current targets / signals
```json
{
 "SLV": 0.3333,
 "CPER": 0.3333,
 "COPX": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).