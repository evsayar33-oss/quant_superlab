# H003 — st_reversal on bist30 [1d]  ❌ REJECT

- Kind: strategy · Source: Lehmann (1990) Fads, Martingales and Market Efficiency; Jegadeesh (1990)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `st_reversal|lookback=5,top_n=5`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.032 < 0.5
- OOS MaxDD -0.69 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H003_st_reversal_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.2274 | 0.4302 |
| vol | 0.3238 | 0.2648 |
| sharpe | 0.795 | 1.484 |
| sharpe_excess_rf | 0.726 | None |
| sortino | 1.07 | 2.19 |
| max_dd | -0.4699 | -0.3222 |
| max_dd_bars | 811 | 371 |
| calmar | 0.484 | 1.335 |
| ulcer | 0.1747 | 0.0877 |
| var95 | -0.0294 | -0.0241 |
| cvar95 | -0.0443 | -0.0377 |
| omega | 1.148 | 1.302 |
| tail_ratio | 1.122 | 1.086 |
| skew | 0.18 | -0.045 |
| kurtosis | 6.849 | 8.863 |
| hit_rate | 0.508 | 0.537 |
| turnover_ann | 66.56 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.032**
- Deflated Sharpe: **0.988** · PBO: **0.633** · Reality Check p: **1.0**
- PSR 0.996 · Info ratio -0.806 · Beta 1.046 · Up/Down capture 1.006/1.11
- Sharpe with 2× costs: 0.382 · Walk-forward efficiency: 0.802
- Bootstrap: {'p_sharpe_pos': 0.993, 'cagr_p05': 0.0329, 'maxdd_p05': -0.7533, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.17, '2017': 2.21, '2018': -0.61, '2019': 1.77, '2020': 1.06, '2021': 0.82, '2022': 3.17, '2023': 0.78, '2024': 0.38, '2025': -0.53, '2026': -0.24}
- In USD: CAGR -0.0547 · Sharpe 0.029 · excess-rf Sharpe -0.032 · MaxDD -0.69

![monthly](charts/H003_st_reversal_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.64, "ann_ret": 0.5144, "bars": 2075}, "bear": {"sharpe": -1.41, "ann_ret": -0.4919, "bars": 712}, "calm": {"sharpe": 1.13, "ann_ret": 0.278, "bars": 1450}, "stressed": {"sharpe": 0.6, "ann_ret": 0.2349, "bars": 1337}, "vix_lt_20": {"sharpe": 1.04, "ann_ret": 0.3166, "bars": 1948}, "vix_20_30": {"sharpe": 0.31, "ann_ret": 0.1013, "bars": 685}, "vix_ge_30": {"sharpe": 0.41, "ann_ret": 0.2012, "bars": 154}, "curve_inverted": {"sharpe": 0.71, "ann_ret": 0.2743, "bars": 613}, "curve_normal": {"sharpe": 0.83, "ann_ret": 0.2525, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.0003, "1": 0.00123, "2": -7e-05, "3": 0.00249, "4": 0.00169}, "month": {"1": 0.00326, "2": 0.00071, "3": -0.00059, "4": 0.00143, "5": -4e-05, "6": 0.00037, "7": 0.00102, "8": 0.00111, "9": -0.00039, "10": -0.00135, "11": 0.00328, "12": 0.00321}}`

## Robustness
- **delay**: `{"sharpe": 0.68, "sharpe_delayed_1bar": 0.803, "retained": 1.181}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.679, "neighbour_median": 0.703, "share_positive": 1.0, "stability": 1.035}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.696, "sharpe_median": 0.717}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.795, "cagr": 0.2274, "max_dd": -0.4699}, "vol_target_0.1": {"sharpe": 0.737, "cagr": 0.0777, "max_dd": -0.1776}, "vol_target_0.15": {"sharpe": 0.757, "cagr": 0.1154, "max_dd": -0.2556}, "vol_target_0.2": {"sharpe": 0.765, "cagr": 0.1512, "max_dd": -0.327}, "dd_brake_0.1": {"sharpe": 0.796, "cagr": 0.1734, "max_dd": -0.3465}, "dd_brake_0.2": {"sharpe": 0.727, "cagr": 0.1765, "max_dd": -0.474}, "equity_ma_42": {"sharpe": 0.92, "cagr": 0.1908, "max_dd": -0.3635}, "equity_ma_128": {"sharpe": 0.664, "cagr": 0.1412, "max_dd": -0.4386}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +17.1%, Sharpe 0.68, maks. düşüş -46.7%, MC P(≤−%50) 4.3%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -15.9% | -25.3% |
| lira_aug_2018 | -3.8% | -13.7% |
| covid_2020 | -14.4% | -41.4% |
| agbal_mar_2021 | -6.8% | -11.1% |
| lira_dec_2021 | +8.7% | -18.5% |
| earthquake_2023 | +10.9% | -13.3% |
| imamoglu_mar_2025 | -19.1% | -19.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 7/7 · 0.335 · -35% / (0.1, 0.2): 7/7 · 0.359 · -33% / (0.12, 0.25): 7/7 · 0.455 · -36% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 0.645 · -19% / 0.15: 7/7 · 0.644 · -28% / 0.25: 7/7 · 0.621 · -39% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 7/7 · 0.328 · -42% / 60: 6/7 · 0.414 · -44% / 90: 6/7 · 0.496 · -44% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 5/7 · 0.378 · -55% / 0.05: 4/7 · 0.562 · -55% / 0.07: 3/7 · 0.603 · -54% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 0.543 · -51% / 0.06: 3/7 · 0.627 · -49% / 0.08: 5/7 · 0.683 · -46% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 0.537 / OOS 1.255 — `st_reversal|lookback=10,top_n=3`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 0.705 / OOS 2.002 — `st_reversal|lookback=10,top_n=5`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.148 / OOS 2.564 — `st_reversal|lookback=10,top_n=5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 1.541 / OOS 3.185 — `st_reversal|lookback=10,top_n=5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 1.811 / OOS 1.38 — `st_reversal|lookback=21,top_n=5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 1.86 / OOS 0.911 — `st_reversal|lookback=21,top_n=5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 1.738 / OOS 0.561 — `st_reversal|lookback=21,top_n=5`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 1.773 / OOS -0.088 — `st_reversal|lookback=21,top_n=5`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.447 / OOS -0.969 — `st_reversal|lookback=21,top_n=5`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 0.95 / OOS 0.442 — `st_reversal|lookback=21,top_n=5`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 0.463 / OOS 0.114 — `st_reversal|lookback=21,top_n=5`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 0.414 / OOS -1.123 — `st_reversal|lookback=5,top_n=5`

## Best variants (full sample, reference only)
- st_reversal|lookback=21,top_n=5: Sharpe 0.734
- st_reversal|lookback=5,top_n=3: Sharpe 0.703
- st_reversal|lookback=10,top_n=5: Sharpe 0.684
- st_reversal|lookback=5,top_n=5: Sharpe 0.679
- st_reversal|lookback=21,top_n=3: Sharpe 0.536
- st_reversal|lookback=10,top_n=3: Sharpe 0.528

## Current targets / signals
```json
{
 "AKBNK.IS": 0.2,
 "EKGYO.IS": 0.2,
 "ISCTR.IS": 0.2,
 "YKBNK.IS": 0.2,
 "PGSUS.IS": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).