# H001 — xs_momentum on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Jegadeesh & Titman (1993) Returns to Buying Winners and Selling Losers
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `xs_momentum|lookback=126,skip=0,top_n=3`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 18 trials)
- OOS MaxDD -0.5099 worse than -0.45 (local or USD)
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H001_xs_momentum_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.6743 | 0.4244 |
| vol | 0.3371 | 0.2647 |
| sharpe | 1.698 | 1.469785473458522 |
| sharpe_excess_rf | 1.632 | None |
| sortino | 2.528 | 2.167 |
| max_dd | -0.4394 | -0.3222 |
| max_dd_bars | 334 | 371 |
| calmar | 1.534 | 1.317 |
| ulcer | 0.1092 | 0.0891 |
| var95 | -0.0306 | -0.0241 |
| cvar95 | -0.0455 | -0.0377 |
| omega | 1.344 | 1.299 |
| tail_ratio | 1.204 | 1.085 |
| skew | 0.273 | -0.045 |
| kurtosis | 5.635 | 8.843 |
| hit_rate | 0.536 | 0.537 |
| turnover_ann | 7.44 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.8121116368233503**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 1.0 · Info ratio 0.889 · Beta 1.007 · Up/Down capture 1.075/0.956
- Sharpe with 2× costs: 1.6543201710461408 · Walk-forward efficiency: 0.857
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.3961, 'maxdd_p05': -0.5572, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.48, '2017': 3.51, '2018': 0.21, '2019': 2.52, '2020': 2.13, '2021': 1.46, '2022': 4.32, '2023': 0.82, '2024': 1.89, '2025': 0.78, '2026': 0.35}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR 0.2895 · Sharpe 0.872 · excess-rf Sharpe 0.812 · MaxDD -0.5099

![monthly](charts/H001_xs_momentum_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.42, "ann_ret": 0.8149, "bars": 2075}, "bear": {"sharpe": -0.37, "ann_ret": -0.1225, "bars": 724}, "calm": {"sharpe": 2.05, "ann_ret": 0.54, "bars": 1462}, "stressed": {"sharpe": 1.51, "ann_ret": 0.608, "bars": 1337}, "vix_lt_20": {"sharpe": 1.99, "ann_ret": 0.644, "bars": 1950}, "vix_20_30": {"sharpe": 1.2, "ann_ret": 0.4076, "bars": 695}, "vix_ge_30": {"sharpe": 0.88, "ann_ret": 0.4109, "bars": 154}, "curve_inverted": {"sharpe": 1.08, "ann_ret": 0.4126, "bars": 613}, "curve_normal": {"sharpe": 1.91, "ann_ret": 0.6173, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00409, "1": 0.00147, "2": 0.00091, "3": 0.00231, "4": 0.0024}, "month": {"1": 0.00312, "2": 0.00159, "3": 0.00072, "4": 0.00364, "5": 0.00409, "6": 0.00116, "7": 0.00343, "8": 0.00091, "9": 0.00071, "10": -0.0006, "11": 0.00455, "12": 0.0036}}`

## Robustness
- **delay**: `{"sharpe": 1.547, "sharpe_delayed_1bar": 1.592, "retained": 1.029}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.52, "neighbour_median": 1.436, "share_positive": 1.0, "stability": 0.945}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.486, "sharpe_median": 1.529}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.698, "cagr": 0.6743, "max_dd": -0.4394}, "vol_target_0.1": {"sharpe": 1.805, "cagr": 0.2115, "max_dd": -0.1282}, "vol_target_0.15": {"sharpe": 1.81, "cagr": 0.3237, "max_dd": -0.1869}, "vol_target_0.2": {"sharpe": 1.809, "cagr": 0.4422, "max_dd": -0.2422}, "dd_brake_0.1": {"sharpe": 1.677, "cagr": 0.5351, "max_dd": -0.301}, "dd_brake_0.2": {"sharpe": 1.699, "cagr": 0.6302, "max_dd": -0.3351}, "equity_ma_42": {"sharpe": 1.711, "cagr": 0.4974, "max_dd": -0.2991}, "equity_ma_128": {"sharpe": 1.436, "cagr": 0.4611, "max_dd": -0.3831}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +58.2%, Sharpe 1.547, maks. düşüş -49.5%, MC P(≤−%50) 1.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -11.2% | -22.4% |
| lira_aug_2018 | -8.9% | -19.0% |
| covid_2020 | -5.7% | -23.2% |
| agbal_mar_2021 | +3.1% | -9.4% |
| lira_dec_2021 | +22.9% | -26.2% |
| earthquake_2023 | -0.8% | -22.3% |
| imamoglu_mar_2025 | -8.6% | -13.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 1.428 · -34% / (0.1, 0.2): 5/7 · 1.387 · -35% / (0.12, 0.25): 5/7 · 1.385 · -35% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.539 · -15% / 0.15: 7/7 · 1.541 · -22% / 0.25: 7/7 · 1.548 · -34% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 1.315 · -46% / 60: 3/7 · 1.344 · -50% / 90: 4/7 · 1.38 · -36% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.344 · -39% / 0.05: 3/7 · 1.443 · -46% / 0.07: 2/7 · 1.519 · -46% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.387 · -49% / 0.06: 3/7 · 1.495 · -46% / 0.08: 3/7 · 1.543 · -44% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.83 / OOS 1.933 — `xs_momentum|lookback=126,skip=21,top_n=3`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.999 / OOS 1.994 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.593 / OOS 2.501 — `xs_momentum|lookback=189,skip=0,top_n=5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.977 / OOS 5.688 — `xs_momentum|lookback=189,skip=0,top_n=5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 3.302 / OOS 0.729 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.751 / OOS 1.043 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.518 / OOS 3.677 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.558 / OOS 0.002 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.21 / OOS 0.675 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.977 / OOS 1.238 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.353 / OOS 0.639 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.751 / OOS -0.385 — `xs_momentum|lookback=126,skip=0,top_n=3`

## Best variants (full sample, reference only)
- xs_momentum|lookback=189,skip=0,top_n=5: Sharpe 1.64
- xs_momentum|lookback=126,skip=0,top_n=5: Sharpe 1.557
- xs_momentum|lookback=189,skip=21,top_n=5: Sharpe 1.554
- xs_momentum|lookback=252,skip=0,top_n=5: Sharpe 1.553
- xs_momentum|lookback=252,skip=21,top_n=5: Sharpe 1.55
- xs_momentum|lookback=126,skip=21,top_n=10: Sharpe 1.529
- xs_momentum|lookback=126,skip=21,top_n=5: Sharpe 1.526
- xs_momentum|lookback=189,skip=21,top_n=10: Sharpe 1.522
- xs_momentum|lookback=126,skip=0,top_n=3: Sharpe 1.52
- xs_momentum|lookback=189,skip=0,top_n=10: Sharpe 1.505

## Current targets / signals
```json
{
 "THYAO.IS": 0.3333,
 "TUPRS.IS": 0.3333,
 "ALARK.IS": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).