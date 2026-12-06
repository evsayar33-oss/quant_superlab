# H044 — cot_contrarian on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Speculator positioning extremes are contrarian (Wang 2003; Sanders, Boris & Manfredo 2004)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 9 (failed: 0)
- Final variant: `cot_contrarian|look=156,thr=1.5`

## Verdict reasons
- DSR 0.776 < 0.9 (luck not excluded after 9 trials)
- OOS Sharpe (excess of T-bill) 0.136 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H044_cot_contrarian_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0259 | 0.0478 |
| vol | 0.1081 | 0.2214 |
| sharpe | 0.29 | 0.322 |
| sharpe_excess_rf | 0.136 | None |
| sortino | 0.191 | 0.444 |
| max_dd | -0.306 | -0.4721 |
| max_dd_bars | 1291 | 2108 |
| calmar | 0.085 | 0.101 |
| ulcer | 0.0821 | 0.2221 |
| var95 | -0.0092 | -0.0211 |
| cvar95 | -0.0173 | -0.0327 |
| omega | 1.069 | 1.059 |
| tail_ratio | 1.119 | 1.028 |
| skew | -0.339 | -0.69 |
| kurtosis | 11.408 | 8.588 |
| hit_rate | 0.38 | 0.528 |
| turnover_ann | 2.38 | None |

- **Gate Sharpe (excess of T-bill): 0.136**
- Deflated Sharpe: **0.776** · PBO: **0.509** · Reality Check p: **0.95**
- PSR 0.868 · Info ratio -0.254 · Beta 0.366 · Up/Down capture 0.35/0.344
- Sharpe with 2× costs: 0.275 · Walk-forward efficiency: 0.465
- Bootstrap: {'p_sharpe_pos': 0.88, 'cagr_p05': -0.0192, 'maxdd_p05': -0.4795, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.32, '2013': -1.06, '2014': 1.11, '2015': -1.34, '2016': 0.89, '2017': 2.32, '2018': -0.16, '2019': 1.37, '2020': 0.86, '2021': 0.29, '2022': 0.27, '2023': -0.27, '2024': -1.29, '2025': 2.74, '2026': -0.67}

![monthly](charts/H044_cot_contrarian_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.27, "ann_ret": 0.1226, "bars": 2225}, "bear": {"sharpe": -0.83, "ann_ret": -0.1018, "bars": 1523}, "calm": {"sharpe": 0.28, "ann_ret": 0.0239, "bars": 1973}, "stressed": {"sharpe": 0.31, "ann_ret": 0.0397, "bars": 1775}, "vix_lt_20": {"sharpe": 0.57, "ann_ret": 0.0497, "bars": 2815}, "vix_20_30": {"sharpe": -0.04, "ann_ret": -0.006, "bars": 774}, "vix_ge_30": {"sharpe": -0.59, "ann_ret": -0.1106, "bars": 159}, "curve_inverted": {"sharpe": -0.11, "ann_ret": -0.0053, "bars": 615}, "curve_normal": {"sharpe": 0.33, "ann_ret": 0.0386, "bars": 3133}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 6e-05, "1": 1e-05, "2": 0.00043, "3": -0.00012, "4": 0.00024}, "month": {"1": 0.00101, "2": 0.00054, "3": -2e-05, "4": 0.00016, "5": 5e-05, "6": -0.0006, "7": 0.00034, "8": 0.00024, "9": -0.00032, "10": 1e-05, "11": -0.00027, "12": 0.00042}}`

## Robustness
- **delay**: `{"sharpe": 0.294, "sharpe_delayed_1bar": 0.292, "retained": 0.995}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.291, "neighbour_median": 0.255, "share_positive": 1.0, "stability": 0.876}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.292, "sharpe_median": 0.295}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.29, "cagr": 0.0259, "max_dd": -0.306}, "vol_target_0.1": {"sharpe": 0.326, "cagr": 0.029, "max_dd": -0.2825}, "vol_target_0.15": {"sharpe": 0.292, "cagr": 0.031, "max_dd": -0.3195}, "vol_target_0.2": {"sharpe": 0.245, "cagr": 0.0268, "max_dd": -0.3834}, "dd_brake_0.1": {"sharpe": 0.225, "cagr": 0.0171, "max_dd": -0.2343}, "dd_brake_0.2": {"sharpe": 0.293, "cagr": 0.0257, "max_dd": -0.2744}, "equity_ma_41": {"sharpe": 0.262, "cagr": 0.0165, "max_dd": -0.1312}, "equity_ma_125": {"sharpe": 0.345, "cagr": 0.0226, "max_dd": -0.1705}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.8%, Sharpe 0.294, maks. düşüş -30.3%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -18.7% | -26.9% |
| euro_2011 | -3.8% | -6.6% |
| gold_crash_2013 | -14.5% | -15.3% |
| covid_2020 | -5.4% | -11.3% |
| rates_2022 | -7.3% | -16.8% |
| tariff_apr_2025 | -0.4% | -1.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.108 · -17% / (0.1, 0.2): 4/6 · 0.114 · -23% / (0.12, 0.25): 2/6 · 0.131 · -26% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.301 · -19% / 0.15: 4/6 · 0.341 · -23% / 0.25: 2/6 · 0.33 · -28% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.152 · -28% / 60: 6/6 · 0.07 · -27% / 90: 5/6 · 0.217 · -26% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.269 · -28% / 0.05: 0/6 · 0.293 · -30% / 0.07: 0/6 · 0.294 · -30% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.278 · -30% / 0.06: 0/6 · 0.286 · -30% / 0.08: 0/6 · 0.289 · -30% |

## Walk-forward windows
- 2020-12-22 00:00:00 → 2021-06-22 00:00:00: IS 0.577 / OOS 1.829 — `cot_contrarian|look=156,thr=1.0`
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.857 / OOS -0.74 — `cot_contrarian|look=156,thr=1.5`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.591 / OOS 0.523 — `cot_contrarian|look=156,thr=1.5`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.584 / OOS 0.256 — `cot_contrarian|look=156,thr=1.0`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS 0.531 / OOS 0.18 — `cot_contrarian|look=156,thr=1.0`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS 0.518 / OOS -1.042 — `cot_contrarian|look=156,thr=2.0`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS 0.277 / OOS 0.0 — `cot_contrarian|look=156,thr=2.0`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS 0.189 / OOS 0.505 — `cot_contrarian|look=260,thr=1.0`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS 0.447 / OOS 2.352 — `cot_contrarian|look=156,thr=1.0`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS 0.525 / OOS 1.983 — `cot_contrarian|look=156,thr=1.0`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.073 / OOS 0.35 — `cot_contrarian|look=156,thr=1.0`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 0.908 / OOS -1.459 — `cot_contrarian|look=156,thr=1.5`

## Best variants (full sample, reference only)
- cot_contrarian|look=156,thr=1.0: Sharpe 0.336
- cot_contrarian|look=156,thr=1.5: Sharpe 0.291
- cot_contrarian|look=520,thr=1.5: Sharpe 0.286
- cot_contrarian|look=260,thr=1.0: Sharpe 0.272
- cot_contrarian|look=520,thr=1.0: Sharpe 0.266
- cot_contrarian|look=260,thr=1.5: Sharpe 0.224
- cot_contrarian|look=260,thr=2.0: Sharpe 0.215
- cot_contrarian|look=156,thr=2.0: Sharpe 0.193
- cot_contrarian|look=520,thr=2.0: Sharpe 0.132

## Current targets / signals
```json
{
 "GC=F": 0.2,
 "SI=F": 0.2,
 "HG=F": 0.2,
 "PL=F": 0.2,
 "PA=F": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).