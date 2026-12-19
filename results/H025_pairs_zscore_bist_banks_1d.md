# H025 — pairs_zscore on bist_banks [1d]  🟡 WATCH

- Kind: strategy · Source: Gatev, Goetzmann & Rouwenhorst (2006) Pairs Trading; Vidyamurthy (2004)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 9 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 24 (failed: 0)
- Final variant: `pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 24 trials)
- OOS Sharpe (USD, excess of US T-bill) -1.5168939296545314 < 0.5
- OOS MaxDD -0.9474 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.341 < 0.85
- only 55% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H025_pairs_zscore_bist_banks_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | -0.004 | 0.2689 |
| vol | 0.0346 | 0.3477 |
| sharpe | -0.1 | 0.8587414080218154 |
| sharpe_excess_rf | -0.745 | None |
| sortino | -1.047 | 1.284 |
| max_dd | -0.1447 | -0.4523 |
| max_dd_bars | 2567 | 524 |
| calmar | -0.028 | 0.595 |
| ulcer | 0.0737 | 0.1865 |
| var95 | -0.0031 | -0.0316 |
| cvar95 | -0.0057 | -0.049 |
| omega | 0.972 | 1.165 |
| tail_ratio | 0.881 | 1.154 |
| skew | 0.588 | 0.183 |
| kurtosis | 20.001 | 4.425 |
| hit_rate | 0.24 | 0.507 |
| turnover_ann | 5.98 | None |

- **Gate Sharpe (USD, excess of US T-bill): -1.5168939296545314**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.371 · Info ratio -0.859 · Beta -0.006 · Up/Down capture -0.011/-0.011
- Sharpe with 2× costs: -0.44417976496990413 · Walk-forward efficiency: -0.144
- Bootstrap: {'p_sharpe_pos': 0.341, 'cagr_p05': -0.0194, 'maxdd_p05': -0.2405, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.05, '2017': -1.17, '2018': 0.38, '2019': 0.7, '2020': -0.88, '2021': 1.09, '2022': -0.0, '2023': -1.96, '2024': -0.93, '2025': 0.28, '2026': 0.67}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.2329 · Sharpe -1.392 · excess-rf Sharpe -1.517 · MaxDD -0.9474

![monthly](charts/H025_pairs_zscore_bist_banks_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.33, "ann_ret": -0.0095, "bars": 1828}, "bear": {"sharpe": 0.18, "ann_ret": 0.008, "bars": 970}, "calm": {"sharpe": -0.67, "ann_ret": -0.0215, "bars": 1478}, "stressed": {"sharpe": 0.45, "ann_ret": 0.0168, "bars": 1320}, "vix_lt_20": {"sharpe": -0.11, "ann_ret": -0.0042, "bars": 1949}, "vix_20_30": {"sharpe": -0.13, "ann_ret": -0.004, "bars": 695}, "vix_ge_30": {"sharpe": 1.02, "ann_ret": 0.0093, "bars": 154}, "curve_inverted": {"sharpe": -1.35, "ann_ret": -0.0271, "bars": 612}, "curve_normal": {"sharpe": 0.08, "ann_ret": 0.0032, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -5e-05, "1": 3e-05, "2": 9e-05, "3": -0.00012, "4": -1e-05}, "month": {"1": -0.00027, "2": 3e-05, "3": 0.0001, "4": -8e-05, "5": -2e-05, "6": 7e-05, "7": 0.0002, "8": -4e-05, "9": 5e-05, "10": -1e-05, "11": -0.00016, "12": -3e-05}}`

## Robustness
- **delay**: `{"sharpe": 0.021, "sharpe_delayed_1bar": 0.121, "retained": 5.676}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.021, "neighbour_median": 0.032, "share_positive": 0.6, "stability": 1.527}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.018, "sharpe_median": 0.091}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.1, "cagr": -0.004, "max_dd": -0.1447}, "vol_target_0.1": {"sharpe": -0.071, "cagr": -0.0058, "max_dd": -0.2598}, "vol_target_0.15": {"sharpe": -0.072, "cagr": -0.007, "max_dd": -0.2705}, "vol_target_0.2": {"sharpe": -0.083, "cagr": -0.0081, "max_dd": -0.2743}, "dd_brake_0.1": {"sharpe": -0.127, "cagr": -0.0047, "max_dd": -0.1246}, "dd_brake_0.2": {"sharpe": -0.1, "cagr": -0.004, "max_dd": -0.1447}, "equity_ma_42": {"sharpe": -0.082, "cagr": -0.0021, "max_dd": -0.1007}, "equity_ma_128": {"sharpe": -0.017, "cagr": -0.0008, "max_dd": -0.0946}, "best_by_calmar": "equity_ma_128"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.1%, Sharpe 0.021, maks. düşüş -35.3%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | +1.8% | -2.9% |
| lira_aug_2018 | +0.4% | -2.5% |
| covid_2020 | +8.5% | -2.6% |
| agbal_mar_2021 | -0.2% | -1.2% |
| lira_dec_2021 | -1.1% | -4.9% |
| earthquake_2023 | -0.9% | -3.7% |
| imamoglu_mar_2025 | -4.1% | -5.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 0.011 · -15% / (0.1, 0.2): 5/7 · -0.053 · -19% / (0.12, 0.25): 4/7 · -0.088 · -21% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/7 · 0.014 · -34% / 0.15: 0/7 · 0.028 · -34% / 0.25: 0/7 · 0.021 · -35% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · -1.98 · -77% / 60: 4/7 · -1.532 · -72% / 90: 4/7 · -1.002 · -59% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/7 · 0.014 · -35% / 0.05: 0/7 · 0.021 · -35% / 0.07: 0/7 · 0.021 · -35% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · -0.341 · -44% / 0.06: 3/7 · -0.115 · -40% / 0.08: 3/7 · -0.094 · -40% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 0.597 / OOS 0.0 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 0.597 / OOS 0.0 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 0.298 / OOS 1.159 — `pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ols`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 0.486 / OOS -0.265 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 0.452 / OOS 0.582 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 0.506 / OOS -3.585 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2023-12-20 00:00:00 → 2024-06-28 00:00:00: IS 0.798 / OOS -0.452 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2024-07-01 00:00:00 → 2024-12-30 00:00:00: IS 0.582 / OOS -1.726 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2024-12-31 00:00:00 → 2025-07-08 00:00:00: IS 0.542 / OOS 0.172 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2025-07-09 00:00:00 → 2026-01-07 00:00:00: IS 0.509 / OOS 0.191 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2026-01-08 00:00:00 → 2026-07-16 00:00:00: IS 0.662 / OOS 1.16 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ratio`
- 2026-07-17 00:00:00 → 2026-12-18 00:00:00: IS 0.791 / OOS 0.369 — `pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio`

## Best variants (full sample, reference only)
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe 0.121
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio: Sharpe 0.106
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ratio: Sharpe 0.099
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ratio: Sharpe 0.069
- pairs_zscore|form=126,entry_z=1.5,min_corr=0.8,hedge=ratio: Sharpe 0.032
- pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio: Sharpe 0.021
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.8,hedge=ratio: Sharpe -0.01
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols: Sharpe -0.102
- pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ols: Sharpe -0.113
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe -0.133

## Current targets / signals
```json
{
 "VAKBN.IS": 0.25,
 "ALBRK.IS": 0.05,
 "TSKB.IS": -0.05,
 "AKBNK.IS": -0.1,
 "GARAN.IS": -0.15
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).