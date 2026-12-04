# H041 — dxy_metal_switch on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Dollar-metals inverse relationship (Capie, Mills & Wood 2005)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `dxy_metal_switch|n=200`

## Verdict reasons
- DSR 0.541 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) -0.026 < 0.5
- bootstrap P(SR>0) 0.642 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H041_dxy_metal_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0005 | 0.0503 |
| vol | 0.155 | 0.2448 |
| sharpe | 0.081 | 0.323 |
| sharpe_excess_rf | -0.026 | None |
| sortino | -0.034 | 0.449 |
| max_dd | -0.4432 | -0.5898 |
| max_dd_bars | 3335 | 2115 |
| calmar | 0.001 | 0.085 |
| ulcer | 0.229 | 0.2754 |
| var95 | -0.014 | -0.0237 |
| cvar95 | -0.0257 | -0.0364 |
| omega | 1.023 | 1.058 |
| tail_ratio | 1.103 | 1.013 |
| skew | -1.593 | -0.456 |
| kurtosis | 24.355 | 5.126 |
| hit_rate | 0.209 | 0.514 |
| turnover_ann | 10.48 | None |

- **Gate Sharpe (excess of T-bill): -0.026**
- Deflated Sharpe: **0.541** · PBO: **0.603** · Reality Check p: **0.89**
- PSR 0.623 · Info ratio -0.351 · Beta 0.401 · Up/Down capture 0.391/0.404
- Sharpe with 2× costs: 0.048 · Walk-forward efficiency: 0.284
- Bootstrap: {'p_sharpe_pos': 0.642, 'cagr_p05': -0.0575, 'maxdd_p05': -0.7162, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.46, '2013': -1.33, '2014': 0.37, '2015': -0.61, '2016': 0.79, '2017': 0.87, '2018': -0.58, '2019': 1.11, '2020': -0.03, '2021': -0.81, '2022': -0.3, '2023': -0.03, '2024': -0.48, '2025': 2.11, '2026': -0.03}

![monthly](charts/H041_dxy_metal_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.46, "ann_ret": 0.0849, "bars": 2182}, "bear": {"sharpe": -0.91, "ann_ret": -0.0882, "bars": 1564}, "calm": {"sharpe": 0.47, "ann_ret": 0.0564, "bars": 2005}, "stressed": {"sharpe": -0.2, "ann_ret": -0.0378, "bars": 1741}, "vix_lt_20": {"sharpe": 0.31, "ann_ret": 0.0446, "bars": 2813}, "vix_20_30": {"sharpe": -0.0, "ann_ret": -0.0006, "bars": 774}, "vix_ge_30": {"sharpe": -1.98, "ann_ret": -0.4889, "bars": 159}, "curve_inverted": {"sharpe": -0.56, "ann_ret": -0.0928, "bars": 614}, "curve_normal": {"sharpe": 0.22, "ann_ret": 0.0333, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00023, "1": 5e-05, "2": 0.00012, "3": -0.00056, "4": 0.00041}, "month": {"1": -0.0001, "2": 0.00029, "3": -0.0006, "4": 0.00021, "5": -0.00037, "6": -0.00021, "7": 0.00084, "8": 0.00019, "9": 0.00013, "10": -0.00026, "11": -0.00036, "12": 0.00091}}`

## Robustness
- **delay**: `{"sharpe": 0.359, "sharpe_delayed_1bar": 0.359, "retained": 0.999}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.356, "neighbour_median": 0.263, "share_positive": 1.0, "stability": 0.74}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.357, "sharpe_median": 0.359}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.081, "cagr": 0.0005, "max_dd": -0.4432}, "vol_target_0.1": {"sharpe": 0.008, "cagr": -0.0049, "max_dd": -0.3749}, "vol_target_0.15": {"sharpe": 0.013, "cagr": -0.0092, "max_dd": -0.4805}, "vol_target_0.2": {"sharpe": 0.007, "cagr": -0.0158, "max_dd": -0.5765}, "dd_brake_0.1": {"sharpe": -0.016, "cagr": -0.0062, "max_dd": -0.3419}, "dd_brake_0.2": {"sharpe": -0.05, "cagr": -0.0143, "max_dd": -0.464}, "equity_ma_41": {"sharpe": 0.057, "cagr": -0.0001, "max_dd": -0.3163}, "equity_ma_125": {"sharpe": -0.057, "cagr": -0.0138, "max_dd": -0.4894}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.7%, Sharpe 0.359, maks. düşüş -37.7%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +0.0% | 0.0% |
| euro_2011 | +2.7% | -8.6% |
| gold_crash_2013 | -4.0% | -4.3% |
| covid_2020 | -18.8% | -20.8% |
| rates_2022 | +0.0% | 0.0% |
| tariff_apr_2025 | -6.4% | -11.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · -0.184 · -53% / (0.1, 0.2): 4/6 · 0.092 · -40% / (0.12, 0.25): 3/6 · 0.143 · -32% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.196 · -28% / 0.15: 3/6 · 0.214 · -37% / 0.25: 3/6 · 0.323 · -38% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · 0.147 · -41% / 60: 4/6 · 0.105 · -37% / 90: 4/6 · 0.14 · -45% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/6 · 0.314 · -39% / 0.05: 2/6 · 0.336 · -38% / 0.07: 1/6 · 0.355 · -38% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.336 · -38% / 0.06: 0/6 · 0.357 · -38% / 0.08: 0/6 · 0.362 · -38% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 0.344 / OOS -0.257 — `dxy_metal_switch|n=100`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 0.47 / OOS -1.432 — `dxy_metal_switch|n=200`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 0.362 / OOS 0.0 — `dxy_metal_switch|n=200`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 0.362 / OOS -0.985 — `dxy_metal_switch|n=200`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 0.299 / OOS -0.075 — `dxy_metal_switch|n=200`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 0.588 / OOS -0.965 — `dxy_metal_switch|n=200`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS 0.115 / OOS -0.346 — `dxy_metal_switch|n=50`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS -0.227 / OOS 0.176 — `dxy_metal_switch|n=50`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.079 / OOS 1.163 — `dxy_metal_switch|n=50`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 0.277 / OOS 3.281 — `dxy_metal_switch|n=100`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.749 / OOS 0.605 — `dxy_metal_switch|n=100`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 0.788 / OOS -1.117 — `dxy_metal_switch|n=200`

## Best variants (full sample, reference only)
- dxy_metal_switch|n=200: Sharpe 0.356
- dxy_metal_switch|n=50: Sharpe 0.299
- dxy_metal_switch|n=100: Sharpe 0.227

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).