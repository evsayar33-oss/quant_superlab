# H015 — qvm_composite on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Asness, Moskowitz & Pedersen (2013) Value and Momentum Everywhere; AQR QMJ
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `qvm_composite|top_n=5,w_value=0.2,w_mom=0.33`

## Verdict reasons
- OOS MaxDD -0.5277 worse than -0.45 (local or USD)

## Walk-forward out-of-sample
![equity](charts/H015_qvm_composite_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.7248 | 0.4261 |
| vol | 0.3123 | 0.2648 |
| sharpe | 1.903 | 1.474 |
| sharpe_excess_rf | 1.832 | None |
| sortino | 2.806 | 2.173 |
| max_dd | -0.4461 | -0.3222 |
| max_dd_bars | 359 | 371 |
| calmar | 1.625 | 1.322 |
| ulcer | 0.103 | 0.0879 |
| var95 | -0.0277 | -0.0241 |
| cvar95 | -0.0429 | -0.0377 |
| omega | 1.4 | 1.3 |
| tail_ratio | 1.185 | 1.086 |
| skew | 0.115 | -0.044 |
| kurtosis | 6.877 | 8.854 |
| hit_rate | 0.56 | 0.537 |
| turnover_ann | 4.06 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.921**
- Deflated Sharpe: **1.0** · PBO: **0.221** · Reality Check p: **0.0**
- PSR 1.0 · Info ratio 1.25 · Beta 1.005 · Up/Down capture 1.057/0.917
- Sharpe with 2× costs: 1.878 · Walk-forward efficiency: 0.941
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.4343, 'maxdd_p05': -0.55, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.69, '2017': 4.87, '2018': -0.05, '2019': 3.07, '2020': 2.62, '2021': 2.47, '2022': 4.5, '2023': 0.91, '2024': 1.27, '2025': 0.85, '2026': 0.4}
- In USD: CAGR 0.3283 · Sharpe 0.985 · excess-rf Sharpe 0.921 · MaxDD -0.5277

