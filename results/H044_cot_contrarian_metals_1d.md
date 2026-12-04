# H044 — cot_contrarian on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Speculator positioning extremes are contrarian (Wang 2003; Sanders, Boris & Manfredo 2004)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 9 (failed: 0)
- Final variant: `cot_contrarian|look=156,thr=1.5`

## Verdict reasons
- DSR 0.746 < 0.9 (luck not excluded after 9 trials)
- OOS Sharpe (excess of T-bill) 0.11 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H044_cot_contrarian_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.023 | 0.0456 |
| vol | 0.1077 | 0.2213 |
| sharpe | 0.265 | 0.313 |
| sharpe_excess_rf | 0.11 | None |
| sortino | 0.154 | 0.431 |
| max_dd | -0.306 | -0.4721 |
| max_dd_bars | 1291 | 2108 |
| calmar | 0.075 | 0.097 |
| ulcer | 0.0825 | 0.2219 |
| var95 | -0.0092 | -0.0211 |
| cvar95 | -0.0173 | -0.0327 |
| omega | 1.063 | 1.057 |
| tail_ratio | 1.117 | 1.027 |
| skew | -0.372 | -0.694 |
| kurtosis | 11.434 | 8.61 |
| hit_rate | 0.379 | 0.528 |
| turnover_ann | 2.38 | None |

- **Gate Sharpe (excess of T-bill): 0.11**
- Deflated Sharpe: **0.746** · PBO: **0.496** · Reality Check p: **0.95**
- PSR 0.845 · Info ratio -0.258 · Beta 0.365 · Up/Down capture 0.348/0.344
- Sharpe with 2× costs: 0.249 · Walk-forward efficiency: 0.423
- Bootstrap: {'p_sharpe_pos': 0.866, 'cagr_p05': -0.0191, 'maxdd_p05': -0.4776, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.31, '2013': -1.08, '2014': 1.11, '2015': -1.29, '2016': 0.85, '2017': 2.32, '2018': -0.16, '2019': 1.29, '2020': 0.86, '2021': 0.26, '2022': 0.27, '2023': -0.27, '2024': -1.31, '2025': 2.74, '2026': -0.87}

![monthly](charts/H044_cot_contrarian_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.27, "ann_ret": 0.1223, "bars": 2225}, "bear": {"sharpe": -0.89, "ann_ret": -0.1086, "bars": 1522}, "calm": {"sharpe": 0.27, "ann_ret": 0.0234, "bars": 1973}, "stressed": {"sharpe": 0.27, "ann_ret": 0.0342, "bars": 1774}, "vix_lt_20": {"sharpe": 0.53, "ann_ret": 0.0456, "bars": 2814}, "vix_20_30": {"sharpe": -0.03, "ann_ret": -0.0052, "bars": 774}, "vix_ge_30": {"sharpe": -0.59, "ann_ret": -0.1106, "bars": 159}, "curve_inverted": {"sharpe": -0.12, "ann_ret": -0.0057, "bars": 615}, "curve_normal": {"sharpe": 0.3, "ann_ret": 0.0352, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 6e-05, "1": -0.0, "2": 0.00041, "3": -0.00014, "4": 0.00024}, "month": {"1": 0.00102, "2": 0.00054, "3": -2e-05, "4": 0.00016, "5": 5e-05, "6": -0.00061, "7": 0.00032, "8": 0.00024, "9": -0.00032, "10": 1e-05, "11": -0.00027, "12": 0.0003}}`

## Robustness
- **delay**: `{"sharpe": 0.278, "sharpe_delayed_1bar": 0.277, "retained": 0.994}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.276, "neighbour_median": 0.246, "share_positive": 1.0, "stability": 0.89}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.278, "sharpe_median": 0.28}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.265, "cagr": 0.023, "max_dd": -0.306}, "vol_target_0.1": {"sharpe": 0.313, "cagr": 0.0276, "max_dd": -0.2812}, "vol_target_0.15": {"sharpe": 0.277, "cagr": 0.0288, "max_dd": -0.3174}, "vol_target_0.2": {"sharpe": 0.227, "cagr": 0.0239, "max_dd": -0.3835}, "dd_brake_0.1": {"sharpe": 0.204, "cagr": 0.0151, "max_dd": -0.2343}, "dd_brake_0.2": {"sharpe": 0.277, "cagr": 0.0239, "max_dd": -0.2744}, "equity_ma_41": {"sharpe": 0.253, "cagr": 0.0158, "max_dd": -0.1334}, "equity_ma_125": {"sharpe": 0.297, "cagr": 0.019, "max_dd": -0.17}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.6%, Sharpe 0.278, maks. düşüş -30.3%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -18.7% | -26.9% |
| euro_2011 | -3.8% | -6.6% |
| gold_crash_2013 | -14.5% | -15.3% |
| covid_2020 | -5.4% | -11.3% |
| rates_2022 | -7.3% | -16.8% |
| tariff_apr_2025 | -0.4% | -1.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.108 · -17% / (0.1, 0.2): 4/6 · 0.114 · -23% / (0.12, 0.25): 2/6 · 0.131 · -26% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.294 · -19% / 0.15: 4/6 · 0.333 · -23% / 0.25: 2/6 · 0.319 · -28% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.152 · -28% / 60: 6/6 · 0.07 · -27% / 90: 5/6 · 0.217 · -26% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.253 · -28% / 0.05: 0/6 · 0.277 · -30% / 0.07: 0/6 · 0.278 · -30% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.263 · -30% / 0.06: 0/6 · 0.271 · -30% / 0.08: 0/6 · 0.274 · -30% |

## Walk-forward windows
- 2020-12-21 00:00:00 → 2021-06-21 00:00:00: IS 0.577 / OOS 1.698 — `cot_contrarian|look=156,thr=1.0`
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 0.851 / OOS -0.807 — `cot_contrarian|look=156,thr=1.5`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 0.572 / OOS 1.005 — `cot_contrarian|look=156,thr=1.5`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.634 / OOS 0.042 — `cot_contrarian|look=156,thr=1.0`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.531 / OOS 0.127 — `cot_contrarian|look=156,thr=1.0`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 0.513 / OOS -0.952 — `cot_contrarian|look=156,thr=2.0`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.278 / OOS 0.0 — `cot_contrarian|look=156,thr=2.0`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.189 / OOS 0.505 — `cot_contrarian|look=260,thr=1.0`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.449 / OOS 2.365 — `cot_contrarian|look=156,thr=1.0`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.529 / OOS 1.732 — `cot_contrarian|look=156,thr=1.0`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.041 / OOS 0.399 — `cot_contrarian|look=156,thr=1.0`
- 2026-06-10 00:00:00 → 2026-12-02 00:00:00: IS 0.899 / OOS -1.895 — `cot_contrarian|look=156,thr=1.5`

## Best variants (full sample, reference only)
- cot_contrarian|look=156,thr=1.0: Sharpe 0.323
- cot_contrarian|look=520,thr=1.5: Sharpe 0.279
- cot_contrarian|look=156,thr=1.5: Sharpe 0.276
- cot_contrarian|look=260,thr=1.0: Sharpe 0.258
- cot_contrarian|look=520,thr=1.0: Sharpe 0.251
- cot_contrarian|look=260,thr=1.5: Sharpe 0.212
- cot_contrarian|look=260,thr=2.0: Sharpe 0.201
- cot_contrarian|look=156,thr=2.0: Sharpe 0.176
- cot_contrarian|look=520,thr=2.0: Sharpe 0.123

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