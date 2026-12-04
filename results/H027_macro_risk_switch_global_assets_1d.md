# H027 — macro_risk_switch on global_assets [1d]  🟡 WATCH

- Kind: strategy · Source: Risk-on / risk-off timing with VIX, yield curve and trend
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 10 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 12 (failed: 0)
- Final variant: `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`

## Verdict reasons
- DSR 0.868 < 0.9 (luck not excluded after 12 trials)
- OOS Sharpe (excess of T-bill) 0.394 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H027_macro_risk_switch_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.043 | 0.0812 |
| vol | 0.0712 | 0.1116 |
| sharpe | 0.627 | 0.755 |
| sharpe_excess_rf | 0.394 | None |
| sortino | 0.545 | 1.057 |
| max_dd | -0.1369 | -0.2308 |
| max_dd_bars | 945 | 630 |
| calmar | 0.314 | 0.352 |
| ulcer | 0.0557 | 0.0554 |
| var95 | -0.0076 | -0.0104 |
| cvar95 | -0.0112 | -0.0163 |
| omega | 1.132 | 1.147 |
| tail_ratio | 1.008 | 1.018 |
| skew | -0.503 | -0.619 |
| kurtosis | 3.995 | 12.076 |
| hit_rate | 0.393 | 0.549 |
| turnover_ann | 7.52 | None |

- **Gate Sharpe (excess of T-bill): 0.394**
- Deflated Sharpe: **0.868** · PBO: **0.179** · Reality Check p: **0.996**
- PSR 0.992 · Info ratio -0.461 · Beta 0.406 · Up/Down capture 0.58/0.587
- Sharpe with 2× costs: 0.574 · Walk-forward efficiency: 0.841
- Bootstrap: {'p_sharpe_pos': 0.997, 'cagr_p05': 0.0174, 'maxdd_p05': -0.2288, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.46, '2013': 0.63, '2014': 0.66, '2015': -1.22, '2016': 0.87, '2017': 2.97, '2018': -0.55, '2019': 1.79, '2020': 1.94, '2021': 0.45, '2022': -1.53, '2023': 0.0, '2024': 0.71, '2025': 2.35, '2026': 0.52}

![monthly](charts/H027_macro_risk_switch_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.82, "ann_ret": 0.0627, "bars": 3228}, "bear": {"sharpe": -2.95, "ann_ret": -0.068, "bars": 518}, "calm": {"sharpe": 0.67, "ann_ret": 0.0453, "bars": 2055}, "stressed": {"sharpe": 0.58, "ann_ret": 0.0438, "bars": 1691}, "vix_lt_20": {"sharpe": 1.84, "ann_ret": 0.1291, "bars": 2813}, "vix_20_30": {"sharpe": -3.02, "ann_ret": -0.23, "bars": 774}, "vix_ge_30": {"sharpe": -2.77, "ann_ret": -0.1133, "bars": 159}, "curve_inverted": {"sharpe": 0.88, "ann_ret": 0.046, "bars": 614}, "curve_normal": {"sharpe": 0.6, "ann_ret": 0.0443, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0001, "1": 0.00027, "2": 8e-05, "3": 0.00016, "4": 0.00027}, "month": {"1": 0.00051, "2": 0.00032, "3": -0.0, "4": 0.00039, "5": -2e-05, "6": 0.0002, "7": 0.00034, "8": 0.00044, "9": 8e-05, "10": -5e-05, "11": -0.00014, "12": 7e-05}}`

## Robustness
- **delay**: `{"sharpe": 0.567, "sharpe_delayed_1bar": 0.63, "retained": 1.111}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.563, "neighbour_median": 0.482, "share_positive": 1.0, "stability": 0.856}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.563, "sharpe_median": 0.571}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.627, "cagr": 0.043, "max_dd": -0.1369}, "vol_target_0.1": {"sharpe": 0.661, "cagr": 0.0609, "max_dd": -0.2218}, "vol_target_0.15": {"sharpe": 0.577, "cagr": 0.0679, "max_dd": -0.2568}, "vol_target_0.2": {"sharpe": 0.584, "cagr": 0.0748, "max_dd": -0.2574}, "dd_brake_0.1": {"sharpe": 0.619, "cagr": 0.042, "max_dd": -0.1201}, "dd_brake_0.2": {"sharpe": 0.627, "cagr": 0.043, "max_dd": -0.1369}, "equity_ma_41": {"sharpe": 0.354, "cagr": 0.0181, "max_dd": -0.1212}, "equity_ma_125": {"sharpe": 0.506, "cagr": 0.0286, "max_dd": -0.1079}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.4%, Sharpe 0.567, maks. düşüş -18.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +0.0% | 0.0% |
| euro_2011 | +0.0% | 0.0% |
| gold_crash_2013 | -4.5% | -8.2% |
| covid_2020 | -3.6% | -3.9% |
| rates_2022 | -4.8% | -5.9% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.484 · -13% / (0.1, 0.2): 2/6 · 0.505 · -14% / (0.12, 0.25): 0/6 · 0.531 · -15% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 0.507 · -18% / 0.15: 0/6 · 0.557 · -18% / 0.25: 0/6 · 0.567 · -18% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · 0.234 · -17% / 60: 3/6 · 0.376 · -18% / 90: 2/6 · 0.291 · -23% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.565 · -18% / 0.05: 0/6 · 0.567 · -18% / 0.07: 0/6 · 0.567 · -18% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.543 · -18% / 0.06: 0/6 · 0.561 · -18% / 0.08: 0/6 · 0.564 · -18% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 0.837 / OOS 0.916 — `macro_risk_switch|vix_max=25,use_curve=False,trend_n=200`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 1.328 / OOS -0.184 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=100`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 1.463 / OOS -1.316 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 1.175 / OOS -1.507 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 1.014 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 0.796 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS 0.311 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS 0.155 / OOS 1.834 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=200`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.483 / OOS 0.491 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 0.738 / OOS 2.816 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.315 / OOS 1.789 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 1.554 / OOS -0.775 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`

## Best variants (full sample, reference only)
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=200: Sharpe 0.627
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=200: Sharpe 0.565
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=100: Sharpe 0.563
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=200: Sharpe 0.528
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=100: Sharpe 0.5
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=100: Sharpe 0.464
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=200: Sharpe 0.433
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=100: Sharpe 0.385
- macro_risk_switch|vix_max=20,use_curve=False,trend_n=200: Sharpe 0.176
- macro_risk_switch|vix_max=20,use_curve=False,trend_n=100: Sharpe 0.147

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).