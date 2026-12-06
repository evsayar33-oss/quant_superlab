# H033 — ts_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.1`

## Verdict reasons
- DSR 0.787 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.115 < 0.5
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H033_ts_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0253 | 0.0833 |
| vol | 0.0775 | 0.2482 |
| sharpe | 0.361 | 0.447 |
| sharpe_excess_rf | 0.115 | None |
| sortino | 0.154 | 0.624 |
| max_dd | -0.2112 | -0.4505 |
| max_dd_bars | 1088 | 890 |
| calmar | 0.12 | 0.185 |
| ulcer | 0.0869 | 0.1715 |
| var95 | -0.0074 | -0.0241 |
| cvar95 | -0.0126 | -0.0368 |
| omega | 1.079 | 1.081 |
| tail_ratio | 1.01 | 1.006 |
| skew | -1.039 | -0.463 |
| kurtosis | 11.814 | 5.227 |
| hit_rate | 0.444 | 0.522 |
| turnover_ann | 1.89 | None |

- **Gate Sharpe (excess of T-bill): 0.115**
- Deflated Sharpe: **0.787** · PBO: **0.517** · Reality Check p: **0.868**
- PSR 0.9 · Info ratio -0.431 · Beta 0.248 · Up/Down capture 0.248/0.247
- Sharpe with 2× costs: 0.349 · Walk-forward efficiency: 1.074
- Bootstrap: {'p_sharpe_pos': 0.897, 'cagr_p05': -0.0091, 'maxdd_p05': -0.3246, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.72, '2015': -1.18, '2016': 0.03, '2017': 1.06, '2018': -0.4, '2019': 0.75, '2020': 0.68, '2021': -0.08, '2022': -0.98, '2023': -1.9, '2024': 0.4, '2025': 2.7, '2026': -0.11}

![monthly](charts/H033_ts_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.82, "ann_ret": 0.0739, "bars": 2038}, "bear": {"sharpe": -1.01, "ann_ret": -0.0497, "bars": 1205}, "calm": {"sharpe": 0.86, "ann_ret": 0.0527, "bars": 1712}, "stressed": {"sharpe": 0.0, "ann_ret": 0.0004, "bars": 1531}, "vix_lt_20": {"sharpe": 0.73, "ann_ret": 0.0512, "bars": 2353}, "vix_20_30": {"sharpe": -0.05, "ann_ret": -0.0036, "bars": 731}, "vix_ge_30": {"sharpe": -1.19, "ann_ret": -0.1708, "bars": 159}, "curve_inverted": {"sharpe": -0.25, "ann_ret": -0.0177, "bars": 614}, "curve_normal": {"sharpe": 0.49, "ann_ret": 0.0386, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0003, "1": 0.00022, "2": 0.00029, "3": -0.0002, "4": -5e-05}, "month": {"1": 0.00032, "2": 3e-05, "3": -8e-05, "4": 0.00017, "5": -7e-05, "6": -0.00016, "7": 0.00044, "8": 0.00028, "9": -9e-05, "10": -6e-05, "11": 0.00017, "12": 0.00042}}`

## Robustness
- **delay**: `{"sharpe": 0.335, "sharpe_delayed_1bar": 0.293, "retained": 0.876}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.324, "neighbour_median": 0.324, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.331, "sharpe_median": 0.347}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.361, "cagr": 0.0253, "max_dd": -0.2112}, "vol_target_0.1": {"sharpe": 0.308, "cagr": 0.0247, "max_dd": -0.2988}, "vol_target_0.15": {"sharpe": 0.274, "cagr": 0.0263, "max_dd": -0.362}, "vol_target_0.2": {"sharpe": 0.306, "cagr": 0.0334, "max_dd": -0.3805}, "dd_brake_0.1": {"sharpe": 0.335, "cagr": 0.0215, "max_dd": -0.1596}, "dd_brake_0.2": {"sharpe": 0.356, "cagr": 0.0248, "max_dd": -0.2081}, "equity_ma_41": {"sharpe": 0.382, "cagr": 0.0217, "max_dd": -0.1071}, "equity_ma_125": {"sharpe": 0.358, "cagr": 0.0216, "max_dd": -0.1397}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +1.7%, Sharpe 0.335, maks. düşüş -14.4%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -5.7% | -7.8% |
| gold_crash_2013 | -0.8% | -1.6% |
| covid_2020 | -3.8% | -8.7% |
| rates_2022 | -3.1% | -4.0% |
| tariff_apr_2025 | -1.9% | -3.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/5 · 0.262 · -12% / (0.1, 0.2): 0/5 · 0.213 · -15% / (0.12, 0.25): 0/5 · 0.255 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/5 · 0.314 · -14% / 0.15: 1/5 · 0.331 · -14% / 0.25: 0/5 · 0.335 · -14% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.133 · -21% / 60: 5/5 · 0.056 · -15% / 90: 5/5 · 0.114 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.335 · -14% / 0.05: 0/5 · 0.335 · -14% / 0.07: 0/5 · 0.335 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/5 · 0.296 · -15% / 0.06: 0/5 · 0.328 · -15% / 0.08: 0/5 · 0.333 · -15% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.639 / OOS 0.542 — `ts_momentum|lookback=126,vol_target=0.15`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 0.821 / OOS -1.401 — `ts_momentum|lookback=126,vol_target=0.1`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.653 / OOS -1.214 — `ts_momentum|lookback=126,vol_target=0.15`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.505 / OOS -2.235 — `ts_momentum|lookback=252,vol_target=0.15`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.268 / OOS -2.475 — `ts_momentum|lookback=252,vol_target=0.15`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.294 / OOS -1.547 — `ts_momentum|lookback=63,vol_target=0.1`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS -0.234 / OOS 1.289 — `ts_momentum|lookback=252,vol_target=0.15`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS -0.066 / OOS 0.022 — `ts_momentum|lookback=63,vol_target=0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.158 / OOS 1.839 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.671 / OOS 3.034 — `ts_momentum|lookback=126,vol_target=0.15`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.27 / OOS 0.726 — `ts_momentum|lookback=126,vol_target=0.15`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 1.249 / OOS -1.164 — `ts_momentum|lookback=252,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.47
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.47
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.324
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.324
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.236
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.236

## Current targets / signals
```json
{
 "CPER": 0.0458,
 "GDX": 0.0247
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).