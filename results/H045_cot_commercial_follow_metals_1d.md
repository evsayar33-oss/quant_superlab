# H045 — cot_commercial_follow on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Commercial hedgers' positioning leads prices (Bessembinder & Chan 1992)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 4 (failed: 0)
- Final variant: `cot_commercial_follow|look=156,thr=0.5`

## Verdict reasons
- DSR 0.8751672581638225 < 0.9 (luck not excluded after 4 trials)
- OOS Sharpe (excess of T-bill) 0.1975547476235364 < 0.5
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H045_cot_commercial_follow_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0328 | 0.0448 |
| vol | 0.1086 | 0.2219 |
| sharpe | 0.351 | 0.3093005763134886 |
| sharpe_excess_rf | 0.198 | None |
| sortino | 0.283 | 0.426 |
| max_dd | -0.2902 | -0.4721 |
| max_dd_bars | 1229 | 2108 |
| calmar | 0.113 | 0.095 |
| ulcer | 0.0568 | 0.223 |
| var95 | -0.0094 | -0.0213 |
| cvar95 | -0.0174 | -0.0328 |
| omega | 1.09 | 1.057 |
| tail_ratio | 1.056 | 1.023 |
| skew | 0.253 | -0.678 |
| kurtosis | 17.911 | 8.502 |
| hit_rate | 0.354 | 0.527 |
| turnover_ann | 5.21 | None |

- **Gate Sharpe (excess of T-bill): 0.1975547476235364**
- Deflated Sharpe: **0.8751672581638225** · PBO: **0.5024469820554649** · Reality Check p: **0.9500998003992016**
- PSR 0.913 · Info ratio -0.188 · Beta 0.352 · Up/Down capture 0.332/0.319
- Sharpe with 2× costs: 0.3178775713039497 · Walk-forward efficiency: 0.583
- Bootstrap: {'p_sharpe_pos': 0.939, 'cagr_p05': -0.0089, 'maxdd_p05': -0.4426, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.81, '2013': -0.28, '2014': 0.25, '2015': -0.47, '2016': 1.2, '2017': 2.19, '2018': 0.06, '2019': 1.22, '2020': 0.94, '2021': 0.2, '2022': 0.53, '2023': 0.37, '2024': 0.25, '2025': 2.5, '2026': -0.83}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H045_cot_commercial_follow_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.34, "ann_ret": 0.1214, "bars": 2225}, "bear": {"sharpe": -0.64, "ann_ret": -0.0827, "bars": 1533}, "calm": {"sharpe": 0.23, "ann_ret": 0.0203, "bars": 1973}, "stressed": {"sharpe": 0.45, "ann_ret": 0.0579, "bars": 1785}, "vix_lt_20": {"sharpe": 0.6, "ann_ret": 0.0516, "bars": 2816}, "vix_20_30": {"sharpe": 0.06, "ann_ret": 0.0089, "bars": 783}, "vix_ge_30": {"sharpe": -0.24, "ann_ret": -0.0553, "bars": 159}, "curve_inverted": {"sharpe": 0.29, "ann_ret": 0.0134, "bars": 615}, "curve_normal": {"sharpe": 0.37, "ann_ret": 0.043, "bars": 3143}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00012, "1": -1e-05, "2": 0.00033, "3": 3e-05, "4": 0.00029}, "month": {"1": 0.00078, "2": 0.00053, "3": 0.00015, "4": 0.00032, "5": 0.00015, "6": -0.00051, "7": 0.00026, "8": 0.00015, "9": -0.00023, "10": 3e-05, "11": -0.00032, "12": 0.00057}}`

## Robustness
- **delay**: `{"sharpe": 0.283, "sharpe_delayed_1bar": 0.266, "retained": 0.941}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.28, "neighbour_median": 0.218, "share_positive": 1.0, "stability": 0.779}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.276, "sharpe_median": 0.284}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.351, "cagr": 0.0328, "max_dd": -0.2902}, "vol_target_0.1": {"sharpe": 0.416, "cagr": 0.0392, "max_dd": -0.2631}, "vol_target_0.15": {"sharpe": 0.348, "cagr": 0.0389, "max_dd": -0.3092}, "vol_target_0.2": {"sharpe": 0.308, "cagr": 0.0372, "max_dd": -0.3569}, "dd_brake_0.1": {"sharpe": 0.378, "cagr": 0.0315, "max_dd": -0.2093}, "dd_brake_0.2": {"sharpe": 0.372, "cagr": 0.0342, "max_dd": -0.2566}, "equity_ma_41": {"sharpe": 0.234, "cagr": 0.0138, "max_dd": -0.2016}, "equity_ma_125": {"sharpe": 0.382, "cagr": 0.0245, "max_dd": -0.134}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.8%, Sharpe 0.283, maks. düşüş -30.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -21.5% | -27.7% |
| euro_2011 | -9.0% | -13.4% |
| gold_crash_2013 | -13.6% | -14.8% |
| covid_2020 | -4.6% | -16.0% |
| rates_2022 | -10.3% | -16.8% |
| tariff_apr_2025 | -2.0% | -3.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · 0.07 · -33% / (0.1, 0.2): 5/6 · 0.166 · -27% / (0.12, 0.25): 4/6 · 0.052 · -30% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.321 · -17% / 0.15: 4/6 · 0.308 · -23% / 0.25: 2/6 · 0.306 · -28% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.103 · -32% / 60: 6/6 · 0.052 · -27% / 90: 5/6 · 0.258 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/6 · 0.284 · -28% / 0.05: 0/6 · 0.276 · -31% / 0.07: 0/6 · 0.283 · -31% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/6 · 0.284 · -31% / 0.06: 0/6 · 0.276 · -31% / 0.08: 0/6 · 0.278 · -31% |

## Walk-forward windows
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.725 / OOS -0.565 — `cot_commercial_follow|look=156,thr=0.5`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.628 / OOS 1.079 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.731 / OOS 0.55 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS 0.716 / OOS 0.167 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS 0.593 / OOS 0.642 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS 0.551 / OOS -0.106 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS 0.342 / OOS 2.824 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS 0.652 / OOS 1.859 — `cot_commercial_follow|look=156,thr=1.0`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS 0.617 / OOS 1.989 — `cot_commercial_follow|look=260,thr=0.5`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.278 / OOS 0.916 — `cot_commercial_follow|look=156,thr=0.5`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 1.261 / OOS -1.773 — `cot_commercial_follow|look=156,thr=0.5`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.389 / OOS -1.746 — `cot_commercial_follow|look=156,thr=0.5`

## Best variants (full sample, reference only)
- cot_commercial_follow|look=156,thr=0.5: Sharpe 0.28
- cot_commercial_follow|look=260,thr=0.5: Sharpe 0.223
- cot_commercial_follow|look=156,thr=1.0: Sharpe 0.213
- cot_commercial_follow|look=260,thr=1.0: Sharpe 0.154

## Current targets / signals
```json
{
 "GC=F": 0.2,
 "SI=F": 0.2,
 "HG=F": 0.2,
 "PL=F": 0.2,
 "PA=F": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).