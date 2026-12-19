# H041 — dxy_metal_switch on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Dollar-metals inverse relationship (Capie, Mills & Wood 2005)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `dxy_metal_switch|n=50`

## Verdict reasons
- DSR 0.5882889719986152 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) -0.0006761031792884285 < 0.5
- bootstrap P(SR>0) 0.683 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H041_dxy_metal_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0046 | 0.0494 |
| vol | 0.1542 | 0.2454 |
| sharpe | 0.107 | 0.3197541746624008 |
| sharpe_excess_rf | -0.001 | None |
| sortino | -0.001 | 0.444 |
| max_dd | -0.4083 | -0.5898 |
| max_dd_bars | 3330 | 2115 |
| calmar | 0.011 | 0.084 |
| ulcer | 0.2122 | 0.276 |
| var95 | -0.0139 | -0.0238 |
| cvar95 | -0.0255 | -0.0366 |
| omega | 1.03 | 1.057 |
| tail_ratio | 1.104 | 1.015 |
| skew | -1.578 | -0.463 |
| kurtosis | 24.656 | 5.089 |
| hit_rate | 0.209 | 0.514 |
| turnover_ann | 10.58 | None |

- **Gate Sharpe (excess of T-bill): -0.0006761031792884285**
- Deflated Sharpe: **0.5882889719986152** · PBO: **0.641653072321914** · Reality Check p: **0.8922155688622755**
- PSR 0.66 · Info ratio -0.324 · Beta 0.395 · Up/Down capture 0.389/0.399
- Sharpe with 2× costs: 0.07315100318400616 · Walk-forward efficiency: 0.351
- Bootstrap: {'p_sharpe_pos': 0.683, 'cagr_p05': -0.0526, 'maxdd_p05': -0.694, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.46, '2013': -1.31, '2014': 0.37, '2015': -0.61, '2016': 0.79, '2017': 0.87, '2018': -0.58, '2019': 1.11, '2020': -0.03, '2021': -0.5, '2022': -0.3, '2023': -0.01, '2024': -0.48, '2025': 2.11, '2026': -0.03}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H041_dxy_metal_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.46, "ann_ret": 0.0854, "bars": 2182}, "bear": {"sharpe": -0.83, "ann_ret": -0.0787, "bars": 1576}, "calm": {"sharpe": 0.47, "ann_ret": 0.0569, "bars": 2005}, "stressed": {"sharpe": -0.16, "ann_ret": -0.0295, "bars": 1753}, "vix_lt_20": {"sharpe": 0.35, "ann_ret": 0.0498, "bars": 2816}, "vix_20_30": {"sharpe": -0.0, "ann_ret": -0.0004, "bars": 783}, "vix_ge_30": {"sharpe": -1.98, "ann_ret": -0.4891, "bars": 159}, "curve_inverted": {"sharpe": -0.55, "ann_ret": -0.0912, "bars": 614}, "curve_normal": {"sharpe": 0.25, "ann_ret": 0.0376, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00024, "1": 6e-05, "2": 0.00012, "3": -0.00049, "4": 0.00041}, "month": {"1": -9e-05, "2": 0.00029, "3": -0.0006, "4": 0.00021, "5": -0.00037, "6": -4e-05, "7": 0.00084, "8": 0.00019, "9": 0.00013, "10": -0.00026, "11": -0.00036, "12": 0.00089}}`

## Robustness
- **delay**: `{"sharpe": 0.3, "sharpe_delayed_1bar": 0.156, "retained": 0.522}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.299, "neighbour_median": 0.291, "share_positive": 1.0, "stability": 0.975}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.297, "sharpe_median": 0.302}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.107, "cagr": 0.0046, "max_dd": -0.4083}, "vol_target_0.1": {"sharpe": 0.038, "cagr": -0.0016, "max_dd": -0.3437}, "vol_target_0.15": {"sharpe": 0.045, "cagr": -0.0043, "max_dd": -0.4407}, "vol_target_0.2": {"sharpe": 0.041, "cagr": -0.0093, "max_dd": -0.5336}, "dd_brake_0.1": {"sharpe": -0.013, "cagr": -0.0061, "max_dd": -0.3554}, "dd_brake_0.2": {"sharpe": -0.044, "cagr": -0.0139, "max_dd": -0.4636}, "equity_ma_41": {"sharpe": 0.057, "cagr": -0.0001, "max_dd": -0.3163}, "equity_ma_125": {"sharpe": -0.057, "cagr": -0.0138, "max_dd": -0.4894}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.8%, Sharpe 0.3, maks. düşüş -44.0%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +1.4% | -10.5% |
| euro_2011 | +2.1% | -8.3% |
| gold_crash_2013 | -17.3% | -17.5% |
| covid_2020 | -18.8% | -20.8% |
| rates_2022 | +0.4% | -0.4% |
| tariff_apr_2025 | -6.4% | -11.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · 0.124 · -27% / (0.1, 0.2): 6/6 · 0.125 · -30% / (0.12, 0.25): 6/6 · 0.112 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.258 · -34% / 0.15: 5/6 · 0.278 · -39% / 0.25: 4/6 · 0.275 · -44% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.228 · -28% / 60: 6/6 · 0.335 · -29% / 90: 5/6 · 0.325 · -26% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.252 · -44% / 0.05: 1/6 · 0.285 · -46% / 0.07: 1/6 · 0.295 · -44% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.267 · -46% / 0.06: 0/6 · 0.302 · -44% / 0.08: 0/6 · 0.302 · -44% |

## Walk-forward windows
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.363 / OOS 0.0 — `dxy_metal_switch|n=200`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.362 / OOS 0.0 — `dxy_metal_switch|n=200`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.362 / OOS -1.426 — `dxy_metal_switch|n=200`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.279 / OOS 0.022 — `dxy_metal_switch|n=200`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.588 / OOS -0.97 — `dxy_metal_switch|n=200`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.104 / OOS -0.299 — `dxy_metal_switch|n=50`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS -0.229 / OOS 0.182 — `dxy_metal_switch|n=50`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.079 / OOS 1.184 — `dxy_metal_switch|n=50`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 0.281 / OOS 3.253 — `dxy_metal_switch|n=100`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 0.748 / OOS 0.605 — `dxy_metal_switch|n=100`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 0.787 / OOS -1.099 — `dxy_metal_switch|n=200`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.841 / OOS 0.0 — `dxy_metal_switch|n=50`

## Best variants (full sample, reference only)
- dxy_metal_switch|n=200: Sharpe 0.355
- dxy_metal_switch|n=50: Sharpe 0.299
- dxy_metal_switch|n=100: Sharpe 0.227

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).