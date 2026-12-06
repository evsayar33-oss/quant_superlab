# H041 — dxy_metal_switch on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Dollar-metals inverse relationship (Capie, Mills & Wood 2005)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `dxy_metal_switch|n=200`

## Verdict reasons
- DSR 0.58 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) 0.0 < 0.5
- bootstrap P(SR>0) 0.686 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H041_dxy_metal_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0046 | 0.0532 |
| vol | 0.1544 | 0.2448 |
| sharpe | 0.108 | 0.335 |
| sharpe_excess_rf | 0.0 | None |
| sortino | 0.0 | 0.465 |
| max_dd | -0.4083 | -0.5898 |
| max_dd_bars | 3330 | 2115 |
| calmar | 0.011 | 0.09 |
| ulcer | 0.2123 | 0.2756 |
| var95 | -0.0139 | -0.0237 |
| cvar95 | -0.0255 | -0.0364 |
| omega | 1.03 | 1.06 |
| tail_ratio | 1.104 | 1.012 |
| skew | -1.576 | -0.457 |
| kurtosis | 24.583 | 5.119 |
| hit_rate | 0.209 | 0.515 |
| turnover_ann | 10.61 | None |

- **Gate Sharpe (excess of T-bill): 0.0**
- Deflated Sharpe: **0.58** · PBO: **0.619** · Reality Check p: **0.9**
- PSR 0.66 · Info ratio -0.344 · Beta 0.398 · Up/Down capture 0.39/0.401
- Sharpe with 2× costs: 0.073 · Walk-forward efficiency: 0.374
- Bootstrap: {'p_sharpe_pos': 0.686, 'cagr_p05': -0.056, 'maxdd_p05': -0.681, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.46, '2013': -1.31, '2014': 0.37, '2015': -0.61, '2016': 0.79, '2017': 0.87, '2018': -0.58, '2019': 1.11, '2020': -0.03, '2021': -0.5, '2022': -0.3, '2023': -0.01, '2024': -0.48, '2025': 2.11, '2026': -0.03}

![monthly](charts/H041_dxy_metal_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.46, "ann_ret": 0.0854, "bars": 2182}, "bear": {"sharpe": -0.83, "ann_ret": -0.0792, "bars": 1566}, "calm": {"sharpe": 0.47, "ann_ret": 0.0569, "bars": 2005}, "stressed": {"sharpe": -0.16, "ann_ret": -0.0297, "bars": 1743}, "vix_lt_20": {"sharpe": 0.35, "ann_ret": 0.0499, "bars": 2815}, "vix_20_30": {"sharpe": -0.0, "ann_ret": -0.0004, "bars": 774}, "vix_ge_30": {"sharpe": -1.98, "ann_ret": -0.489, "bars": 159}, "curve_inverted": {"sharpe": -0.55, "ann_ret": -0.0912, "bars": 614}, "curve_normal": {"sharpe": 0.25, "ann_ret": 0.0377, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00024, "1": 6e-05, "2": 0.00012, "3": -0.00049, "4": 0.00041}, "month": {"1": -9e-05, "2": 0.00029, "3": -0.0006, "4": 0.00021, "5": -0.00037, "6": -4e-05, "7": 0.00084, "8": 0.00019, "9": 0.00013, "10": -0.00026, "11": -0.00036, "12": 0.00092}}`

## Robustness
- **delay**: `{"sharpe": 0.359, "sharpe_delayed_1bar": 0.359, "retained": 0.999}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.356, "neighbour_median": 0.263, "share_positive": 1.0, "stability": 0.74}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.355, "sharpe_median": 0.361}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.108, "cagr": 0.0046, "max_dd": -0.4083}, "vol_target_0.1": {"sharpe": 0.038, "cagr": -0.0016, "max_dd": -0.3437}, "vol_target_0.15": {"sharpe": 0.045, "cagr": -0.0043, "max_dd": -0.4408}, "vol_target_0.2": {"sharpe": 0.041, "cagr": -0.0094, "max_dd": -0.5337}, "dd_brake_0.1": {"sharpe": -0.013, "cagr": -0.0061, "max_dd": -0.3554}, "dd_brake_0.2": {"sharpe": -0.044, "cagr": -0.014, "max_dd": -0.4636}, "equity_ma_41": {"sharpe": 0.057, "cagr": -0.0001, "max_dd": -0.3163}, "equity_ma_125": {"sharpe": -0.057, "cagr": -0.0138, "max_dd": -0.4894}, "best_by_calmar": "none"}`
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
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/6 · 0.314 · -39% / 0.05: 2/6 · 0.335 · -38% / 0.07: 1/6 · 0.355 · -38% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.336 · -38% / 0.06: 0/6 · 0.357 · -38% / 0.08: 0/6 · 0.362 · -38% |

## Walk-forward windows
- 2020-12-17 00:00:00 → 2021-06-17 00:00:00: IS 0.372 / OOS -0.393 — `dxy_metal_switch|n=100`
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.363 / OOS 0.0 — `dxy_metal_switch|n=200`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.362 / OOS 0.0 — `dxy_metal_switch|n=200`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.362 / OOS -1.426 — `dxy_metal_switch|n=200`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.279 / OOS 0.022 — `dxy_metal_switch|n=200`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.588 / OOS -0.969 — `dxy_metal_switch|n=200`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.104 / OOS -0.299 — `dxy_metal_switch|n=50`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS -0.229 / OOS 0.182 — `dxy_metal_switch|n=50`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.079 / OOS 1.184 — `dxy_metal_switch|n=50`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 0.281 / OOS 3.253 — `dxy_metal_switch|n=100`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 0.748 / OOS 0.605 — `dxy_metal_switch|n=100`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 0.787 / OOS -1.108 — `dxy_metal_switch|n=200`

## Best variants (full sample, reference only)
- dxy_metal_switch|n=200: Sharpe 0.356
- dxy_metal_switch|n=50: Sharpe 0.299
- dxy_metal_switch|n=100: Sharpe 0.227

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).