# H045 — cot_commercial_follow on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Commercial hedgers' positioning leads prices (Bessembinder & Chan 1992)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 4 (failed: 0)
- Final variant: `cot_commercial_follow|look=156,thr=0.5`

## Verdict reasons
- DSR 0.897 < 0.9 (luck not excluded after 4 trials)
- OOS Sharpe (excess of T-bill) 0.225 < 0.5
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H045_cot_commercial_follow_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0357 | 0.0478 |
| vol | 0.1072 | 0.2214 |
| sharpe | 0.381 | 0.322 |
| sharpe_excess_rf | 0.225 | None |
| sortino | 0.323 | 0.444 |
| max_dd | -0.2902 | -0.4721 |
| max_dd_bars | 1229 | 2108 |
| calmar | 0.123 | 0.101 |
| ulcer | 0.0554 | 0.2221 |
| var95 | -0.0092 | -0.0211 |
| cvar95 | -0.0171 | -0.0327 |
| omega | 1.098 | 1.059 |
| tail_ratio | 1.069 | 1.028 |
| skew | 0.227 | -0.69 |
| kurtosis | 18.329 | 8.588 |
| hit_rate | 0.354 | 0.528 |
| turnover_ann | 5.22 | None |

- **Gate Sharpe (excess of T-bill): 0.225**
- Deflated Sharpe: **0.897** · PBO: **0.618** · Reality Check p: **0.936**
- PSR 0.929 · Info ratio -0.188 · Beta 0.348 · Up/Down capture 0.329/0.315
- Sharpe with 2× costs: 0.347 · Walk-forward efficiency: 0.624
- Bootstrap: {'p_sharpe_pos': 0.938, 'cagr_p05': -0.0097, 'maxdd_p05': -0.4456, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.81, '2013': -0.28, '2014': 0.25, '2015': -0.47, '2016': 1.2, '2017': 2.19, '2018': 0.06, '2019': 1.22, '2020': 0.94, '2021': 0.2, '2022': 0.53, '2023': 0.37, '2024': 0.25, '2025': 2.5, '2026': -0.69}

![monthly](charts/H045_cot_commercial_follow_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.34, "ann_ret": 0.1214, "bars": 2225}, "bear": {"sharpe": -0.6, "ann_ret": -0.0769, "bars": 1523}, "calm": {"sharpe": 0.23, "ann_ret": 0.0203, "bars": 1973}, "stressed": {"sharpe": 0.5, "ann_ret": 0.0637, "bars": 1775}, "vix_lt_20": {"sharpe": 0.61, "ann_ret": 0.0523, "bars": 2815}, "vix_20_30": {"sharpe": 0.14, "ann_ret": 0.0189, "bars": 774}, "vix_ge_30": {"sharpe": -0.24, "ann_ret": -0.0553, "bars": 159}, "curve_inverted": {"sharpe": 0.29, "ann_ret": 0.0134, "bars": 615}, "curve_normal": {"sharpe": 0.4, "ann_ret": 0.0462, "bars": 3133}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00018, "1": -3e-05, "2": 0.00035, "3": 0.0, "4": 0.00032}, "month": {"1": 0.00078, "2": 0.00053, "3": 0.00015, "4": 0.00032, "5": 0.00015, "6": -0.00051, "7": 0.00026, "8": 0.00015, "9": -0.00023, "10": 3e-05, "11": -0.00032, "12": 0.00072}}`

## Robustness
- **delay**: `{"sharpe": 0.302, "sharpe_delayed_1bar": 0.285, "retained": 0.945}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.299, "neighbour_median": 0.239, "share_positive": 1.0, "stability": 0.798}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.295, "sharpe_median": 0.303}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.381, "cagr": 0.0357, "max_dd": -0.2902}, "vol_target_0.1": {"sharpe": 0.426, "cagr": 0.0403, "max_dd": -0.2632}, "vol_target_0.15": {"sharpe": 0.36, "cagr": 0.0405, "max_dd": -0.3092}, "vol_target_0.2": {"sharpe": 0.321, "cagr": 0.0394, "max_dd": -0.3569}, "dd_brake_0.1": {"sharpe": 0.394, "cagr": 0.0329, "max_dd": -0.2093}, "dd_brake_0.2": {"sharpe": 0.386, "cagr": 0.0356, "max_dd": -0.2566}, "equity_ma_41": {"sharpe": 0.235, "cagr": 0.0138, "max_dd": -0.2016}, "equity_ma_125": {"sharpe": 0.382, "cagr": 0.0246, "max_dd": -0.134}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.0%, Sharpe 0.302, maks. düşüş -30.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -21.5% | -25.9% |
| euro_2011 | -9.0% | -13.4% |
| gold_crash_2013 | -13.6% | -14.2% |
| covid_2020 | -4.6% | -16.0% |
| rates_2022 | -10.3% | -16.8% |
| tariff_apr_2025 | -2.0% | -3.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · 0.07 · -33% / (0.1, 0.2): 5/6 · 0.166 · -27% / (0.12, 0.25): 4/6 · 0.052 · -30% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.328 · -17% / 0.15: 4/6 · 0.316 · -23% / 0.25: 2/6 · 0.318 · -28% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.097 · -32% / 60: 6/6 · 0.052 · -27% / 90: 5/6 · 0.258 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/6 · 0.303 · -28% / 0.05: 0/6 · 0.295 · -31% / 0.07: 0/6 · 0.302 · -31% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/6 · 0.304 · -31% / 0.06: 0/6 · 0.295 · -31% / 0.08: 0/6 · 0.297 · -31% |

## Walk-forward windows
- 2020-12-22 00:00:00 → 2021-06-22 00:00:00: IS 0.662 / OOS 1.017 — `cot_commercial_follow|look=156,thr=0.5`
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.725 / OOS -0.565 — `cot_commercial_follow|look=156,thr=0.5`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.628 / OOS 1.079 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.731 / OOS 0.55 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS 0.716 / OOS 0.167 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS 0.593 / OOS 0.642 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS 0.551 / OOS -0.106 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS 0.342 / OOS 2.823 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS 0.652 / OOS 1.859 — `cot_commercial_follow|look=156,thr=1.0`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS 0.617 / OOS 1.989 — `cot_commercial_follow|look=260,thr=0.5`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.278 / OOS 0.916 — `cot_commercial_follow|look=156,thr=0.5`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 1.261 / OOS -1.646 — `cot_commercial_follow|look=156,thr=0.5`

## Best variants (full sample, reference only)
- cot_commercial_follow|look=156,thr=0.5: Sharpe 0.299
- cot_commercial_follow|look=260,thr=0.5: Sharpe 0.242
- cot_commercial_follow|look=156,thr=1.0: Sharpe 0.235
- cot_commercial_follow|look=260,thr=1.0: Sharpe 0.174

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