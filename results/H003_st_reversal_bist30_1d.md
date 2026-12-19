# H003 — st_reversal on bist30 [1d]  ❌ REJECT

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=5,top_n=5`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.041096679474208364 < 0.5
- OOS MaxDD -0.6959 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H003_st_reversal_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.2236 | 0.4244 |
| vol | 0.3236 | 0.2647 |
| sharpe | 0.785 | 1.469785473458522 |
| sharpe_excess_rf | 0.716 | None |
| sortino | 1.055 | 2.167 |
| max_dd | -0.4699 | -0.3222 |
| max_dd_bars | 823 | 371 |
| calmar | 0.476 | 1.317 |
| ulcer | 0.1764 | 0.0891 |
| var95 | -0.0294 | -0.0241 |
| cvar95 | -0.0443 | -0.0377 |
| omega | 1.146 | 1.299 |
| tail_ratio | 1.119 | 1.085 |
| skew | 0.18 | -0.045 |
| kurtosis | 6.838 | 8.843 |
| hit_rate | 0.508 | 0.537 |
| turnover_ann | 66.61 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.041096679474208364**
- Deflated Sharpe: **0.9866405558173696** · PBO: **0.7096247960848288** · Reality Check p: **1.0**
- PSR 0.995 · Info ratio -0.802 · Beta 1.046 · Up/Down capture 1.007/1.11
- Sharpe with 2× costs: 0.3722480759168552 · Walk-forward efficiency: 0.793
- Bootstrap: {'p_sharpe_pos': 0.993, 'cagr_p05': 0.0395, 'maxdd_p05': -0.75, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.17, '2017': 2.21, '2018': -0.61, '2019': 1.77, '2020': 1.06, '2021': 0.82, '2022': 3.17, '2023': 0.78, '2024': 0.38, '2025': -0.53, '2026': -0.31}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.0576 · Sharpe 0.02 · excess-rf Sharpe -0.041 · MaxDD -0.6959

![monthly](charts/H003_st_reversal_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.64, "ann_ret": 0.5145, "bars": 2075}, "bear": {"sharpe": -1.42, "ann_ret": -0.4919, "bars": 724}, "calm": {"sharpe": 1.1, "ann_ret": 0.2709, "bars": 1462}, "stressed": {"sharpe": 0.6, "ann_ret": 0.2358, "bars": 1337}, "vix_lt_20": {"sharpe": 1.03, "ann_ret": 0.3161, "bars": 1950}, "vix_20_30": {"sharpe": 0.28, "ann_ret": 0.092, "bars": 695}, "vix_ge_30": {"sharpe": 0.41, "ann_ret": 0.2013, "bars": 154}, "curve_inverted": {"sharpe": 0.71, "ann_ret": 0.2744, "bars": 613}, "curve_normal": {"sharpe": 0.82, "ann_ret": 0.2485, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00034, "1": 0.00124, "2": -9e-05, "3": 0.0025, "4": 0.00166}, "month": {"1": 0.00326, "2": 0.00071, "3": -0.00059, "4": 0.00143, "5": -4e-05, "6": 0.00037, "7": 0.00102, "8": 0.00111, "9": -0.00039, "10": -0.00135, "11": 0.00328, "12": 0.00296}}`

## Robustness
- **delay**: `{"sharpe": 0.675, "sharpe_delayed_1bar": 0.797, "retained": 1.18}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.674, "neighbour_median": 0.698, "share_positive": 1.0, "stability": 1.036}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.685, "sharpe_median": 0.718}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.785, "cagr": 0.2236, "max_dd": -0.4699}, "vol_target_0.1": {"sharpe": 0.731, "cagr": 0.0769, "max_dd": -0.1776}, "vol_target_0.15": {"sharpe": 0.751, "cagr": 0.1141, "max_dd": -0.2555}, "vol_target_0.2": {"sharpe": 0.759, "cagr": 0.1495, "max_dd": -0.327}, "dd_brake_0.1": {"sharpe": 0.79, "cagr": 0.1713, "max_dd": -0.3465}, "dd_brake_0.2": {"sharpe": 0.721, "cagr": 0.1745, "max_dd": -0.474}, "equity_ma_42": {"sharpe": 0.918, "cagr": 0.19, "max_dd": -0.3635}, "equity_ma_128": {"sharpe": 0.662, "cagr": 0.1405, "max_dd": -0.4386}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +16.9%, Sharpe 0.675, maks. düşüş -46.7%, MC P(≤−%50) 4.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -15.9% | -25.3% |
| lira_aug_2018 | -3.8% | -13.7% |
| covid_2020 | -14.4% | -42.7% |
| agbal_mar_2021 | -6.8% | -13.7% |
| lira_dec_2021 | +8.7% | -18.5% |
| earthquake_2023 | +10.9% | -13.3% |
| imamoglu_mar_2025 | -19.1% | -20.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 7/7 · 0.336 · -34% / (0.1, 0.2): 7/7 · 0.36 · -33% / (0.12, 0.25): 7/7 · 0.456 · -36% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 0.64 · -19% / 0.15: 7/7 · 0.639 · -28% / 0.25: 7/7 · 0.616 · -39% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 7/7 · 0.327 · -42% / 60: 6/7 · 0.418 · -44% / 90: 6/7 · 0.503 · -44% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/7 · 0.374 · -55% / 0.05: 4/7 · 0.556 · -55% / 0.07: 3/7 · 0.598 · -54% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 0.538 · -51% / 0.06: 3/7 · 0.622 · -49% / 0.08: 5/7 · 0.677 · -46% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 0.537 / OOS 1.255 — `st_reversal|lookback=10,top_n=3`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 0.705 / OOS 2.002 — `st_reversal|lookback=10,top_n=5`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.148 / OOS 2.564 — `st_reversal|lookback=10,top_n=5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 1.541 / OOS 3.186 — `st_reversal|lookback=10,top_n=5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 1.811 / OOS 1.38 — `st_reversal|lookback=21,top_n=5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 1.861 / OOS 0.911 — `st_reversal|lookback=21,top_n=5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 1.738 / OOS 0.561 — `st_reversal|lookback=21,top_n=5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 1.773 / OOS -0.088 — `st_reversal|lookback=21,top_n=5`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.447 / OOS -0.969 — `st_reversal|lookback=21,top_n=5`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 0.95 / OOS 0.442 — `st_reversal|lookback=21,top_n=5`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 0.463 / OOS 0.114 — `st_reversal|lookback=21,top_n=5`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 0.414 / OOS -1.182 — `st_reversal|lookback=5,top_n=5`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=5: Sharpe 0.72
- st_reversal|lookback=5,top_n=3: Sharpe 0.698
- st_reversal|lookback=10,top_n=5: Sharpe 0.679
- st_reversal|lookback=5,top_n=5: Sharpe 0.674
- st_reversal|lookback=10,top_n=3: Sharpe 0.52
- st_reversal|lookback=21,top_n=3: Sharpe 0.518

## Current targets / signals
```json
{
 "ARCLK.IS": 0.2,
 "GUBRF.IS": 0.2,
 "ISCTR.IS": 0.2,
 "YKBNK.IS": 0.2,
 "TAVHL.IS": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).