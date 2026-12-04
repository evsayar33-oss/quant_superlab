# H043 — copper_gold_rotation on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Copper/gold ratio as growth signal (risk-on industrial vs safe-haven gold)
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `copper_gold_rotation|n=200`

## Verdict reasons
- DSR 0.887 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) 0.277 < 0.5
- OOS MaxDD -0.5352 worse than -0.45 (local or USD)
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H043_copper_gold_rotation_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.059 | 0.0804 |
| vol | 0.2657 | 0.2481 |
| sharpe | 0.349 | 0.436 |
| sharpe_excess_rf | 0.277 | None |
| sortino | 0.39 | 0.609 |
| max_dd | -0.5352 | -0.4505 |
| max_dd_bars | 1105 | 890 |
| calmar | 0.11 | 0.178 |
| ulcer | 0.2607 | 0.1711 |
| var95 | -0.027 | -0.0241 |
| cvar95 | -0.0388 | -0.0368 |
| omega | 1.063 | 1.079 |
| tail_ratio | 0.979 | 1.006 |
| skew | -0.274 | -0.463 |
| kurtosis | 3.75 | 5.233 |
| hit_rate | 0.511 | 0.521 |
| turnover_ann | 30.82 | None |

- **Gate Sharpe (excess of T-bill): 0.277**
- Deflated Sharpe: **0.887** · PBO: **0.995** · Reality Check p: **0.762**
- PSR 0.894 · Info ratio -0.13 · Beta 0.957 · Up/Down capture 0.97/0.979
- Sharpe with 2× costs: 0.291 · Walk-forward efficiency: 1.029
- Bootstrap: {'p_sharpe_pos': 0.9, 'cagr_p05': -0.0575, 'maxdd_p05': -0.7836, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.97, '2015': -0.64, '2016': 1.38, '2017': 1.34, '2018': -0.9, '2019': 1.37, '2020': 1.58, '2021': -0.53, '2022': -0.71, '2023': -0.16, '2024': 0.58, '2025': 2.33, '2026': -0.49}

![monthly](charts/H043_copper_gold_rotation_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.35, "ann_ret": 0.3603, "bars": 2038}, "bear": {"sharpe": -1.37, "ann_ret": -0.3606, "bars": 1203}, "calm": {"sharpe": 0.06, "ann_ret": 0.0135, "bars": 1713}, "stressed": {"sharpe": 0.57, "ann_ret": 0.1815, "bars": 1528}, "vix_lt_20": {"sharpe": 0.32, "ann_ret": 0.0753, "bars": 2352}, "vix_20_30": {"sharpe": 0.6, "ann_ret": 0.1796, "bars": 730}, "vix_ge_30": {"sharpe": -0.11, "ann_ret": -0.0488, "bars": 159}, "curve_inverted": {"sharpe": 0.63, "ann_ret": 0.147, "bars": 614}, "curve_normal": {"sharpe": 0.29, "ann_ret": 0.08, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00076, "1": 0.00019, "2": 0.00051, "3": -0.0001, "4": 0.00051}, "month": {"1": 0.00236, "2": 0.00149, "3": -0.00011, "4": 0.00181, "5": -0.00019, "6": -0.00033, "7": 0.00056, "8": 0.00025, "9": -0.00179, "10": -0.00062, "11": 0.00014, "12": 0.00118}}`

## Robustness
- **delay**: `{"sharpe": 0.312, "sharpe_delayed_1bar": 0.263, "retained": 0.845}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.312, "neighbour_median": 0.326, "share_positive": 1.0, "stability": 1.046}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.306, "sharpe_median": 0.317}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.349, "cagr": 0.059, "max_dd": -0.5352}, "vol_target_0.1": {"sharpe": 0.187, "cagr": 0.0144, "max_dd": -0.303}, "vol_target_0.15": {"sharpe": 0.175, "cagr": 0.0153, "max_dd": -0.4235}, "vol_target_0.2": {"sharpe": 0.169, "cagr": 0.0133, "max_dd": -0.5261}, "dd_brake_0.1": {"sharpe": 0.368, "cagr": 0.0514, "max_dd": -0.3482}, "dd_brake_0.2": {"sharpe": 0.257, "cagr": 0.0322, "max_dd": -0.4169}, "equity_ma_41": {"sharpe": 0.491, "cagr": 0.0778, "max_dd": -0.2531}, "equity_ma_125": {"sharpe": 0.533, "cagr": 0.0888, "max_dd": -0.3242}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.8%, Sharpe 0.312, maks. düşüş -69.0%, MC P(≤−%50) 2.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -3.9% | -17.3% |
| gold_crash_2013 | -22.4% | -25.0% |
| covid_2020 | -4.5% | -24.6% |
| rates_2022 | -30.1% | -34.8% |
| tariff_apr_2025 | -1.2% | -7.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.307 · -32% / (0.1, 0.2): 4/5 · 0.213 · -39% / (0.12, 0.25): 4/5 · 0.378 · -33% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.108 · -47% / 0.15: 5/5 · 0.142 · -59% / 0.25: 5/5 · 0.223 · -68% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · 0.192 · -41% / 60: 5/5 · 0.389 · -46% / 90: 4/5 · 0.364 · -33% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/5 · 0.239 · -70% / 0.05: 2/5 · 0.315 · -69% / 0.07: 1/5 · 0.32 · -70% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/5 · 0.3 · -68% / 0.06: 0/5 · 0.31 · -70% / 0.08: 0/5 · 0.311 · -70% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.968 / OOS 0.925 — `copper_gold_rotation|n=50`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 1.155 / OOS -2.191 — `copper_gold_rotation|n=50`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 0.995 / OOS -0.864 — `copper_gold_rotation|n=50`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.563 / OOS -0.611 — `copper_gold_rotation|n=50`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 0.415 / OOS 0.039 — `copper_gold_rotation|n=200`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 0.158 / OOS -0.381 — `copper_gold_rotation|n=100`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS -0.081 / OOS 0.81 — `copper_gold_rotation|n=200`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS -0.1 / OOS 0.857 — `copper_gold_rotation|n=200`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 0.269 / OOS 2.228 — `copper_gold_rotation|n=200`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.74 / OOS 2.16 — `copper_gold_rotation|n=200`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.166 / OOS 0.526 — `copper_gold_rotation|n=200`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.099 / OOS -1.718 — `copper_gold_rotation|n=200`

## Best variants (full sample, reference only)
- copper_gold_rotation|n=100: Sharpe 0.335
- copper_gold_rotation|n=50: Sharpe 0.317
- copper_gold_rotation|n=200: Sharpe 0.312

## Current targets / signals
```json
{
 "SLV": 0.1667,
 "PPLT": 0.1667,
 "PALL": 0.1667,
 "CPER": 0.1667,
 "SIL": 0.1667,
 "COPX": 0.1667
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).