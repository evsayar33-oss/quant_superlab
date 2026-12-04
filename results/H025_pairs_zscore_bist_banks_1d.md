# H025 — pairs_zscore on bist_banks [1d]  ❌ REJECT

- Kind: strategy · Source: Gatev, Goetzmann & Rouwenhorst (2006) Pairs Trading; Vidyamurthy (2004)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 9 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 24 (failed: 0)
- Final variant: `pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio`

## Verdict reasons
- DSR 0.016 < 0.9 (luck not excluded after 24 trials)
- OOS Sharpe (USD, excess of US T-bill) -1.52 < 0.5
- OOS MaxDD -0.948 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.258 < 0.85
- only 27% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H025_pairs_zscore_bist_banks_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | -0.006 | 0.2847 |
| vol | 0.0342 | 0.3482 |
| sharpe | -0.159 | 0.893 |
| sharpe_excess_rf | -0.809 | None |
| sortino | -1.114 | 1.338 |
| max_dd | -0.1747 | -0.4523 |
| max_dd_bars | 2555 | 524 |
| calmar | -0.034 | 0.63 |
| ulcer | 0.0948 | 0.1856 |
| var95 | -0.0032 | -0.0316 |
| cvar95 | -0.0057 | -0.0489 |
| omega | 0.956 | 1.172 |
| tail_ratio | 0.874 | 1.158 |
| skew | 0.218 | 0.181 |
| kurtosis | 16.838 | 4.404 |
| hit_rate | 0.234 | 0.508 |
| turnover_ann | 5.95 | None |

- **Gate Sharpe (USD, excess of US T-bill): -1.52**
- Deflated Sharpe: **0.016** · PBO: **0.704** · Reality Check p: **0.992**
- PSR 0.301 · Info ratio -0.899 · Beta -0.007 · Up/Down capture -0.013/-0.012
- Sharpe with 2× costs: -0.504 · Walk-forward efficiency: -0.233
- Bootstrap: {'p_sharpe_pos': 0.258, 'cagr_p05': -0.0221, 'maxdd_p05': -0.2542, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.07, '2017': -1.17, '2018': -0.09, '2019': 0.7, '2020': -0.88, '2021': 0.0, '2022': -0.07, '2023': -1.96, '2024': -0.82, '2025': -0.36, '2026': 0.99}
- In USD: CAGR -0.2339 · Sharpe -1.396 · excess-rf Sharpe -1.52 · MaxDD -0.948

