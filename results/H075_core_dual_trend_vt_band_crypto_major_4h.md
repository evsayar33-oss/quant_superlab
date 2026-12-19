# H075 — core_dual_trend_vt_band on crypto_major [4h]  🟡 WATCH

- Kind: strategy · Source: H052 + 10% no-trade band (pre-registered variant V_band, config/core.yaml)
- For system: `research_only`
- Data: 2020-08-11 04:00:00 → 2026-12-19 04:00:00 · 1 assets · 2191.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 1 (failed: 0)
- Final variant: `core_dual_trend_vt_band|`

## Verdict reasons
- OOS too short (2.32y < 3.0y)
- DSR 0.7087158261009943 < 0.9 (luck not excluded after 1 trials)
- OOS Sharpe (excess of T-bill) 0.2180323696055349 < 0.5
- bootstrap P(SR>0) 0.702 < 0.85

## Walk-forward out-of-sample
![equity](charts/H075_core_dual_trend_vt_band_crypto_major_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.32 | 2.32 |
| cagr | 0.0633 | -0.3633 |
| vol | 0.2771 | 0.7413 |
| sharpe | 0.36 | -0.23830102474632894 |
| sharpe_excess_rf | 0.218 | None |
| sortino | 0.322 | -0.336 |
| max_dd | -0.2484 | -0.839 |
| max_dd_bars | 3511 | 4193 |
| calmar | 0.255 | -0.433 |
| ulcer | 0.1812 | 0.5509 |
| var95 | -0.0087 | -0.0249 |
| cvar95 | -0.0149 | -0.0371 |
| omega | 1.036 | 0.986 |
| tail_ratio | 1.009 | 0.983 |
| skew | 0.801 | 0.059 |
| kurtosis | 20.622 | 4.837 |
| hit_rate | 0.191 | 0.498 |
| turnover_ann | 9.34 | None |

- **Gate Sharpe (excess of T-bill): 0.2180323696055349**
- Deflated Sharpe: **0.7087158261009943** · PBO: **None** · Reality Check p: **None**
- PSR 0.709 · Info ratio 0.452 · Beta 0.231 · Up/Down capture 0.239/0.228
- Sharpe with 2× costs: 0.32246349132033897 · Walk-forward efficiency: 0.397
- Bootstrap: {'p_sharpe_pos': 0.702, 'cagr_p05': -0.2053, 'maxdd_p05': -0.5489, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.03, '2025': -0.03, '2026': 0.5}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H075_core_dual_trend_vt_band_crypto_major_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.3, "ann_ret": 0.1044, "bars": 3084}, "bear": {"sharpe": 1.84, "ann_ret": 0.0923, "bars": 2008}, "calm": {"sharpe": 0.18, "ann_ret": 0.0582, "bars": 2537}, "stressed": {"sharpe": 0.65, "ann_ret": 0.1408, "bars": 2555}, "vix_lt_20": {"sharpe": 0.19, "ann_ret": 0.055, "bars": 3802}, "vix_20_30": {"sharpe": 1.15, "ann_ret": 0.2588, "bars": 1152}, "vix_ge_30": {"sharpe": 0.0, "ann_ret": 0.0, "bars": 138}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00026, "1": -0.00015, "2": 0.00043, "3": -0.0002, "4": 0.00018, "5": 7e-05, "6": 0.00025}, "month": {"1": 0.00033, "2": -0.0003, "3": 0.0, "4": 0.0, "5": -9e-05, "6": 0.0, "7": 1e-05, "8": 0.00068, "9": 0.00015, "10": -0.0003, "11": 0.00026, "12": -0.00021}, "hour": {"0": 0.00034, "4": 1e-05, "8": 0.00013, "12": -0.00014, "16": -0.00013, "20": 7e-05}}`

## Robustness
- **delay**: `{"sharpe": 1.011, "sharpe_delayed_1bar": 1.051, "retained": 1.04}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.904, "sharpe_median": 0.962}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.36, "cagr": 0.0633, "max_dd": -0.2484}, "vol_target_0.1": {"sharpe": 0.774, "cagr": 0.0963, "max_dd": -0.1577}, "vol_target_0.15": {"sharpe": 0.911, "cagr": 0.157, "max_dd": -0.1776}, "vol_target_0.2": {"sharpe": 0.953, "cagr": 0.2069, "max_dd": -0.1947}, "dd_brake_0.1": {"sharpe": 0.361, "cagr": 0.0562, "max_dd": -0.1978}, "dd_brake_0.2": {"sharpe": 0.168, "cagr": 0.0095, "max_dd": -0.2995}, "equity_ma_365": {"sharpe": 0.228, "cagr": 0.0265, "max_dd": -0.2889}, "equity_ma_1095": {"sharpe": -0.534, "cagr": -0.1372, "max_dd": -0.3961}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +29.4%, Sharpe 1.011, maks. düşüş -44.2%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -3.8% | -13.9% |
| luna_2022 | +0.0% | 0.0% |
| ftx_2022 | +0.0% | 0.0% |
| aug_2024 | -17.5% | -19.2% |
| oct_2025 | -12.5% | -17.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/5 · 0.857 · -40% / (0.1, 0.2): 2/5 · 0.705 · -44% / (0.12, 0.25): 2/5 · 0.893 · -35% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 3/5 · 0.875 · -38% / 0.35: 2/5 · 0.873 · -44% / 0.5: 1/5 · 0.989 · -44% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/5 · 1.262 · -33% / 60: 2/5 · 1.057 · -37% / 90: 2/5 · 1.104 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/5 · 0.921 · -45% / 0.05: 1/5 · 0.962 · -45% / 0.07: 0/5 · 1.011 · -44% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/5 · 0.704 · -46% / 0.1: 0/5 · 0.82 · -44% / 0.15: 0/5 · 1.003 · -45% |

## Walk-forward windows
- 2024-08-22 16:00:00 → 2025-02-21 00:00:00: IS 0.937 / OOS 0.812 — `core_dual_trend_vt_band|`
- 2025-02-21 04:00:00 → 2025-08-22 12:00:00: IS 0.835 / OOS 0.288 — `core_dual_trend_vt_band|`
- 2025-08-22 16:00:00 → 2026-02-21 00:00:00: IS 0.833 / OOS -0.445 — `core_dual_trend_vt_band|`
- 2026-02-21 04:00:00 → 2026-08-22 12:00:00: IS 0.755 / OOS 2.531 — `core_dual_trend_vt_band|`
- 2026-08-22 16:00:00 → 2026-12-19 04:00:00: IS 1.171 / OOS -0.25 — `core_dual_trend_vt_band|`

## Best variants (full sample, reference only)
- core_dual_trend_vt_band|: Sharpe 0.967

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).