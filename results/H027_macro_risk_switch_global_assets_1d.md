# H027 — macro_risk_switch on global_assets [1d]  🟡 WATCH

- Kind: strategy · Source: Risk-on / risk-off timing with VIX, yield curve and trend
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 10 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 12 (failed: 0)
- Final variant: `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`

## Verdict reasons
- DSR 0.8627674015195476 < 0.9 (luck not excluded after 12 trials)
- OOS Sharpe (excess of T-bill) 0.38961063480887237 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H027_macro_risk_switch_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0427 | 0.0803 |
| vol | 0.0711 | 0.1118 |
| sharpe | 0.624 | 0.7472986164791642 |
| sharpe_excess_rf | 0.39 | None |
| sortino | 0.54 | 1.045 |
| max_dd | -0.1369 | -0.2308 |
| max_dd_bars | 945 | 630 |
| calmar | 0.312 | 0.348 |
| ulcer | 0.0558 | 0.0555 |
| var95 | -0.0076 | -0.0104 |
| cvar95 | -0.0112 | -0.0164 |
| omega | 1.132 | 1.146 |
| tail_ratio | 1.009 | 1.017 |
| skew | -0.504 | -0.619 |
| kurtosis | 4.018 | 11.99 |
| hit_rate | 0.392 | 0.549 |
| turnover_ann | 7.5 | None |

- **Gate Sharpe (excess of T-bill): 0.38961063480887237**
- Deflated Sharpe: **0.8627674015195476** · PBO: **0.2392604676454595** · Reality Check p: **0.998003992015968**
- PSR 0.991 · Info ratio -0.454 · Beta 0.404 · Up/Down capture 0.577/0.584
- Sharpe with 2× costs: 0.5715839450472112 · Walk-forward efficiency: 0.822
- Bootstrap: {'p_sharpe_pos': 0.997, 'cagr_p05': 0.0153, 'maxdd_p05': -0.2354, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.44, '2013': 0.63, '2014': 0.66, '2015': -1.22, '2016': 0.87, '2017': 2.98, '2018': -0.55, '2019': 1.79, '2020': 1.94, '2021': 0.45, '2022': -1.53, '2023': 0.0, '2024': 0.7, '2025': 2.35, '2026': 0.51}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H027_macro_risk_switch_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.82, "ann_ret": 0.0625, "bars": 3229}, "bear": {"sharpe": -2.92, "ann_ret": -0.0666, "bars": 529}, "calm": {"sharpe": 0.67, "ann_ret": 0.0452, "bars": 2055}, "stressed": {"sharpe": 0.58, "ann_ret": 0.0433, "bars": 1703}, "vix_lt_20": {"sharpe": 1.84, "ann_ret": 0.1289, "bars": 2816}, "vix_20_30": {"sharpe": -3.01, "ann_ret": -0.2278, "bars": 783}, "vix_ge_30": {"sharpe": -2.77, "ann_ret": -0.1133, "bars": 159}, "curve_inverted": {"sharpe": 0.88, "ann_ret": 0.0458, "bars": 614}, "curve_normal": {"sharpe": 0.59, "ann_ret": 0.0441, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0001, "1": 0.00027, "2": 8e-05, "3": 0.00015, "4": 0.00027}, "month": {"1": 0.0005, "2": 0.00032, "3": -0.0, "4": 0.00039, "5": -2e-05, "6": 0.0002, "7": 0.00034, "8": 0.00044, "9": 8e-05, "10": -5e-05, "11": -0.00014, "12": 7e-05}}`

## Robustness
- **delay**: `{"sharpe": 0.564, "sharpe_delayed_1bar": 0.63, "retained": 1.117}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.561, "neighbour_median": 0.48, "share_positive": 1.0, "stability": 0.855}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.553, "sharpe_median": 0.57}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.624, "cagr": 0.0427, "max_dd": -0.1369}, "vol_target_0.1": {"sharpe": 0.657, "cagr": 0.0604, "max_dd": -0.2217}, "vol_target_0.15": {"sharpe": 0.572, "cagr": 0.0672, "max_dd": -0.2568}, "vol_target_0.2": {"sharpe": 0.58, "cagr": 0.0741, "max_dd": -0.2574}, "dd_brake_0.1": {"sharpe": 0.616, "cagr": 0.0418, "max_dd": -0.1201}, "dd_brake_0.2": {"sharpe": 0.624, "cagr": 0.0427, "max_dd": -0.1369}, "equity_ma_41": {"sharpe": 0.363, "cagr": 0.0186, "max_dd": -0.1212}, "equity_ma_125": {"sharpe": 0.498, "cagr": 0.0281, "max_dd": -0.1195}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.4%, Sharpe 0.564, maks. düşüş -18.3%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.485 · -13% / (0.1, 0.2): 2/6 · 0.504 · -14% / (0.12, 0.25): 0/6 · 0.529 · -15% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 0.505 · -18% / 0.15: 0/6 · 0.554 · -18% / 0.25: 0/6 · 0.564 · -18% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · 0.223 · -18% / 60: 3/6 · 0.369 · -18% / 90: 2/6 · 0.299 · -22% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.563 · -18% / 0.05: 0/6 · 0.564 · -18% / 0.07: 0/6 · 0.564 · -18% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.541 · -18% / 0.06: 0/6 · 0.558 · -18% / 0.08: 0/6 · 0.562 · -18% |

## Walk-forward windows
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 1.308 / OOS -0.256 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=100`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 1.43 / OOS -1.143 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 1.175 / OOS -1.507 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 1.013 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.796 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.311 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.156 / OOS 1.85 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=200`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.487 / OOS 0.502 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 0.744 / OOS 2.771 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.313 / OOS 1.529 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 1.503 / OOS -0.522 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 1.276 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`

## Best variants (full sample, reference only)
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=200: Sharpe 0.627
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=200: Sharpe 0.565
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=100: Sharpe 0.561
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=200: Sharpe 0.528
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=100: Sharpe 0.498
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=100: Sharpe 0.462
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=200: Sharpe 0.434
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=100: Sharpe 0.383
- macro_risk_switch|vix_max=20,use_curve=False,trend_n=200: Sharpe 0.177
- macro_risk_switch|vix_max=20,use_curve=False,trend_n=100: Sharpe 0.147

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).