# H053 — core_tsmom_vt on crypto_core [4h]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012); Liu & Tsyvinski (2021); Moreira & Muir (2017)
- For system: `karma_perp_bot`
- Data: 2018-01-01 00:00:00 → 2026-12-05 08:00:00 · 2 assets · 2190.5 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 1 (failed: 0)
- Final variant: `core_tsmom_vt|`

## Verdict reasons
- DSR 0.838 < 0.9 (luck not excluded after 1 trials)
- OOS Sharpe (excess of T-bill) 0.282 < 0.5
- bootstrap P(SR>0) 0.786 < 0.85

## Walk-forward out-of-sample
![equity](charts/H053_core_tsmom_vt_crypto_core_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 4.89 | 4.89 |
| cagr | 0.0807 | -0.1432 |
| vol | 0.2358 | 0.5538 |
| sharpe | 0.447 | -0.002 |
| sharpe_excess_rf | 0.282 | None |
| sortino | 0.4 | -0.002 |
| max_dd | -0.2779 | -0.7081 |
| max_dd_bars | 2557 | 4210 |
| calmar | 0.29 | -0.202 |
| ulcer | 0.1558 | 0.4104 |
| var95 | -0.007 | -0.0183 |
| cvar95 | -0.0124 | -0.0295 |
| omega | 1.036 | 1.0 |
| tail_ratio | 1.046 | 0.979 |
| skew | -0.22 | -0.156 |
| kurtosis | 21.978 | 7.398 |
| hit_rate | 0.434 | 0.509 |
| turnover_ann | 36.04 | None |

- **Gate Sharpe (excess of T-bill): 0.282**
- Deflated Sharpe: **0.838** · PBO: **None** · Reality Check p: **None**
- PSR 0.838 · Info ratio 0.256 · Beta 0.309 · Up/Down capture 0.361/0.348
- Sharpe with 2× costs: 0.279 · Walk-forward efficiency: 0.41
- Bootstrap: {'p_sharpe_pos': 0.786, 'cagr_p05': -0.1265, 'maxdd_p05': -0.6469, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2022': -2.26, '2023': 1.31, '2024': 1.35, '2025': 0.13, '2026': -0.62}

![monthly](charts/H053_core_tsmom_vt_crypto_core_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.98, "ann_ret": 0.2795, "bars": 6540}, "bear": {"sharpe": -1.38, "ann_ret": -0.1667, "bars": 4182}, "calm": {"sharpe": -0.01, "ann_ret": -0.002, "bars": 5932}, "stressed": {"sharpe": 0.98, "ann_ret": 0.2385, "bars": 4790}, "vix_lt_20": {"sharpe": 0.2, "ann_ret": 0.053, "bars": 7095}, "vix_20_30": {"sharpe": 1.39, "ann_ret": 0.2523, "bars": 3093}, "vix_ge_30": {"sharpe": -0.65, "ann_ret": -0.0487, "bars": 534}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0002, "1": -0.00014, "2": 0.00031, "3": -0.00024, "4": 1e-05, "5": -2e-05, "6": 0.00021}, "month": {"1": 3e-05, "2": 0.00026, "3": 0.0002, "4": -0.00016, "5": 9e-05, "6": -5e-05, "7": 6e-05, "8": -3e-05, "9": 0.0, "10": 3e-05, "11": 0.00019, "12": -6e-05}, "hour": {"0": 1e-05, "4": -1e-05, "8": 0.00023, "12": -0.00015, "16": 2e-05, "20": 0.00019}}`

## Robustness
- **delay**: `{"sharpe": 0.938, "sharpe_delayed_1bar": 0.963, "retained": 1.027}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.895, "sharpe_median": 0.916}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.447, "cagr": 0.0807, "max_dd": -0.2779}, "vol_target_0.1": {"sharpe": 0.694, "cagr": 0.0762, "max_dd": -0.1859}, "vol_target_0.15": {"sharpe": 0.741, "cagr": 0.1188, "max_dd": -0.2411}, "vol_target_0.2": {"sharpe": 0.761, "cagr": 0.1543, "max_dd": -0.2893}, "dd_brake_0.1": {"sharpe": 0.338, "cagr": 0.0482, "max_dd": -0.252}, "dd_brake_0.2": {"sharpe": 0.427, "cagr": 0.0748, "max_dd": -0.2689}, "equity_ma_365": {"sharpe": 0.943, "cagr": 0.1879, "max_dd": -0.1643}, "equity_ma_1095": {"sharpe": 0.577, "cagr": 0.1072, "max_dd": -0.2792}, "best_by_calmar": "equity_ma_365"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: covid_2020, may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +22.4%, Sharpe 0.938, maks. düşüş -35.7%, MC P(≤−%50) 0.2%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| covid_2020 | -8.5% | -11.1% |
| may_2021 | -10.9% | -15.1% |
| luna_2022 | -0.7% | -2.1% |
| ftx_2022 | -7.7% | -8.1% |
| aug_2024 | -11.4% | -13.7% |
| oct_2025 | -9.5% | -13.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.858 · -22% / (0.1, 0.2): 6/6 · 0.755 · -30% / (0.12, 0.25): 6/6 · 0.716 · -33% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 4/6 · 0.893 · -33% / 0.35: 1/6 · 0.905 · -36% / 0.5: 0/6 · 0.937 · -36% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 1.009 · -24% / 60: 6/6 · 0.949 · -40% / 90: 5/6 · 0.897 · -32% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 3/6 · 0.917 · -37% / 0.05: 1/6 · 0.879 · -36% / 0.07: 0/6 · 0.889 · -36% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/6 · 0.719 · -37% / 0.1: 2/6 · 0.769 · -37% / 0.15: 0/6 · 0.904 · -37% |

## Walk-forward windows
- 2022-01-13 12:00:00 → 2022-07-14 20:00:00: IS 1.895 / OOS -2.939 — `core_tsmom_vt|`
- 2022-07-15 00:00:00 → 2023-01-13 08:00:00: IS 1.264 / OOS 0.078 — `core_tsmom_vt|`
- 2023-01-13 12:00:00 → 2023-07-14 20:00:00: IS 1.457 / OOS 0.91 — `core_tsmom_vt|`
- 2023-07-15 00:00:00 → 2024-01-13 08:00:00: IS 1.502 / OOS 1.5 — `core_tsmom_vt|`
- 2024-01-13 12:00:00 → 2024-07-13 20:00:00: IS 0.632 / OOS 1.753 — `core_tsmom_vt|`
- 2024-07-14 00:00:00 → 2025-01-12 08:00:00: IS 0.746 / OOS 0.626 — `core_tsmom_vt|`
- 2025-01-12 12:00:00 → 2025-07-13 20:00:00: IS 0.758 / OOS 0.742 — `core_tsmom_vt|`
- 2025-07-14 00:00:00 → 2026-01-12 08:00:00: IS 1.02 / OOS -0.298 — `core_tsmom_vt|`
- 2026-01-12 12:00:00 → 2026-07-13 20:00:00: IS 0.924 / OOS -1.996 — `core_tsmom_vt|`
- 2026-07-14 00:00:00 → 2026-12-05 08:00:00: IS 0.715 / OOS -0.068 — `core_tsmom_vt|`

## Best variants (full sample, reference only)
- core_tsmom_vt|: Sharpe 0.934

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).