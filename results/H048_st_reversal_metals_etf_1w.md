# H048 — st_reversal on metals_etf [1w]  🟡 WATCH

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `metals`
- Data: 2008-01-04 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=5,top_n=3`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.481 < 0.5
- OOS MaxDD -0.519 worse than -0.45 (local or USD)
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H048_st_reversal_metals_etf_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.91 | 14.91 |
| cagr | 0.1157 | 0.0515 |
| vol | 0.2678 | 0.2413 |
| sharpe | 0.543 | 0.329 |
| sharpe_excess_rf | 0.481 | None |
| sortino | 0.728 | 0.478 |
| max_dd | -0.519 | -0.5979 |
| max_dd_bars | 376 | 440 |
| calmar | 0.223 | 0.086 |
| ulcer | 0.2177 | 0.2777 |
| var95 | -0.0539 | -0.0478 |
| cvar95 | -0.0803 | -0.0724 |
| omega | 1.227 | 1.131 |
| tail_ratio | 1.159 | 1.138 |
| skew | 0.166 | -0.178 |
| kurtosis | 2.435 | 3.166 |
| hit_rate | 0.52 | 0.515 |
| turnover_ann | 19.36 | None |

- **Gate Sharpe (excess of T-bill): 0.481**
- Deflated Sharpe: **0.966** · PBO: **0.617** · Reality Check p: **0.262**
- PSR 0.982 · Info ratio 0.564 · Beta 0.999 · Up/Down capture 1.056/0.955
- Sharpe with 2× costs: 0.507 · Walk-forward efficiency: 0.969
- Bootstrap: {'p_sharpe_pos': 0.986, 'cagr_p05': -0.0073, 'maxdd_p05': -0.7341, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.75, '2013': -1.2, '2014': -0.73, '2015': 0.04, '2016': 0.71, '2017': 1.17, '2018': -0.31, '2019': 1.73, '2020': 1.98, '2021': -0.23, '2022': 0.46, '2023': 0.41, '2024': 0.86, '2025': 3.45, '2026': -0.2}

![monthly](charts/H048_st_reversal_metals_etf_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.77, "ann_ret": 0.4308, "bars": 446}, "bear": {"sharpe": -0.82, "ann_ret": -0.2371, "bars": 333}, "calm": {"sharpe": 0.07, "ann_ret": 0.0152, "bars": 401}, "stressed": {"sharpe": 0.94, "ann_ret": 0.2834, "bars": 378}, "vix_lt_20": {"sharpe": 0.66, "ann_ret": 0.1628, "bars": 582}, "vix_20_30": {"sharpe": 0.49, "ann_ret": 0.1451, "bars": 166}, "vix_ge_30": {"sharpe": -0.4, "ann_ret": -0.1813, "bars": 31}, "curve_inverted": {"sharpe": 0.48, "ann_ret": 0.1261, "bars": 125}, "curve_normal": {"sharpe": 0.55, "ann_ret": 0.149, "bars": 654}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00278}, "month": {"1": 0.00833, "2": 0.0038, "3": 0.0036, "4": 0.00607, "5": -0.00057, "6": -0.00388, "7": 0.00457, "8": 0.00413, "9": -0.00066, "10": -0.00032, "11": -0.00043, "12": 0.00898}}`

## Robustness
- **delay**: `{"sharpe": 0.394, "sharpe_delayed_1bar": 0.331, "retained": 0.84}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.393, "neighbour_median": 0.364, "share_positive": 1.0, "stability": 0.927}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.366, "sharpe_median": 0.407}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.543, "cagr": 0.1157, "max_dd": -0.519}, "vol_target_0.1": {"sharpe": 0.397, "cagr": 0.0411, "max_dd": -0.3843}, "vol_target_0.15": {"sharpe": 0.373, "cagr": 0.0518, "max_dd": -0.5243}, "vol_target_0.2": {"sharpe": 0.359, "cagr": 0.0584, "max_dd": -0.6364}, "dd_brake_0.1": {"sharpe": 0.526, "cagr": 0.085, "max_dd": -0.3602}, "dd_brake_0.2": {"sharpe": 0.539, "cagr": 0.0983, "max_dd": -0.3704}, "equity_ma_8": {"sharpe": 0.345, "cagr": 0.0489, "max_dd": -0.3882}, "equity_ma_26": {"sharpe": 0.435, "cagr": 0.0662, "max_dd": -0.37}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +7.5%, Sharpe 0.394, maks. düşüş -57.3%, MC P(≤−%50) 37.8%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +1.1% | -33.4% |
| euro_2011 | -18.7% | -23.3% |
| gold_crash_2013 | -21.8% | -18.3% |
| covid_2020 | -26.7% | -27.6% |
| rates_2022 | -30.1% | -31.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.075 · -58% / (0.1, 0.2): 5/5 · 0.11 · -57% / (0.12, 0.25): 5/5 · 0.286 · -38% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.109 · -48% / 0.15: 5/5 · 0.173 · -54% / 0.25: 4/5 · 0.296 · -57% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · 0.143 · -56% / 60: 5/5 · -0.009 · -63% / 90: 5/5 · 0.102 · -60% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.394 · -57% / 0.05: 0/5 · 0.394 · -57% / 0.07: 0/5 · 0.394 · -57% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/5 · 0.326 · -56% / 0.06: 2/5 · 0.321 · -58% / 0.08: 1/5 · 0.354 · -57% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 1.257 / OOS 0.046 — `st_reversal|lookback=21,top_n=3`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 1.199 / OOS -0.879 — `st_reversal|lookback=21,top_n=3`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 1.107 / OOS 0.362 — `st_reversal|lookback=21,top_n=3`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 0.812 / OOS 0.641 — `st_reversal|lookback=21,top_n=3`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 0.803 / OOS 0.631 — `st_reversal|lookback=21,top_n=3`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 0.527 / OOS 0.298 — `st_reversal|lookback=21,top_n=3`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 0.258 / OOS 1.267 — `st_reversal|lookback=5,top_n=5`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 0.361 / OOS 0.946 — `st_reversal|lookback=5,top_n=5`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 0.605 / OOS 2.117 — `st_reversal|lookback=5,top_n=3`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 0.996 / OOS 3.631 — `st_reversal|lookback=5,top_n=3`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.703 / OOS 0.693 — `st_reversal|lookback=5,top_n=3`
- 2026-06-19 00:00:00 → 2026-12-04 00:00:00: IS 1.536 / OOS -0.513 — `st_reversal|lookback=5,top_n=3`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=3: Sharpe 0.427
- st_reversal|lookback=5,top_n=3: Sharpe 0.393
- st_reversal|lookback=21,top_n=5: Sharpe 0.371
- st_reversal|lookback=5,top_n=5: Sharpe 0.364
- st_reversal|lookback=10,top_n=5: Sharpe 0.308
- st_reversal|lookback=10,top_n=3: Sharpe 0.275

## Current targets / signals
```json
{
 "SLV": 0.3333,
 "CPER": 0.3333,
 "COPX": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).