# H050 — copper_gold_rotation on metals_etf [1w]  🟡 WATCH

- Kind: strategy · Source: Copper/gold ratio as growth signal (risk-on industrial vs safe-haven gold)
- For system: `metals`
- Data: 2008-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `copper_gold_rotation|n=200`

## Verdict reasons
- DSR 0.8099534051944087 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) 0.22486016069019324 < 0.5
- OOS MaxDD -0.6386 worse than -0.45 (local or USD)
- only 53% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H050_copper_gold_rotation_metals_etf_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0421 | 0.0482 |
| vol | 0.2549 | 0.2415 |
| sharpe | 0.29 | 0.31642057687849057 |
| sharpe_excess_rf | 0.225 | None |
| sortino | 0.324 | 0.459 |
| max_dd | -0.6386 | -0.5979 |
| max_dd_bars | 461 | 440 |
| calmar | 0.066 | 0.081 |
| ulcer | 0.3517 | 0.2779 |
| var95 | -0.0524 | -0.0478 |
| cvar95 | -0.0756 | -0.0724 |
| omega | 1.114 | 1.125 |
| tail_ratio | 1.123 | 1.138 |
| skew | -0.174 | -0.175 |
| kurtosis | 2.999 | 3.148 |
| hit_rate | 0.524 | 0.514 |
| turnover_ann | 7.3 | None |

- **Gate Sharpe (excess of T-bill): 0.22486016069019324**
- Deflated Sharpe: **0.8099534051944087** · PBO: **0.9499728113104948** · Reality Check p: **0.656686626746507**
- PSR 0.868 · Info ratio -0.021 · Beta 0.94 · Up/Down capture 0.97/0.97
- Sharpe with 2× costs: 0.2754805623133589 · Walk-forward efficiency: 0.732
- Bootstrap: {'p_sharpe_pos': 0.863, 'cagr_p05': -0.0639, 'maxdd_p05': -0.815, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.06, '2013': -1.77, '2014': -1.37, '2015': -0.48, '2016': 0.9, '2017': 1.27, '2018': -0.81, '2019': 1.46, '2020': 1.31, '2021': 0.12, '2022': -0.43, '2023': 0.17, '2024': 0.74, '2025': 2.81, '2026': -0.34}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H050_copper_gold_rotation_metals_etf_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.33, "ann_ret": 0.3389, "bars": 446}, "bear": {"sharpe": -1.14, "ann_ret": -0.28, "bars": 334}, "calm": {"sharpe": -0.34, "ann_ret": -0.066, "bars": 401}, "stressed": {"sharpe": 0.72, "ann_ret": 0.2219, "bars": 379}, "vix_lt_20": {"sharpe": 0.21, "ann_ret": 0.0478, "bars": 582}, "vix_20_30": {"sharpe": 0.55, "ann_ret": 0.152, "bars": 167}, "vix_ge_30": {"sharpe": 0.27, "ann_ret": 0.1433, "bars": 31}, "curve_inverted": {"sharpe": 0.93, "ann_ret": 0.2182, "bars": 125}, "curve_normal": {"sharpe": 0.18, "ann_ret": 0.0464, "bars": 655}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00141}, "month": {"1": 0.00923, "2": 0.00529, "3": -0.00383, "4": 0.00694, "5": -0.00326, "6": -0.00299, "7": 0.00323, "8": 0.0045, "9": -0.0042, "10": -0.001, "11": -0.00233, "12": 0.0059}}`

## Robustness
- **delay**: `{"sharpe": 0.251, "sharpe_delayed_1bar": 0.192, "retained": 0.765}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.251, "neighbour_median": 0.361, "share_positive": 1.0, "stability": 1.438}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.248, "sharpe_median": 0.25}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.29, "cagr": 0.0421, "max_dd": -0.6386}, "vol_target_0.1": {"sharpe": 0.166, "cagr": 0.0125, "max_dd": -0.4589}, "vol_target_0.15": {"sharpe": 0.152, "cagr": 0.0113, "max_dd": -0.6119}, "vol_target_0.2": {"sharpe": 0.144, "cagr": 0.0068, "max_dd": -0.7275}, "dd_brake_0.1": {"sharpe": 0.326, "cagr": 0.0401, "max_dd": -0.4434}, "dd_brake_0.2": {"sharpe": 0.285, "cagr": 0.0362, "max_dd": -0.4629}, "equity_ma_8": {"sharpe": 0.431, "cagr": 0.0636, "max_dd": -0.3251}, "equity_ma_26": {"sharpe": 0.277, "cagr": 0.0349, "max_dd": -0.3937}, "best_by_calmar": "equity_ma_8"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.2%, Sharpe 0.251, maks. düşüş -71.3%, MC P(≤−%50) 45.6%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +1.4% | -35.1% |
| euro_2011 | -1.5% | -14.3% |
| gold_crash_2013 | -26.0% | -26.0% |
| covid_2020 | -15.9% | -23.0% |
| rates_2022 | -34.3% | -38.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.263 · -19% / (0.1, 0.2): 5/5 · 0.282 · -22% / (0.12, 0.25): 5/5 · 0.187 · -32% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.187 · -49% / 0.15: 5/5 · 0.152 · -60% / 0.25: 5/5 · 0.185 · -68% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · 0.024 · -57% / 60: 4/5 · 0.108 · -60% / 90: 4/5 · 0.134 · -69% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.251 · -71% / 0.05: 0/5 · 0.251 · -71% / 0.07: 0/5 · 0.251 · -71% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/5 · 0.145 · -69% / 0.06: 2/5 · 0.175 · -71% / 0.08: 1/5 · 0.205 · -71% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 0.845 / OOS 0.647 — `copper_gold_rotation|n=50`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 1.0 / OOS -0.746 — `copper_gold_rotation|n=50`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 0.905 / OOS -0.462 — `copper_gold_rotation|n=50`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 0.639 / OOS -0.196 — `copper_gold_rotation|n=50`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 0.508 / OOS 0.11 — `copper_gold_rotation|n=50`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 0.263 / OOS 0.204 — `copper_gold_rotation|n=50`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 0.099 / OOS 0.884 — `copper_gold_rotation|n=100`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 0.125 / OOS 1.077 — `copper_gold_rotation|n=100`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 0.436 / OOS 2.544 — `copper_gold_rotation|n=100`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 0.955 / OOS 2.27 — `copper_gold_rotation|n=100`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.418 / OOS 0.036 — `copper_gold_rotation|n=200`
- 2026-06-19 00:00:00 → 2026-12-11 00:00:00: IS 1.213 / OOS -0.377 — `copper_gold_rotation|n=200`

## Best variants (full sample, reference only)
- copper_gold_rotation|n=100: Sharpe 0.362
- copper_gold_rotation|n=50: Sharpe 0.361
- copper_gold_rotation|n=200: Sharpe 0.251

## Current targets / signals
```json
{
 "GLD": 0.5,
 "GDX": 0.5
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).