# H053 — core_tsmom_vt on crypto_core [4h]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012); Liu & Tsyvinski (2021); Moreira & Muir (2017)
- For system: `karma_perp_bot`
- Data: 2018-01-01 00:00:00 → 2026-12-19 04:00:00 · 2 assets · 2190.5 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 1 (failed: 0)
- Final variant: `core_tsmom_vt|`

## Verdict reasons
- DSR 0.8384597944453147 < 0.9 (luck not excluded after 1 trials)
- OOS Sharpe (excess of T-bill) 0.27958702132762253 < 0.5
- bootstrap P(SR>0) 0.77 < 0.85

## Walk-forward out-of-sample
![equity](charts/H053_core_tsmom_vt_crypto_core_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 4.93 | 4.93 |
| cagr | 0.0801 | -0.1235 |
| vol | 0.2349 | 0.5556 |
| sharpe | 0.446 | 0.04114617015323121 |
| sharpe_excess_rf | 0.28 | None |
| sortino | 0.396 | 0.057 |
| max_dd | -0.2779 | -0.7218 |
| max_dd_bars | 2631 | 4210 |
| calmar | 0.288 | -0.171 |
| ulcer | 0.1571 | 0.4133 |
| var95 | -0.0069 | -0.0183 |
| cvar95 | -0.0123 | -0.0296 |
| omega | 1.036 | 1.003 |
| tail_ratio | 1.046 | 0.981 |
| skew | -0.221 | -0.154 |
| kurtosis | 22.171 | 7.283 |
| hit_rate | 0.43 | 0.509 |
| turnover_ann | 35.76 | None |

- **Gate Sharpe (excess of T-bill): 0.27958702132762253**
- Deflated Sharpe: **0.8384597944453147** · PBO: **None** · Reality Check p: **None**
- PSR 0.838 · Info ratio 0.195 · Beta 0.305 · Up/Down capture 0.356/0.345
- Sharpe with 2× costs: 0.27798022542070894 · Walk-forward efficiency: 0.408
- Bootstrap: {'p_sharpe_pos': 0.77, 'cagr_p05': -0.1175, 'maxdd_p05': -0.6377, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2022': -2.26, '2023': 1.31, '2024': 1.35, '2025': 0.13, '2026': -0.61}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H053_core_tsmom_vt_crypto_core_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.98, "ann_ret": 0.2795, "bars": 6540}, "bear": {"sharpe": -1.36, "ann_ret": -0.1635, "bars": 4265}, "calm": {"sharpe": -0.01, "ann_ret": -0.002, "bars": 5932}, "stressed": {"sharpe": 0.97, "ann_ret": 0.2345, "bars": 4873}, "vix_lt_20": {"sharpe": 0.2, "ann_ret": 0.053, "bars": 7097}, "vix_20_30": {"sharpe": 1.37, "ann_ret": 0.2458, "bars": 3174}, "vix_ge_30": {"sharpe": -0.65, "ann_ret": -0.0487, "bars": 534}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0002, "1": -0.00014, "2": 0.0003, "3": -0.00024, "4": 1e-05, "5": -2e-05, "6": 0.00021}, "month": {"1": 3e-05, "2": 0.00026, "3": 0.0002, "4": -0.00016, "5": 9e-05, "6": -5e-05, "7": 6e-05, "8": -3e-05, "9": 0.0, "10": 3e-05, "11": 0.00019, "12": -5e-05}, "hour": {"0": 1e-05, "4": -1e-05, "8": 0.00023, "12": -0.00015, "16": 2e-05, "20": 0.00019}}`

## Robustness
- **delay**: `{"sharpe": 0.936, "sharpe_delayed_1bar": 0.961, "retained": 1.027}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.892, "sharpe_median": 0.904}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.446, "cagr": 0.0801, "max_dd": -0.2779}, "vol_target_0.1": {"sharpe": 0.691, "cagr": 0.0755, "max_dd": -0.1859}, "vol_target_0.15": {"sharpe": 0.738, "cagr": 0.1178, "max_dd": -0.2411}, "vol_target_0.2": {"sharpe": 0.758, "cagr": 0.153, "max_dd": -0.2893}, "dd_brake_0.1": {"sharpe": 0.337, "cagr": 0.0478, "max_dd": -0.252}, "dd_brake_0.2": {"sharpe": 0.426, "cagr": 0.0742, "max_dd": -0.2689}, "equity_ma_365": {"sharpe": 0.94, "cagr": 0.1863, "max_dd": -0.1643}, "equity_ma_1095": {"sharpe": 0.575, "cagr": 0.1064, "max_dd": -0.2792}, "best_by_calmar": "equity_ma_365"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: covid_2020, may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +22.3%, Sharpe 0.936, maks. düşüş -35.7%, MC P(≤−%50) 0.2%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.856 · -22% / (0.1, 0.2): 6/6 · 0.754 · -30% / (0.12, 0.25): 6/6 · 0.714 · -33% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 4/6 · 0.891 · -33% / 0.35: 1/6 · 0.903 · -36% / 0.5: 0/6 · 0.935 · -36% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 1.007 · -24% / 60: 6/6 · 0.947 · -40% / 90: 5/6 · 0.895 · -32% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 3/6 · 0.915 · -37% / 0.05: 1/6 · 0.877 · -36% / 0.07: 0/6 · 0.887 · -36% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/6 · 0.717 · -37% / 0.1: 2/6 · 0.767 · -37% / 0.15: 0/6 · 0.901 · -37% |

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
- 2026-07-14 00:00:00 → 2026-12-19 04:00:00: IS 0.715 / OOS -0.065 — `core_tsmom_vt|`

## Best variants (full sample, reference only)
- core_tsmom_vt|: Sharpe 0.932

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).