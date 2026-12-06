# H042 — gold_silver_ratio on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Gold/silver ratio mean reversion (relative value)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`

## Verdict reasons
- DSR 0.499 < 0.9 (luck not excluded after 18 trials)
- OOS Sharpe (excess of T-bill) 0.141 < 0.5
- OOS MaxDD -0.5353 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.802 < 0.85
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H042_gold_silver_ratio_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0235 | 0.0532 |
| vol | 0.2201 | 0.2448 |
| sharpe | 0.216 | 0.335 |
| sharpe_excess_rf | 0.141 | None |
| sortino | 0.198 | 0.465 |
| max_dd | -0.5353 | -0.5898 |
| max_dd_bars | 3076 | 2115 |
| calmar | 0.044 | 0.09 |
| ulcer | 0.3291 | 0.2756 |
| var95 | -0.0214 | -0.0237 |
| cvar95 | -0.0359 | -0.0364 |
| omega | 1.057 | 1.06 |
| tail_ratio | 1.039 | 1.012 |
| skew | -0.321 | -0.457 |
| kurtosis | 10.973 | 5.119 |
| hit_rate | 0.233 | 0.515 |
| turnover_ann | 10.41 | None |

- **Gate Sharpe (excess of T-bill): 0.141**
- Deflated Sharpe: **0.499** · PBO: **0.648** · Reality Check p: **0.806**
- PSR 0.797 · Info ratio -0.196 · Beta 0.647 · Up/Down capture 0.566/0.565
- Sharpe with 2× costs: 0.193 · Walk-forward efficiency: 0.246
- Bootstrap: {'p_sharpe_pos': 0.802, 'cagr_p05': -0.0623, 'maxdd_p05': -0.8034, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.52, '2013': -0.67, '2014': -1.53, '2015': 1.52, '2016': 0.76, '2017': 0.08, '2018': 0.84, '2019': 1.36, '2020': 0.09, '2021': -0.32, '2022': 0.02, '2023': 0.2, '2024': 1.62, '2025': 1.86, '2026': 0.06}

![monthly](charts/H042_gold_silver_ratio_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.88, "ann_ret": 0.1885, "bars": 2182}, "bear": {"sharpe": -0.65, "ann_ret": -0.1488, "bars": 1566}, "calm": {"sharpe": -0.07, "ann_ret": -0.0107, "bars": 2005}, "stressed": {"sharpe": 0.42, "ann_ret": 0.1147, "bars": 1743}, "vix_lt_20": {"sharpe": 0.52, "ann_ret": 0.0923, "bars": 2815}, "vix_20_30": {"sharpe": -0.24, "ann_ret": -0.0651, "bars": 774}, "vix_ge_30": {"sharpe": -0.41, "ann_ret": -0.1962, "bars": 159}, "curve_inverted": {"sharpe": 0.65, "ann_ret": 0.1384, "bars": 614}, "curve_normal": {"sharpe": 0.13, "ann_ret": 0.0298, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00095, "1": 6e-05, "2": 0.00062, "3": -0.00039, "4": -0.00025}, "month": {"1": 0.00095, "2": -0.00033, "3": 0.00028, "4": 0.00081, "5": 0.00021, "6": -0.00114, "7": 0.00047, "8": 0.00043, "9": -0.00071, "10": -0.00034, "11": 0.00091, "12": 0.00076}}`

## Robustness
- **delay**: `{"sharpe": 0.158, "sharpe_delayed_1bar": 0.363, "retained": 2.3}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.155, "neighbour_median": 0.19, "share_positive": 0.8, "stability": 1.222}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.155, "sharpe_median": 0.16}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.216, "cagr": 0.0235, "max_dd": -0.5353}, "vol_target_0.1": {"sharpe": 0.135, "cagr": 0.009, "max_dd": -0.4408}, "vol_target_0.15": {"sharpe": 0.137, "cagr": 0.009, "max_dd": -0.5627}, "vol_target_0.2": {"sharpe": 0.157, "cagr": 0.0112, "max_dd": -0.6344}, "dd_brake_0.1": {"sharpe": 0.228, "cagr": 0.0215, "max_dd": -0.3699}, "dd_brake_0.2": {"sharpe": 0.192, "cagr": 0.0173, "max_dd": -0.3881}, "equity_ma_41": {"sharpe": 0.261, "cagr": 0.0266, "max_dd": -0.4066}, "equity_ma_125": {"sharpe": 0.045, "cagr": -0.0039, "max_dd": -0.4438}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.8%, Sharpe 0.158, maks. düşüş -62.9%, MC P(≤−%50) 2.9%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -10.2% | -33.7% |
| euro_2011 | -9.5% | -18.8% |
| gold_crash_2013 | -31.6% | -35.8% |
| covid_2020 | -19.5% | -35.7% |
| rates_2022 | -19.6% | -28.5% |
| tariff_apr_2025 | -6.9% | -12.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · -0.109 · -27% / (0.1, 0.2): 6/6 · -0.216 · -36% / (0.12, 0.25): 6/6 · -0.195 · -38% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · -0.166 · -56% / 0.15: 6/6 · -0.039 · -61% / 0.25: 6/6 · 0.074 · -65% |
| Kasa eğrisi filtresi | ✅ geçti | 30: 5/6 · 0.193 · -44% / 60: 6/6 · 0.328 · -41% / 90: 6/6 · 0.273 · -37% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/6 · 0.163 · -68% / 0.05: 2/6 · 0.148 · -69% / 0.07: 1/6 · 0.152 · -68% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.135 · -65% / 0.06: 0/6 · 0.141 · -66% / 0.08: 0/6 · 0.158 · -64% |

## Walk-forward windows
- 2020-12-17 00:00:00 → 2021-06-17 00:00:00: IS 0.657 / OOS 0.106 — `gold_silver_ratio|z_n=252,entry=2.0,neutral=both`
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.65 / OOS -1.301 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.614 / OOS -0.224 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.49 / OOS 0.472 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=both`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.376 / OOS 0.414 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.337 / OOS -0.06 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.149 / OOS 0.838 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.342 / OOS 3.058 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.867 / OOS 1.689 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 1.126 / OOS 1.802 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.662 / OOS -0.069 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 1.213 / OOS 0.403 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`

## Best variants (full sample, reference only)
- gold_silver_ratio|z_n=504,entry=1.0,neutral=flat: Sharpe 0.384
- gold_silver_ratio|z_n=504,entry=2.0,neutral=both: Sharpe 0.363
- gold_silver_ratio|z_n=504,entry=1.5,neutral=both: Sharpe 0.349
- gold_silver_ratio|z_n=252,entry=1.5,neutral=flat: Sharpe 0.345
- gold_silver_ratio|z_n=504,entry=1.0,neutral=both: Sharpe 0.345
- gold_silver_ratio|z_n=252,entry=2.0,neutral=both: Sharpe 0.298
- gold_silver_ratio|z_n=252,entry=1.5,neutral=both: Sharpe 0.291
- gold_silver_ratio|z_n=252,entry=1.0,neutral=both: Sharpe 0.286
- gold_silver_ratio|z_n=126,entry=2.0,neutral=both: Sharpe 0.285
- gold_silver_ratio|z_n=126,entry=1.5,neutral=both: Sharpe 0.266

## Current targets / signals
```json
{
 "SLV": 0.5,
 "SIL": 0.5
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).