![monthly](charts/H025_pairs_zscore_bist_banks_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.32, "ann_ret": -0.0094, "bars": 1828}, "bear": {"sharpe": 0.05, "ann_ret": 0.0022, "bars": 959}, "calm": {"sharpe": -0.53, "ann_ret": -0.0173, "bars": 1473}, "stressed": {"sharpe": 0.22, "ann_ret": 0.0079, "bars": 1314}, "vix_lt_20": {"sharpe": -0.15, "ann_ret": -0.0056, "bars": 1947}, "vix_20_30": {"sharpe": -0.31, "ann_ret": -0.0084, "bars": 686}, "vix_ge_30": {"sharpe": 1.04, "ann_ret": 0.01, "bars": 154}, "curve_inverted": {"sharpe": -1.27, "ann_ret": -0.0256, "bars": 612}, "curve_normal": {"sharpe": 0.01, "ann_ret": 0.0003, "bars": 2175}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00011, "1": 4e-05, "2": 0.0001, "3": -0.00014, "4": 1e-05}, "month": {"1": -0.00023, "2": 1e-05, "3": 0.0001, "4": -7e-05, "5": -3e-05, "6": 7e-05, "7": 0.00019, "8": -4e-05, "9": 5e-05, "10": -1e-05, "11": -0.00028, "12": -1e-05}}`

## Robustness
- **delay**: `{"sharpe": 0.036, "sharpe_delayed_1bar": 0.132, "retained": 3.716}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.035, "neighbour_median": 0.041, "share_positive": 0.6, "stability": 1.159}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.099, "sharpe_median": 0.131}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.159, "cagr": -0.006, "max_dd": -0.1747}, "vol_target_0.1": {"sharpe": -0.134, "cagr": -0.0096, "max_dd": -0.2943}, "vol_target_0.15": {"sharpe": -0.13, "cagr": -0.0108, "max_dd": -0.3176}, "vol_target_0.2": {"sharpe": -0.14, "cagr": -0.0118, "max_dd": -0.3242}, "dd_brake_0.1": {"sharpe": -0.224, "cagr": -0.0074, "max_dd": -0.1425}, "dd_brake_0.2": {"sharpe": -0.159, "cagr": -0.006, "max_dd": -0.1747}, "equity_ma_42": {"sharpe": -0.172, "cagr": -0.0043, "max_dd": -0.1183}, "equity_ma_127": {"sharpe": 0.007, "cagr": -0.0002, "max_dd": -0.0897}, "best_by_calmar": "equity_ma_127"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.0%, Sharpe 0.036, maks. düşüş -35.3%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | +1.8% | -2.9% |
| lira_aug_2018 | +0.4% | -2.5% |
| covid_2020 | +8.5% | -2.6% |
| agbal_mar_2021 | -0.2% | -1.2% |
| lira_dec_2021 | -1.1% | -4.9% |
| earthquake_2023 | -0.9% | -3.7% |
| imamoglu_mar_2025 | -4.1% | -5.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 0.011 · -15% / (0.1, 0.2): 5/7 · -0.053 · -19% / (0.12, 0.25): 4/7 · -0.078 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/7 · 0.029 · -34% / 0.15: 0/7 · 0.042 · -34% / 0.25: 0/7 · 0.036 · -35% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · -1.983 · -77% / 60: 4/7 · -1.534 · -71% / 90: 4/7 · -1.004 · -59% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/7 · 0.028 · -35% / 0.05: 0/7 · 0.036 · -35% / 0.07: 0/7 · 0.036 · -35% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · -0.326 · -44% / 0.06: 3/7 · -0.101 · -40% / 0.08: 3/7 · -0.079 · -40% |

## Walk-forward windows
- 2020-11-11 00:00:00 → 2021-05-10 00:00:00: IS 0.597 / OOS 0.0 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2021-05-11 00:00:00 → 2021-11-17 00:00:00: IS 0.597 / OOS 0.0 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2021-11-18 00:00:00 → 2022-05-18 00:00:00: IS 0.229 / OOS 0.862 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2022-05-20 00:00:00 → 2022-11-18 00:00:00: IS 0.519 / OOS -0.353 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2022-11-21 00:00:00 → 2023-05-25 00:00:00: IS 0.453 / OOS 0.584 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2023-05-26 00:00:00 → 2023-11-24 00:00:00: IS 0.506 / OOS -3.599 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols`
- 2023-11-27 00:00:00 → 2024-05-30 00:00:00: IS 0.621 / OOS -0.454 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2024-05-31 00:00:00 → 2024-12-03 00:00:00: IS 0.57 / OOS -1.349 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2024-12-04 00:00:00 → 2025-06-10 00:00:00: IS 0.54 / OOS -0.66 — `pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 0.519 / OOS 0.637 — `pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ratio`
- 2025-12-09 00:00:00 → 2026-06-15 00:00:00: IS 0.643 / OOS 0.751 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ratio`
- 2026-06-16 00:00:00 → 2026-12-02 00:00:00: IS 0.73 / OOS 0.871 — `pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio`

## Best variants (full sample, reference only)
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe 0.135
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio: Sharpe 0.118
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ratio: Sharpe 0.111
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ratio: Sharpe 0.076
- pairs_zscore|form=126,entry_z=1.5,min_corr=0.8,hedge=ratio: Sharpe 0.041
- pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio: Sharpe 0.035
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.8,hedge=ratio: Sharpe -0.0
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.8,hedge=ols: Sharpe -0.102
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe -0.111
- pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ols: Sharpe -0.114

## Current targets / signals
```json
{
 "AKBNK.IS": 0.2,
 "TSKB.IS": 0.05,
 "GARAN.IS": -0.25
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).