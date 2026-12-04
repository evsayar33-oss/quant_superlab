# H045 — cot_commercial_follow on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Commercial hedgers' positioning leads prices (Bessembinder & Chan 1992)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 4 (failed: 0)
- Final variant: `cot_commercial_follow|look=156,thr=0.5`

## Verdict reasons
- DSR 0.883 < 0.9 (luck not excluded after 4 trials)
- OOS Sharpe (excess of T-bill) 0.208 < 0.5
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H045_cot_commercial_follow_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0337 | 0.0456 |
| vol | 0.1068 | 0.2213 |
| sharpe | 0.363 | 0.313 |
| sharpe_excess_rf | 0.208 | None |
| sortino | 0.296 | 0.431 |
| max_dd | -0.2902 | -0.4721 |
| max_dd_bars | 1229 | 2108 |
| calmar | 0.116 | 0.097 |
| ulcer | 0.0552 | 0.2219 |
| var95 | -0.0092 | -0.0211 |
| cvar95 | -0.0171 | -0.0327 |
| omega | 1.093 | 1.057 |
| tail_ratio | 1.068 | 1.027 |
| skew | 0.197 | -0.694 |
| kurtosis | 18.425 | 8.61 |
| hit_rate | 0.354 | 0.528 |
| turnover_ann | 5.22 | None |

- **Gate Sharpe (excess of T-bill): 0.208**
- Deflated Sharpe: **0.883** · PBO: **0.598** · Reality Check p: **0.944**
- PSR 0.92 · Info ratio -0.187 · Beta 0.346 · Up/Down capture 0.328/0.315
- Sharpe with 2× costs: 0.329 · Walk-forward efficiency: 0.595
- Bootstrap: {'p_sharpe_pos': 0.938, 'cagr_p05': -0.0077, 'maxdd_p05': -0.4403, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.87, '2013': -0.28, '2014': 0.25, '2015': -0.47, '2016': 1.19, '2017': 2.19, '2018': 0.06, '2019': 1.22, '2020': 0.94, '2021': 0.2, '2022': 0.53, '2023': 0.37, '2024': 0.25, '2025': 2.5, '2026': -0.9}

![monthly](charts/H045_cot_commercial_follow_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.34, "ann_ret": 0.1214, "bars": 2225}, "bear": {"sharpe": -0.65, "ann_ret": -0.0819, "bars": 1522}, "calm": {"sharpe": 0.23, "ann_ret": 0.0202, "bars": 1973}, "stressed": {"sharpe": 0.47, "ann_ret": 0.0595, "bars": 1774}, "vix_lt_20": {"sharpe": 0.58, "ann_ret": 0.0492, "bars": 2814}, "vix_20_30": {"sharpe": 0.15, "ann_ret": 0.0204, "bars": 774}, "vix_ge_30": {"sharpe": -0.24, "ann_ret": -0.0553, "bars": 159}, "curve_inverted": {"sharpe": 0.29, "ann_ret": 0.0134, "bars": 615}, "curve_normal": {"sharpe": 0.38, "ann_ret": 0.0438, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00018, "1": -3e-05, "2": 0.00033, "3": -2e-05, "4": 0.00031}, "month": {"1": 0.00079, "2": 0.00053, "3": 0.00015, "4": 0.00032, "5": 0.00015, "6": -0.00051, "7": 0.00026, "8": 0.00015, "9": -0.00023, "10": 3e-05, "11": -0.00032, "12": 0.00061}}`

## Robustness
- **delay**: `{"sharpe": 0.287, "sharpe_delayed_1bar": 0.27, "retained": 0.941}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.285, "neighbour_median": 0.223, "share_positive": 1.0, "stability": 0.782}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.283, "sharpe_median": 0.29}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.363, "cagr": 0.0337, "max_dd": -0.2902}, "vol_target_0.1": {"sharpe": 0.421, "cagr": 0.0398, "max_dd": -0.2634}, "vol_target_0.15": {"sharpe": 0.353, "cagr": 0.0395, "max_dd": -0.3094}, "vol_target_0.2": {"sharpe": 0.313, "cagr": 0.0379, "max_dd": -0.3569}, "dd_brake_0.1": {"sharpe": 0.385, "cagr": 0.0321, "max_dd": -0.2093}, "dd_brake_0.2": {"sharpe": 0.378, "cagr": 0.0348, "max_dd": -0.2566}, "equity_ma_41": {"sharpe": 0.22, "cagr": 0.0128, "max_dd": -0.2016}, "equity_ma_125": {"sharpe": 0.376, "cagr": 0.0241, "max_dd": -0.1291}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.8%, Sharpe 0.287, maks. düşüş -30.9%, MC P(≤−%50) 0.0%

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
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.323 · -17% / 0.15: 4/6 · 0.31 · -23% / 0.25: 2/6 · 0.309 · -28% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.097 · -32% / 60: 6/6 · 0.052 · -27% / 90: 5/6 · 0.258 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/6 · 0.289 · -28% / 0.05: 0/6 · 0.281 · -31% / 0.07: 0/6 · 0.287 · -31% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/6 · 0.289 · -31% / 0.06: 0/6 · 0.28 · -31% / 0.08: 0/6 · 0.283 · -31% |

## Walk-forward windows
- 2020-12-21 00:00:00 → 2021-06-21 00:00:00: IS 0.662 / OOS 0.907 — `cot_commercial_follow|look=156,thr=0.5`
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 0.714 / OOS -0.606 — `cot_commercial_follow|look=156,thr=0.5`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 0.604 / OOS 1.503 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.78 / OOS 0.34 — `cot_commercial_follow|look=156,thr=1.0`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.716 / OOS 0.095 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 0.587 / OOS 0.73 — `cot_commercial_follow|look=156,thr=1.0`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.552 / OOS -0.106 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.342 / OOS 2.853 — `cot_commercial_follow|look=156,thr=1.0`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.654 / OOS 1.848 — `cot_commercial_follow|look=156,thr=1.0`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.617 / OOS 1.767 — `cot_commercial_follow|look=260,thr=0.5`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.247 / OOS 0.976 — `cot_commercial_follow|look=156,thr=0.5`
- 2026-06-10 00:00:00 → 2026-12-02 00:00:00: IS 1.253 / OOS -2.015 — `cot_commercial_follow|look=156,thr=0.5`

## Best variants (full sample, reference only)
- cot_commercial_follow|look=156,thr=0.5: Sharpe 0.285
- cot_commercial_follow|look=260,thr=0.5: Sharpe 0.228
- cot_commercial_follow|look=156,thr=1.0: Sharpe 0.218
- cot_commercial_follow|look=260,thr=1.0: Sharpe 0.157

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