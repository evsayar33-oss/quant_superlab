# H015 — qvm_composite on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Asness, Moskowitz & Pedersen (2013) Value and Momentum Everywhere; AQR QMJ
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `qvm_composite|top_n=5,w_value=0.5,w_mom=0.2`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 18 trials)
- OOS MaxDD -0.5277 worse than -0.45 (local or USD)
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H015_qvm_composite_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.7274 | 0.4244 |
| vol | 0.3104 | 0.2647 |
| sharpe | 1.918 | 1.469785473458522 |
| sharpe_excess_rf | 1.845 | None |
| sortino | 2.838 | 2.167 |
| max_dd | -0.4461 | -0.3222 |
| max_dd_bars | 359 | 371 |
| calmar | 1.631 | 1.317 |
| ulcer | 0.1038 | 0.0891 |
| var95 | -0.027 | -0.0241 |
| cvar95 | -0.0424 | -0.0377 |
| omega | 1.404 | 1.299 |
| tail_ratio | 1.207 | 1.085 |
| skew | 0.133 | -0.045 |
| kurtosis | 7.032 | 8.843 |
| hit_rate | 0.559 | 0.537 |
| turnover_ann | 4.21 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.9287275571535002**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 1.0 · Info ratio 1.274 · Beta 1.001 · Up/Down capture 1.054/0.912
- Sharpe with 2× costs: 1.891398653214538 · Walk-forward efficiency: 0.947
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.4489, 'maxdd_p05': -0.5554, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.69, '2017': 4.87, '2018': -0.05, '2019': 3.07, '2020': 2.62, '2021': 2.47, '2022': 4.5, '2023': 0.91, '2024': 1.29, '2025': 0.8, '2026': 0.58}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR 0.3304 · Sharpe 0.993 · excess-rf Sharpe 0.929 · MaxDD -0.5277

![monthly](charts/H015_qvm_composite_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.76, "ann_ret": 0.849, "bars": 2075}, "bear": {"sharpe": -0.42, "ann_ret": -0.1321, "bars": 724}, "calm": {"sharpe": 2.61, "ann_ret": 0.6022, "bars": 1462}, "stressed": {"sharpe": 1.55, "ann_ret": 0.5876, "bars": 1337}, "vix_lt_20": {"sharpe": 2.12, "ann_ret": 0.6065, "bars": 1950}, "vix_20_30": {"sharpe": 1.8, "ann_ret": 0.5948, "bars": 695}, "vix_ge_30": {"sharpe": 0.96, "ann_ret": 0.4537, "bars": 154}, "curve_inverted": {"sharpe": 1.03, "ann_ret": 0.3743, "bars": 613}, "curve_normal": {"sharpe": 2.24, "ann_ret": 0.6572, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00432, "1": 0.00152, "2": 0.0009, "3": 0.00239, "4": 0.00249}, "month": {"1": 0.00339, "2": 0.00258, "3": 0.00094, "4": 0.00265, "5": 0.00259, "6": 0.00089, "7": 0.00379, "8": 0.00205, "9": 0.00085, "10": 0.00071, "11": 0.00396, "12": 0.00351}}`

## Robustness
- **delay**: `{"sharpe": 1.612, "sharpe_delayed_1bar": 1.613, "retained": 1.001}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.555, "neighbour_median": 1.535, "share_positive": 1.0, "stability": 0.987}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.592, "sharpe_median": 1.609}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.918, "cagr": 0.7274, "max_dd": -0.4461}, "vol_target_0.1": {"sharpe": 2.064, "cagr": 0.2429, "max_dd": -0.1407}, "vol_target_0.15": {"sharpe": 2.077, "cagr": 0.379, "max_dd": -0.2045}, "vol_target_0.2": {"sharpe": 2.081, "cagr": 0.5257, "max_dd": -0.2643}, "dd_brake_0.1": {"sharpe": 1.974, "cagr": 0.6044, "max_dd": -0.2992}, "dd_brake_0.2": {"sharpe": 1.929, "cagr": 0.683, "max_dd": -0.3457}, "equity_ma_42": {"sharpe": 1.825, "cagr": 0.4931, "max_dd": -0.3271}, "equity_ma_128": {"sharpe": 1.806, "cagr": 0.5693, "max_dd": -0.3744}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +51.7%, Sharpe 1.612, maks. düşüş -41.2%, MC P(≤−%50) 0.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -7.8% | -19.5% |
| lira_aug_2018 | -1.1% | -9.7% |
| covid_2020 | -17.0% | -39.2% |
| agbal_mar_2021 | +0.9% | -9.7% |
| lira_dec_2021 | +42.1% | -23.8% |
| earthquake_2023 | +8.3% | -17.2% |
| imamoglu_mar_2025 | -9.7% | -14.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 1.318 · -33% / (0.1, 0.2): 4/7 · 1.296 · -34% / (0.12, 0.25): 4/7 · 1.507 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.527 · -18% / 0.15: 7/7 · 1.541 · -26% / 0.25: 7/7 · 1.602 · -30% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/7 · 1.351 · -37% / 60: 4/7 · 1.457 · -28% / 90: 3/7 · 1.428 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.379 · -38% / 0.05: 3/7 · 1.51 · -40% / 0.07: 2/7 · 1.601 · -42% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.434 · -39% / 0.06: 2/7 · 1.546 · -42% / 0.08: 3/7 · 1.602 · -39% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.699 / OOS 3.811 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.959 / OOS 3.024 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.645 / OOS 2.475 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.929 / OOS 6.166 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 3.291 / OOS 0.668 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.884 / OOS 1.521 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.661 / OOS 2.685 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.667 / OOS -0.186 — `qvm_composite|top_n=10,w_value=0.5,w_mom=0.33`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.246 / OOS 0.248 — `qvm_composite|top_n=10,w_value=0.5,w_mom=0.33`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.938 / OOS 1.891 — `qvm_composite|top_n=10,w_value=0.33,w_mom=0.2`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.472 / OOS 0.942 — `qvm_composite|top_n=10,w_value=0.33,w_mom=0.2`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.516 / OOS -0.369 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.2`

## Best variants (full sample, reference only)
- qvm_composite|top_n=5,w_value=0.5,w_mom=0.5: Sharpe 1.693
- qvm_composite|top_n=5,w_value=0.33,w_mom=0.5: Sharpe 1.606
- qvm_composite|top_n=10,w_value=0.5,w_mom=0.33: Sharpe 1.602
- qvm_composite|top_n=10,w_value=0.2,w_mom=0.5: Sharpe 1.59
- qvm_composite|top_n=10,w_value=0.33,w_mom=0.5: Sharpe 1.58
- qvm_composite|top_n=5,w_value=0.5,w_mom=0.33: Sharpe 1.58
- qvm_composite|top_n=10,w_value=0.5,w_mom=0.5: Sharpe 1.571
- qvm_composite|top_n=5,w_value=0.5,w_mom=0.2: Sharpe 1.555
- qvm_composite|top_n=10,w_value=0.33,w_mom=0.33: Sharpe 1.552
- qvm_composite|top_n=5,w_value=0.33,w_mom=0.33: Sharpe 1.542

## Current targets / signals
```json
{
 "ASELS.IS": 0.2,
 "BIMAS.IS": 0.2,
 "SAHOL.IS": 0.2,
 "THYAO.IS": 0.2,
 "TUPRS.IS": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).