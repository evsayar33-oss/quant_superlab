# H001 — xs_momentum on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Jegadeesh & Titman (1993) Returns to Buying Winners and Selling Losers
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `xs_momentum|lookback=126,skip=0,top_n=3`

## Verdict reasons
- OOS MaxDD -0.5099 worse than -0.45 (local or USD)
- PBO missing or > 0.5 for multiple trials

## Walk-forward out-of-sample
![equity](charts/H001_xs_momentum_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.6812 | 0.4302 |
| vol | 0.3374 | 0.2648 |
| sharpe | 1.709 | 1.484 |
| sharpe_excess_rf | 1.643 | None |
| sortino | 2.548 | 2.19 |
| max_dd | -0.4394 | -0.3222 |
| max_dd_bars | 334 | 371 |
| calmar | 1.55 | 1.335 |
| ulcer | 0.1085 | 0.0877 |
| var95 | -0.0306 | -0.0241 |
| cvar95 | -0.0454 | -0.0377 |
| omega | 1.347 | 1.302 |
| tail_ratio | 1.204 | 1.086 |
| skew | 0.274 | -0.045 |
| kurtosis | 5.634 | 8.863 |
| hit_rate | 0.537 | 0.537 |
| turnover_ann | 7.47 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.823**
- Deflated Sharpe: **1.0** · PBO: **0.518** · Reality Check p: **0.014**
- PSR 1.0 · Info ratio 0.89 · Beta 1.008 · Up/Down capture 1.076/0.958
- Sharpe with 2× costs: 1.665 · Walk-forward efficiency: 0.863
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.391, 'maxdd_p05': -0.5589, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.48, '2017': 3.51, '2018': 0.21, '2019': 2.52, '2020': 2.13, '2021': 1.46, '2022': 4.32, '2023': 0.82, '2024': 1.89, '2025': 0.78, '2026': 0.45}
- In USD: CAGR 0.2948 · Sharpe 0.883 · excess-rf Sharpe 0.823 · MaxDD -0.5099

![monthly](charts/H001_xs_momentum_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.42, "ann_ret": 0.8147, "bars": 2075}, "bear": {"sharpe": -0.35, "ann_ret": -0.1171, "bars": 712}, "calm": {"sharpe": 2.09, "ann_ret": 0.5496, "bars": 1450}, "stressed": {"sharpe": 1.51, "ann_ret": 0.606, "bars": 1337}, "vix_lt_20": {"sharpe": 2.0, "ann_ret": 0.6462, "bars": 1948}, "vix_20_30": {"sharpe": 1.22, "ann_ret": 0.4164, "bars": 685}, "vix_ge_30": {"sharpe": 0.88, "ann_ret": 0.4108, "bars": 154}, "curve_inverted": {"sharpe": 1.08, "ann_ret": 0.4125, "bars": 613}, "curve_normal": {"sharpe": 1.93, "ann_ret": 0.623, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00413, "1": 0.00149, "2": 0.0009, "3": 0.00236, "4": 0.00237}, "month": {"1": 0.00312, "2": 0.00159, "3": 0.00072, "4": 0.00364, "5": 0.00409, "6": 0.00116, "7": 0.00343, "8": 0.00091, "9": 0.00071, "10": -0.0006, "11": 0.00455, "12": 0.00388}}`

## Robustness
- **delay**: `{"sharpe": 1.555, "sharpe_delayed_1bar": 1.6, "retained": 1.029}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.528, "neighbour_median": 1.443, "share_positive": 1.0, "stability": 0.944}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.491, "sharpe_median": 1.543}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.709, "cagr": 0.6812, "max_dd": -0.4394}, "vol_target_0.1": {"sharpe": 1.815, "cagr": 0.2131, "max_dd": -0.1282}, "vol_target_0.15": {"sharpe": 1.82, "cagr": 0.3263, "max_dd": -0.1869}, "vol_target_0.2": {"sharpe": 1.819, "cagr": 0.4458, "max_dd": -0.2422}, "dd_brake_0.1": {"sharpe": 1.685, "cagr": 0.5393, "max_dd": -0.301}, "dd_brake_0.2": {"sharpe": 1.712, "cagr": 0.6377, "max_dd": -0.3351}, "equity_ma_42": {"sharpe": 1.715, "cagr": 0.4999, "max_dd": -0.2991}, "equity_ma_128": {"sharpe": 1.439, "cagr": 0.4634, "max_dd": -0.3831}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +58.6%, Sharpe 1.555, maks. düşüş -49.5%, MC P(≤−%50) 1.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -11.2% | -22.4% |
| lira_aug_2018 | -8.9% | -19.0% |
| covid_2020 | -5.7% | -23.2% |
| agbal_mar_2021 | +3.1% | -9.4% |
| lira_dec_2021 | +22.9% | -26.2% |
| earthquake_2023 | -0.8% | -18.5% |
| imamoglu_mar_2025 | -8.6% | -13.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 1.43 · -34% / (0.1, 0.2): 5/7 · 1.389 · -35% / (0.12, 0.25): 5/7 · 1.387 · -35% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.546 · -15% / 0.15: 7/7 · 1.548 · -22% / 0.25: 7/7 · 1.556 · -34% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 1.328 · -46% / 60: 3/7 · 1.346 · -50% / 90: 4/7 · 1.382 · -36% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.353 · -39% / 0.05: 3/7 · 1.452 · -46% / 0.07: 2/7 · 1.527 · -46% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.395 · -49% / 0.06: 3/7 · 1.504 · -46% / 0.08: 3/7 · 1.551 · -44% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.83 / OOS 1.933 — `xs_momentum|lookback=126,skip=21,top_n=3`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.999 / OOS 1.993 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.593 / OOS 2.501 — `xs_momentum|lookback=189,skip=0,top_n=5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.977 / OOS 5.687 — `xs_momentum|lookback=189,skip=0,top_n=5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 3.301 / OOS 0.729 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.751 / OOS 1.043 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.517 / OOS 3.676 — `xs_momentum|lookback=252,skip=21,top_n=5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.558 / OOS 0.002 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.209 / OOS 0.675 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.977 / OOS 1.238 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.353 / OOS 0.638 — `xs_momentum|lookback=189,skip=0,top_n=10`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.751 / OOS -0.263 — `xs_momentum|lookback=126,skip=0,top_n=3`

## Best variants (full sample, reference only)
- xs_momentum|lookback=189,skip=0,top_n=5: Sharpe 1.644
- xs_momentum|lookback=126,skip=0,top_n=5: Sharpe 1.562
- xs_momentum|lookback=189,skip=21,top_n=5: Sharpe 1.56
- xs_momentum|lookback=252,skip=0,top_n=5: Sharpe 1.556
- xs_momentum|lookback=252,skip=21,top_n=5: Sharpe 1.554
- xs_momentum|lookback=126,skip=21,top_n=10: Sharpe 1.538
- xs_momentum|lookback=126,skip=21,top_n=5: Sharpe 1.537
- xs_momentum|lookback=189,skip=21,top_n=10: Sharpe 1.53
- xs_momentum|lookback=126,skip=0,top_n=3: Sharpe 1.528
- xs_momentum|lookback=189,skip=0,top_n=10: Sharpe 1.51

## Current targets / signals
```json
{
 "GARAN.IS": 0.3333,
 "TUPRS.IS": 0.3333,
 "TAVHL.IS": 0.3333
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).