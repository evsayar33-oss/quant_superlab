# H042 — gold_silver_ratio on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Gold/silver ratio mean reversion (relative value)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `gold_silver_ratio|z_n=504,entry=1.0,neutral=both`

## Verdict reasons
- DSR 0.388 < 0.9 (luck not excluded after 18 trials)
- OOS Sharpe (excess of T-bill) 0.071 < 0.5
- OOS MaxDD -0.5765 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.743 < 0.85
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H042_gold_silver_ratio_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0076 | 0.0503 |
| vol | 0.2217 | 0.2448 |
| sharpe | 0.145 | 0.323 |
| sharpe_excess_rf | 0.071 | None |
| sortino | 0.099 | 0.449 |
| max_dd | -0.5765 | -0.5898 |
| max_dd_bars | 3126 | 2115 |
| calmar | 0.013 | 0.085 |
| ulcer | 0.3577 | 0.2754 |
| var95 | -0.0223 | -0.0237 |
| cvar95 | -0.0361 | -0.0364 |
| omega | 1.037 | 1.058 |
| tail_ratio | 1.011 | 1.013 |
| skew | -0.306 | -0.456 |
| kurtosis | 10.298 | 5.126 |
| hit_rate | 0.239 | 0.514 |
| turnover_ann | 10.21 | None |

- **Gate Sharpe (excess of T-bill): 0.071**
- Deflated Sharpe: **0.388** · PBO: **0.666** · Reality Check p: **0.822**
- PSR 0.712 · Info ratio -0.274 · Beta 0.666 · Up/Down capture 0.579/0.589
- Sharpe with 2× costs: 0.122 · Walk-forward efficiency: 0.165
- Bootstrap: {'p_sharpe_pos': 0.743, 'cagr_p05': -0.0766, 'maxdd_p05': -0.8267, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.62, '2013': -0.74, '2014': -1.53, '2015': 1.52, '2016': 0.76, '2017': 0.09, '2018': 0.84, '2019': 0.05, '2020': 0.17, '2021': -0.32, '2022': 0.03, '2023': 0.24, '2024': 1.62, '2025': 1.86, '2026': -0.33}

![monthly](charts/H042_gold_silver_ratio_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.85, "ann_ret": 0.1824, "bars": 2182}, "bear": {"sharpe": -0.77, "ann_ret": -0.1772, "bars": 1564}, "calm": {"sharpe": -0.1, "ann_ret": -0.0156, "bars": 2005}, "stressed": {"sharpe": 0.32, "ann_ret": 0.0873, "bars": 1741}, "vix_lt_20": {"sharpe": 0.37, "ann_ret": 0.0676, "bars": 2813}, "vix_20_30": {"sharpe": -0.2, "ann_ret": -0.0525, "bars": 774}, "vix_ge_30": {"sharpe": -0.38, "ann_ret": -0.1814, "bars": 159}, "curve_inverted": {"sharpe": 0.49, "ann_ret": 0.1061, "bars": 614}, "curve_normal": {"sharpe": 0.08, "ann_ret": 0.0178, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00087, "1": -4e-05, "2": 0.00052, "3": -0.0004, "4": -0.00027}, "month": {"1": 0.00097, "2": -0.00033, "3": 0.00028, "4": 0.00081, "5": 0.00021, "6": -0.00103, "7": 0.00047, "8": 0.00019, "9": -0.00131, "10": -0.00034, "11": 0.00098, "12": 0.00067}}`

## Robustness
- **delay**: `{"sharpe": 0.335, "sharpe_delayed_1bar": 0.323, "retained": 0.962}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.335, "neighbour_median": 0.34, "share_positive": 1.0, "stability": 1.012}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.333, "sharpe_median": 0.337}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.145, "cagr": 0.0076, "max_dd": -0.5765}, "vol_target_0.1": {"sharpe": 0.106, "cagr": 0.0055, "max_dd": -0.4604}, "vol_target_0.15": {"sharpe": 0.099, "cagr": 0.0028, "max_dd": -0.5906}, "vol_target_0.2": {"sharpe": 0.112, "cagr": 0.0019, "max_dd": -0.6695}, "dd_brake_0.1": {"sharpe": 0.186, "cagr": 0.0158, "max_dd": -0.3942}, "dd_brake_0.2": {"sharpe": 0.078, "cagr": 0.0008, "max_dd": -0.4375}, "equity_ma_41": {"sharpe": 0.237, "cagr": 0.0237, "max_dd": -0.3794}, "equity_ma_125": {"sharpe": 0.009, "cagr": -0.0091, "max_dd": -0.4831}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.7%, Sharpe 0.335, maks. düşüş -71.5%, MC P(≤−%50) 6.7%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +2.8% | -37.8% |
| euro_2011 | -7.8% | -23.2% |
| gold_crash_2013 | -30.7% | -34.5% |
| covid_2020 | -19.3% | -35.7% |
| rates_2022 | -26.7% | -34.7% |
| tariff_apr_2025 | -6.9% | -12.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.387 · -27% / (0.1, 0.2): 6/6 · 0.203 · -43% / (0.12, 0.25): 6/6 · 0.289 · -37% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 0.192 · -45% / 0.15: 6/6 · 0.202 · -59% / 0.25: 6/6 · 0.279 · -69% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.293 · -46% / 60: 6/6 · 0.34 · -41% / 90: 6/6 · 0.38 · -46% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/6 · 0.344 · -73% / 0.05: 4/6 · 0.375 · -70% / 0.07: 3/6 · 0.356 · -70% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.327 · -70% / 0.06: 0/6 · 0.33 · -72% / 0.08: 0/6 · 0.336 · -72% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 0.629 / OOS 0.571 — `gold_silver_ratio|z_n=252,entry=2.0,neutral=both`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 0.703 / OOS -1.531 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 0.631 / OOS -0.217 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 0.508 / OOS 0.408 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=both`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 0.38 / OOS 0.456 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 0.348 / OOS -0.076 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS 0.149 / OOS 0.865 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS 0.347 / OOS 3.018 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.867 / OOS 1.689 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 1.127 / OOS 1.641 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.628 / OOS 0.244 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 1.262 / OOS -0.579 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=both`

## Best variants (full sample, reference only)
- gold_silver_ratio|z_n=504,entry=1.0,neutral=flat: Sharpe 0.384
- gold_silver_ratio|z_n=504,entry=2.0,neutral=both: Sharpe 0.354
- gold_silver_ratio|z_n=504,entry=1.5,neutral=both: Sharpe 0.34
- gold_silver_ratio|z_n=504,entry=1.0,neutral=both: Sharpe 0.335
- gold_silver_ratio|z_n=252,entry=1.5,neutral=flat: Sharpe 0.33
- gold_silver_ratio|z_n=252,entry=2.0,neutral=both: Sharpe 0.288
- gold_silver_ratio|z_n=252,entry=1.5,neutral=both: Sharpe 0.281
- gold_silver_ratio|z_n=252,entry=1.0,neutral=both: Sharpe 0.276
- gold_silver_ratio|z_n=126,entry=2.0,neutral=both: Sharpe 0.275
- gold_silver_ratio|z_n=126,entry=1.5,neutral=both: Sharpe 0.257

## Current targets / signals
```json
{
 "GLD": 0.25,
 "SLV": 0.25,
 "GDX": 0.25,
 "SIL": 0.25
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).