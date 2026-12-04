# H075 — core_dual_trend_vt_band on crypto_major [4h]  🟡 WATCH

- Kind: strategy · Source: H052 + 10% no-trade band (pre-registered variant V_band, config/core.yaml)
- For system: `research_only`
- Data: 2020-08-11 04:00:00 → 2026-12-02 04:00:00 · 1 assets · 2191.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 1 (failed: 0)
- Final variant: `core_dual_trend_vt_band|`

## Verdict reasons
- OOS too short (2.28y < 3.0y)
- DSR 0.709 < 0.9 (luck not excluded after 1 trials)
- OOS Sharpe (excess of T-bill) 0.223 < 0.5
- bootstrap P(SR>0) 0.702 < 0.85

## Walk-forward out-of-sample
![equity](charts/H075_core_dual_trend_vt_band_crypto_major_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.28 | 2.28 |
| cagr | 0.0646 | -0.313 |
| vol | 0.28 | 0.736 |
| sharpe | 0.363 | -0.142 |
| sharpe_excess_rf | 0.223 | None |
| sortino | 0.329 | -0.201 |
| max_dd | -0.2484 | -0.8071 |
| max_dd_bars | 3511 | 4091 |
| calmar | 0.26 | -0.388 |
| ulcer | 0.1801 | 0.544 |
| var95 | -0.0088 | -0.0246 |
| cvar95 | -0.015 | -0.0367 |
| omega | 1.036 | 0.991 |
| tail_ratio | 1.021 | 0.99 |
| skew | 0.792 | 0.077 |
| kurtosis | 20.149 | 4.956 |
| hit_rate | 0.195 | 0.497 |
| turnover_ann | 9.53 | None |

- **Gate Sharpe (excess of T-bill): 0.223**
- Deflated Sharpe: **0.709** · PBO: **None** · Reality Check p: **None**
- PSR 0.709 · Info ratio 0.343 · Beta 0.239 · Up/Down capture 0.245/0.235
- Sharpe with 2× costs: 0.326 · Walk-forward efficiency: 0.401
- Bootstrap: {'p_sharpe_pos': 0.702, 'cagr_p05': -0.2069, 'maxdd_p05': -0.5332, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.03, '2025': -0.03, '2026': 0.51}

![monthly](charts/H075_core_dual_trend_vt_band_crypto_major_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.3, "ann_ret": 0.1044, "bars": 3084}, "bear": {"sharpe": 1.88, "ann_ret": 0.0973, "bars": 1906}, "calm": {"sharpe": 0.18, "ann_ret": 0.0582, "bars": 2537}, "stressed": {"sharpe": 0.66, "ann_ret": 0.1466, "bars": 2453}, "vix_lt_20": {"sharpe": 0.19, "ann_ret": 0.0553, "bars": 3784}, "vix_20_30": {"sharpe": 1.19, "ann_ret": 0.2791, "bars": 1068}, "vix_ge_30": {"sharpe": 0.0, "ann_ret": 0.0, "bars": 138}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00027, "1": -0.00015, "2": 0.00044, "3": -0.00021, "4": 0.00019, "5": 7e-05, "6": 0.00025}, "month": {"1": 0.00033, "2": -0.0003, "3": 0.0, "4": 0.0, "5": -9e-05, "6": 0.0, "7": 1e-05, "8": 0.00068, "9": 0.00015, "10": -0.0003, "11": 0.00026, "12": -0.00026}, "hour": {"0": 0.00035, "4": 1e-05, "8": 0.00013, "12": -0.00014, "16": -0.00014, "20": 7e-05}}`

## Robustness
- **delay**: `{"sharpe": 1.015, "sharpe_delayed_1bar": 1.056, "retained": 1.04}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.911, "sharpe_median": 0.985}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.363, "cagr": 0.0646, "max_dd": -0.2484}, "vol_target_0.1": {"sharpe": 0.781, "cagr": 0.0983, "max_dd": -0.1577}, "vol_target_0.15": {"sharpe": 0.92, "cagr": 0.1605, "max_dd": -0.1776}, "vol_target_0.2": {"sharpe": 0.963, "cagr": 0.2115, "max_dd": -0.1947}, "dd_brake_0.1": {"sharpe": 0.365, "cagr": 0.0574, "max_dd": -0.1978}, "dd_brake_0.2": {"sharpe": 0.17, "cagr": 0.0097, "max_dd": -0.2995}, "equity_ma_365": {"sharpe": 0.231, "cagr": 0.0271, "max_dd": -0.2889}, "equity_ma_1095": {"sharpe": -0.539, "cagr": -0.1397, "max_dd": -0.3961}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +29.7%, Sharpe 1.015, maks. düşüş -44.2%, MC P(≤−%50) 1.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -3.8% | -13.9% |
| luna_2022 | +0.0% | 0.0% |
| ftx_2022 | +0.0% | 0.0% |
| aug_2024 | -17.5% | -19.2% |
| oct_2025 | -12.5% | -17.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/5 · 0.86 · -40% / (0.1, 0.2): 2/5 · 0.708 · -44% / (0.12, 0.25): 2/5 · 0.896 · -35% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 3/5 · 0.879 · -38% / 0.35: 2/5 · 0.876 · -44% / 0.5: 1/5 · 0.993 · -44% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/5 · 1.267 · -33% / 60: 2/5 · 1.061 · -37% / 90: 2/5 · 1.108 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/5 · 0.924 · -45% / 0.05: 1/5 · 0.966 · -45% / 0.07: 0/5 · 1.015 · -44% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/5 · 0.708 · -46% / 0.1: 0/5 · 0.825 · -44% / 0.15: 0/5 · 1.009 · -45% |

## Walk-forward windows
- 2024-08-22 16:00:00 → 2025-02-21 00:00:00: IS 0.937 / OOS 0.812 — `core_dual_trend_vt_band|`
- 2025-02-21 04:00:00 → 2025-08-22 12:00:00: IS 0.835 / OOS 0.288 — `core_dual_trend_vt_band|`
- 2025-08-22 16:00:00 → 2026-02-21 00:00:00: IS 0.833 / OOS -0.445 — `core_dual_trend_vt_band|`
- 2026-02-21 04:00:00 → 2026-08-22 12:00:00: IS 0.755 / OOS 2.531 — `core_dual_trend_vt_band|`
- 2026-08-22 16:00:00 → 2026-12-02 04:00:00: IS 1.171 / OOS -0.27 — `core_dual_trend_vt_band|`

## Best variants (full sample, reference only)
- core_dual_trend_vt_band|: Sharpe 0.97

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).