![monthly](charts/H015_qvm_composite_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.79, "ann_ret": 0.8602, "bars": 2075}, "bear": {"sharpe": -0.56, "ann_ret": -0.1782, "bars": 714}, "calm": {"sharpe": 2.65, "ann_ret": 0.6163, "bars": 1452}, "stressed": {"sharpe": 1.5, "ann_ret": 0.5705, "bars": 1337}, "vix_lt_20": {"sharpe": 2.1, "ann_ret": 0.6046, "bars": 1949}, "vix_20_30": {"sharpe": 1.8, "ann_ret": 0.5991, "bars": 686}, "vix_ge_30": {"sharpe": 0.93, "ann_ret": 0.444, "bars": 154}, "curve_inverted": {"sharpe": 1.02, "ann_ret": 0.3726, "bars": 613}, "curve_normal": {"sharpe": 2.22, "ann_ret": 0.6568, "bars": 2176}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00432, "1": 0.00146, "2": 0.00095, "3": 0.00238, "4": 0.00249}, "month": {"1": 0.00339, "2": 0.00258, "3": 0.00094, "4": 0.00265, "5": 0.00259, "6": 0.00089, "7": 0.00385, "8": 0.00235, "9": 0.00077, "10": 0.00052, "11": 0.00391, "12": 0.00349}}`

## Robustness
- **delay**: `{"sharpe": 1.549, "sharpe_delayed_1bar": 1.562, "retained": 1.008}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.495, "neighbour_median": 1.513, "share_positive": 1.0, "stability": 1.012}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.542, "sharpe_median": 1.55}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.903, "cagr": 0.7248, "max_dd": -0.4461}, "vol_target_0.1": {"sharpe": 2.067, "cagr": 0.244, "max_dd": -0.1407}, "vol_target_0.15": {"sharpe": 2.08, "cagr": 0.3808, "max_dd": -0.2045}, "vol_target_0.2": {"sharpe": 2.084, "cagr": 0.5283, "max_dd": -0.2643}, "dd_brake_0.1": {"sharpe": 1.968, "cagr": 0.6093, "max_dd": -0.2992}, "dd_brake_0.2": {"sharpe": 1.923, "cagr": 0.6843, "max_dd": -0.3457}, "equity_ma_42": {"sharpe": 1.862, "cagr": 0.5109, "max_dd": -0.3281}, "equity_ma_128": {"sharpe": 1.798, "cagr": 0.5718, "max_dd": -0.3744}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +49.4%, Sharpe 1.549, maks. düşüş -35.4%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -9.4% | -20.6% |
| lira_aug_2018 | -4.4% | -12.9% |
| covid_2020 | -14.0% | -32.9% |
| agbal_mar_2021 | +0.9% | -9.7% |
| lira_dec_2021 | +41.7% | -23.8% |
| earthquake_2023 | +9.8% | -16.6% |
| imamoglu_mar_2025 | -9.7% | -14.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 1.345 · -33% / (0.1, 0.2): 6/7 · 1.369 · -31% / (0.12, 0.25): 6/7 · 1.375 · -39% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.437 · -20% / 0.15: 7/7 · 1.457 · -29% / 0.25: 7/7 · 1.56 · -33% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 1.294 · -34% / 60: 4/7 · 1.361 · -31% / 90: 4/7 · 1.45 · -26% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.306 · -37% / 0.05: 3/7 · 1.481 · -34% / 0.07: 3/7 · 1.556 · -33% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.378 · -35% / 0.06: 2/7 · 1.486 · -36% / 0.08: 3/7 · 1.541 · -33% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.699 / OOS 3.811 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.959 / OOS 3.024 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.645 / OOS 2.475 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.929 / OOS 6.166 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 3.291 / OOS 0.668 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.884 / OOS 1.521 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.661 / OOS 2.685 — `qvm_composite|top_n=5,w_value=0.5,w_mom=0.5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.667 / OOS -0.22 — `qvm_composite|top_n=10,w_value=0.5,w_mom=0.33`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.242 / OOS 0.248 — `qvm_composite|top_n=10,w_value=0.5,w_mom=0.33`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.938 / OOS 2.009 — `qvm_composite|top_n=10,w_value=0.2,w_mom=0.2`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.472 / OOS 0.942 — `qvm_composite|top_n=10,w_value=0.33,w_mom=0.2`
- 2026-07-16 00:00:00 → 2026-12-04 00:00:00: IS 1.48 / OOS -0.661 — `qvm_composite|top_n=5,w_value=0.2,w_mom=0.33`

## Best variants (full sample, reference only)
- qvm_composite|top_n=5,w_value=0.5,w_mom=0.5: Sharpe 1.696
- qvm_composite|top_n=5,w_value=0.33,w_mom=0.5: Sharpe 1.605
- qvm_composite|top_n=10,w_value=0.5,w_mom=0.33: Sharpe 1.602
- qvm_composite|top_n=10,w_value=0.2,w_mom=0.5: Sharpe 1.592
- qvm_composite|top_n=5,w_value=0.5,w_mom=0.33: Sharpe 1.592
- qvm_composite|top_n=10,w_value=0.33,w_mom=0.5: Sharpe 1.582
- qvm_composite|top_n=10,w_value=0.5,w_mom=0.5: Sharpe 1.575
- qvm_composite|top_n=10,w_value=0.33,w_mom=0.33: Sharpe 1.553
- qvm_composite|top_n=5,w_value=0.33,w_mom=0.33: Sharpe 1.536
- qvm_composite|top_n=10,w_value=0.5,w_mom=0.2: Sharpe 1.535

## Current targets / signals
```json
{
 "ASELS.IS": 0.2,
 "BIMAS.IS": 0.2,
 "THYAO.IS": 0.2,
 "TUPRS.IS": 0.2,
 "MGROS.IS": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).