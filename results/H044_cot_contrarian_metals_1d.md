# H044 — cot_contrarian on metals [1d]  🟡 WATCH

- Kind: strategy · Source: Speculator positioning extremes are contrarian (Wang 2003; Sanders, Boris & Manfredo 2004)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 9 (failed: 0)
- Final variant: `cot_contrarian|look=156,thr=1.0`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 9 trials)
- OOS Sharpe (excess of T-bill) 0.11002536941606646 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H044_cot_contrarian_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.023 | 0.0448 |
| vol | 0.1095 | 0.2219 |
| sharpe | 0.263 | 0.3093005763134886 |
| sharpe_excess_rf | 0.11 | None |
| sortino | 0.154 | 0.426 |
| max_dd | -0.306 | -0.4721 |
| max_dd_bars | 1291 | 2108 |
| calmar | 0.075 | 0.095 |
| ulcer | 0.0832 | 0.223 |
| var95 | -0.0094 | -0.0213 |
| cvar95 | -0.0176 | -0.0328 |
| omega | 1.063 | 1.057 |
| tail_ratio | 1.096 | 1.023 |
| skew | -0.29 | -0.678 |
| kurtosis | 11.34 | 8.502 |
| hit_rate | 0.38 | 0.527 |
| turnover_ann | 2.37 | None |

- **Gate Sharpe (excess of T-bill): 0.11002536941606646**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.844 · Info ratio -0.253 · Beta 0.37 · Up/Down capture 0.352/0.348
- Sharpe with 2× costs: 0.24752302322951825 · Walk-forward efficiency: 0.427
- Bootstrap: {'p_sharpe_pos': 0.884, 'cagr_p05': -0.0179, 'maxdd_p05': -0.4882, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.32, '2013': -1.06, '2014': 1.11, '2015': -1.34, '2016': 0.89, '2017': 2.32, '2018': -0.16, '2019': 1.37, '2020': 0.86, '2021': 0.29, '2022': 0.27, '2023': -0.27, '2024': -1.29, '2025': 2.74, '2026': -0.8}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H044_cot_contrarian_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.27, "ann_ret": 0.1226, "bars": 2225}, "bear": {"sharpe": -0.86, "ann_ret": -0.1074, "bars": 1533}, "calm": {"sharpe": 0.28, "ann_ret": 0.0239, "bars": 1973}, "stressed": {"sharpe": 0.26, "ann_ret": 0.0341, "bars": 1785}, "vix_lt_20": {"sharpe": 0.57, "ann_ret": 0.049, "bars": 2816}, "vix_20_30": {"sharpe": -0.1, "ann_ret": -0.0157, "bars": 783}, "vix_ge_30": {"sharpe": -0.59, "ann_ret": -0.1106, "bars": 159}, "curve_inverted": {"sharpe": -0.11, "ann_ret": -0.0053, "bars": 615}, "curve_normal": {"sharpe": 0.3, "ann_ret": 0.0354, "bars": 3143}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 1e-05, "1": 3e-05, "2": 0.0004, "3": -9e-05, "4": 0.00021}, "month": {"1": 0.00101, "2": 0.00054, "3": -2e-05, "4": 0.00016, "5": 5e-05, "6": -0.0006, "7": 0.00034, "8": 0.00024, "9": -0.00032, "10": 1e-05, "11": -0.00027, "12": 0.00028}}`

## Robustness
- **delay**: `{"sharpe": 0.32, "sharpe_delayed_1bar": 0.339, "retained": 1.061}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.317, "neighbour_median": 0.25, "share_positive": 1.0, "stability": 0.788}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.316, "sharpe_median": 0.321}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.263, "cagr": 0.023, "max_dd": -0.306}, "vol_target_0.1": {"sharpe": 0.315, "cagr": 0.0278, "max_dd": -0.2825}, "vol_target_0.15": {"sharpe": 0.279, "cagr": 0.0291, "max_dd": -0.3195}, "vol_target_0.2": {"sharpe": 0.23, "cagr": 0.0244, "max_dd": -0.3834}, "dd_brake_0.1": {"sharpe": 0.21, "cagr": 0.0157, "max_dd": -0.2343}, "dd_brake_0.2": {"sharpe": 0.28, "cagr": 0.0243, "max_dd": -0.2744}, "equity_ma_41": {"sharpe": 0.262, "cagr": 0.0165, "max_dd": -0.1312}, "equity_ma_125": {"sharpe": 0.345, "cagr": 0.0225, "max_dd": -0.1705}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.3%, Sharpe 0.32, maks. düşüş -32.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -18.7% | -28.7% |
| euro_2011 | -8.5% | -10.8% |
| gold_crash_2013 | -14.5% | -15.7% |
| covid_2020 | -5.4% | -11.3% |
| rates_2022 | -8.9% | -16.8% |
| tariff_apr_2025 | -0.4% | -1.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.123 · -29% / (0.1, 0.2): 4/6 · 0.21 · -27% / (0.12, 0.25): 2/6 · 0.156 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.365 · -21% / 0.15: 5/6 · 0.387 · -25% / 0.25: 2/6 · 0.362 · -30% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.141 · -26% / 60: 6/6 · 0.186 · -20% / 90: 5/6 · 0.37 · -24% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.275 · -31% / 0.05: 0/6 · 0.319 · -33% / 0.07: 0/6 · 0.32 · -33% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.306 · -35% / 0.06: 0/6 · 0.313 · -33% / 0.08: 0/6 · 0.316 · -33% |

## Walk-forward windows
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.857 / OOS -0.74 — `cot_contrarian|look=156,thr=1.5`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.592 / OOS 0.523 — `cot_contrarian|look=156,thr=1.5`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.584 / OOS 0.256 — `cot_contrarian|look=156,thr=1.0`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS 0.531 / OOS 0.18 — `cot_contrarian|look=156,thr=1.0`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS 0.518 / OOS -1.042 — `cot_contrarian|look=156,thr=2.0`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS 0.277 / OOS 0.0 — `cot_contrarian|look=156,thr=2.0`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS 0.189 / OOS 0.505 — `cot_contrarian|look=260,thr=1.0`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS 0.447 / OOS 2.352 — `cot_contrarian|look=156,thr=1.0`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS 0.525 / OOS 1.983 — `cot_contrarian|look=156,thr=1.0`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.073 / OOS 0.35 — `cot_contrarian|look=156,thr=1.0`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 0.908 / OOS -1.61 — `cot_contrarian|look=156,thr=1.5`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.356 / OOS -1.746 — `cot_contrarian|look=156,thr=1.0`

## Best variants (full sample, reference only)
- cot_contrarian|look=156,thr=1.0: Sharpe 0.317
- cot_contrarian|look=520,thr=1.5: Sharpe 0.273
- cot_contrarian|look=156,thr=1.5: Sharpe 0.271
- cot_contrarian|look=260,thr=1.0: Sharpe 0.254
- cot_contrarian|look=520,thr=1.0: Sharpe 0.246
- cot_contrarian|look=260,thr=1.5: Sharpe 0.207
- cot_contrarian|look=260,thr=2.0: Sharpe 0.195
- cot_contrarian|look=156,thr=2.0: Sharpe 0.171
- cot_contrarian|look=520,thr=2.0: Sharpe 0.122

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