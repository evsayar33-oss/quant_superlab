# H049 — st_reversal on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=21,top_n=3`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.46532530696997715 < 0.5

## Walk-forward out-of-sample
![equity](charts/H049_st_reversal_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.1132 | 0.0494 |
| vol | 0.2768 | 0.2454 |
| sharpe | 0.526 | 0.3197541788766498 |
| sharpe_excess_rf | 0.465 | None |
| sortino | 0.68 | 0.444 |
| max_dd | -0.4296 | -0.5898 |
| max_dd_bars | 1113 | 2115 |
| calmar | 0.264 | 0.084 |
| ulcer | 0.1756 | 0.276 |
| var95 | -0.0262 | -0.0238 |
| cvar95 | -0.0393 | -0.0366 |
| omega | 1.099 | 1.057 |
| tail_ratio | 1.022 | 1.015 |
| skew | 0.31 | -0.463 |
| kurtosis | 8.292 | 5.089 |
| hit_rate | 0.518 | 0.514 |
| turnover_ann | 34.11 | None |

- **Gate Sharpe (excess of T-bill): 0.46532530696997715**
- Deflated Sharpe: **0.9488316897167556** · PBO: **0.17183251767264818** · Reality Check p: **0.023952095808383235**
- PSR 0.979 · Info ratio 0.573 · Beta 1.023 · Up/Down capture 1.032/0.985
- Sharpe with 2× costs: 0.4638600783632835 · Walk-forward efficiency: 0.812
- Bootstrap: {'p_sharpe_pos': 0.993, 'cagr_p05': 0.0049, 'maxdd_p05': -0.7158, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.5, '2013': -0.96, '2014': -0.02, '2015': 0.26, '2016': 1.06, '2017': 1.89, '2018': -1.02, '2019': 0.91, '2020': 1.01, '2021': 0.3, '2022': 0.32, '2023': 0.79, '2024': 1.2, '2025': 2.69, '2026': -0.11}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H049_st_reversal_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.47, "ann_ret": 0.3832, "bars": 2182}, "bear": {"sharpe": -0.62, "ann_ret": -0.1837, "bars": 1576}, "calm": {"sharpe": 0.1, "ann_ret": 0.0219, "bars": 2005}, "stressed": {"sharpe": 0.87, "ann_ret": 0.2868, "bars": 1753}, "vix_lt_20": {"sharpe": 0.86, "ann_ret": 0.2181, "bars": 2816}, "vix_20_30": {"sharpe": -0.05, "ann_ret": -0.016, "bars": 783}, "vix_ge_30": {"sharpe": -0.74, "ann_ret": -0.3455, "bars": 159}, "curve_inverted": {"sharpe": 0.74, "ann_ret": 0.1725, "bars": 614}, "curve_normal": {"sharpe": 0.49, "ann_ret": 0.1402, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00032, "1": 0.00071, "2": 0.00097, "3": 5e-05, "4": 0.00081}, "month": {"1": 0.00191, "2": 0.00059, "3": 0.00051, "4": 0.00091, "5": -0.00022, "6": -0.00016, "7": 0.00115, "8": 0.00058, "9": -0.00034, "10": 9e-05, "11": 0.00054, "12": 0.00146}}`

## Robustness
- **delay**: `{"sharpe": 0.508, "sharpe_delayed_1bar": 0.49, "retained": 0.963}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.507, "neighbour_median": 0.439, "share_positive": 1.0, "stability": 0.865}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.495, "sharpe_median": 0.518}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.526, "cagr": 0.1132, "max_dd": -0.4296}, "vol_target_0.1": {"sharpe": 0.391, "cagr": 0.0372, "max_dd": -0.3025}, "vol_target_0.15": {"sharpe": 0.369, "cagr": 0.0476, "max_dd": -0.4266}, "vol_target_0.2": {"sharpe": 0.358, "cagr": 0.0551, "max_dd": -0.5335}, "dd_brake_0.1": {"sharpe": 0.547, "cagr": 0.0912, "max_dd": -0.3292}, "dd_brake_0.2": {"sharpe": 0.496, "cagr": 0.0896, "max_dd": -0.3936}, "equity_ma_41": {"sharpe": 0.278, "cagr": 0.0343, "max_dd": -0.4526}, "equity_ma_125": {"sharpe": 0.452, "cagr": 0.0699, "max_dd": -0.3455}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +11.5%, Sharpe 0.508, maks. düşüş -53.8%, MC P(≤−%50) 3.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -4.1% | -37.8% |
| euro_2011 | -25.3% | -25.7% |
| gold_crash_2013 | -24.4% | -29.7% |
| covid_2020 | -17.4% | -29.6% |
| rates_2022 | -21.6% | -30.6% |
| tariff_apr_2025 | -6.9% | -13.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.064 · -57% / (0.1, 0.2): 6/6 · 0.099 · -55% / (0.12, 0.25): 6/6 · 0.174 · -49% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 0.37 · -32% / 0.15: 6/6 · 0.376 · -45% / 0.25: 6/6 · 0.438 · -53% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.143 · -48% / 60: 6/6 · 0.013 · -62% / 90: 6/6 · 0.12 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/6 · 0.425 · -67% / 0.05: 3/6 · 0.463 · -59% / 0.07: 2/6 · 0.432 · -60% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/6 · 0.498 · -54% / 0.06: 0/6 · 0.5 · -55% / 0.08: 0/6 · 0.507 · -54% |

## Walk-forward windows
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.785 / OOS -0.754 — `st_reversal|lookback=21,top_n=5`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.85 / OOS 0.646 — `st_reversal|lookback=10,top_n=3`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.945 / OOS 0.482 — `st_reversal|lookback=10,top_n=3`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.908 / OOS 0.152 — `st_reversal|lookback=10,top_n=3`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.72 / OOS 0.563 — `st_reversal|lookback=10,top_n=3`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.548 / OOS 2.016 — `st_reversal|lookback=10,top_n=3`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.527 / OOS 1.801 — `st_reversal|lookback=10,top_n=3`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.87 / OOS 2.3 — `st_reversal|lookback=10,top_n=3`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 1.145 / OOS 2.357 — `st_reversal|lookback=10,top_n=3`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.622 / OOS 0.14 — `st_reversal|lookback=10,top_n=3`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 1.435 / OOS -0.031 — `st_reversal|lookback=21,top_n=3`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 1.253 / OOS -1.936 — `st_reversal|lookback=21,top_n=3`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=3: Sharpe 0.507
- st_reversal|lookback=21,top_n=5: Sharpe 0.475
- st_reversal|lookback=10,top_n=3: Sharpe 0.439
- st_reversal|lookback=5,top_n=5: Sharpe 0.394
- st_reversal|lookback=10,top_n=5: Sharpe 0.371
- st_reversal|lookback=5,top_n=3: Sharpe 0.307

## Current targets / signals
```json
{
 "SLV": 0.3333,
 "CPER": 0.3333,
 "PPLT": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).