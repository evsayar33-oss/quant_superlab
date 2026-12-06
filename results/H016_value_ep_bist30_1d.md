# H016 — value_ep on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Basu (1977) earnings yield
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `value_ep|top_n=10,freq=ME`

## Verdict reasons
- OOS MaxDD -0.5189 worse than -0.45 (local or USD)
- PBO missing or > 0.5 for multiple trials

## Walk-forward out-of-sample
![equity](charts/H016_value_ep_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.6526 | 0.4261 |
| vol | 0.32 | 0.2648 |
| sharpe | 1.731 | 1.474 |
| sharpe_excess_rf | 1.661 | None |
| sortino | 2.579 | 2.173 |
| max_dd | -0.3942 | -0.3222 |
| max_dd_bars | 200 | 371 |
| calmar | 1.655 | 1.322 |
| ulcer | 0.0951 | 0.0879 |
| var95 | -0.0274 | -0.0241 |
| cvar95 | -0.0426 | -0.0377 |
| omega | 1.351 | 1.3 |
| tail_ratio | 1.268 | 1.086 |
| skew | 0.161 | -0.044 |
| kurtosis | 4.157 | 8.854 |
| hit_rate | 0.535 | 0.537 |
| turnover_ann | 2.2 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.785**
- Deflated Sharpe: **1.0** · PBO: **0.56** · Reality Check p: **0.0**
- PSR 1.0 · Info ratio 0.942 · Beta 1.015 · Up/Down capture 1.054/0.945
- Sharpe with 2× costs: 1.717 · Walk-forward efficiency: 0.859
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.3944, 'maxdd_p05': -0.5013, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.87, '2017': 4.32, '2018': 0.42, '2019': 2.26, '2020': 2.19, '2021': 2.29, '2022': 3.65, '2023': 0.93, '2024': 1.37, '2025': 0.27, '2026': -0.03}
- In USD: CAGR 0.2726 · Sharpe 0.847 · excess-rf Sharpe 0.785 · MaxDD -0.5189

![monthly](charts/H016_value_ep_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.39, "ann_ret": 0.7723, "bars": 2075}, "bear": {"sharpe": -0.26, "ann_ret": -0.0811, "bars": 714}, "calm": {"sharpe": 2.33, "ann_ret": 0.598, "bars": 1452}, "stressed": {"sharpe": 1.34, "ann_ret": 0.5058, "bars": 1337}, "vix_lt_20": {"sharpe": 2.03, "ann_ret": 0.6043, "bars": 1949}, "vix_20_30": {"sharpe": 1.3, "ann_ret": 0.4564, "bars": 686}, "vix_ge_30": {"sharpe": 0.81, "ann_ret": 0.3489, "bars": 154}, "curve_inverted": {"sharpe": 1.24, "ann_ret": 0.4445, "bars": 613}, "curve_normal": {"sharpe": 1.9, "ann_ret": 0.5846, "bars": 2176}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00407, "1": 0.00156, "2": -0.00037, "3": 0.00279, "4": 0.00275}, "month": {"1": 0.00334, "2": 0.00155, "3": 0.00167, "4": 0.00272, "5": 0.00223, "6": 0.00291, "7": 0.0027, "8": 0.00106, "9": 0.00104, "10": -5e-05, "11": 0.00371, "12": 0.00311}}`

## Robustness
- **delay**: `{"sharpe": 1.405, "sharpe_delayed_1bar": 1.389, "retained": 0.989}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.401, "neighbour_median": 1.564, "share_positive": 1.0, "stability": 1.116}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.404, "sharpe_median": 1.407}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.731, "cagr": 0.6526, "max_dd": -0.3942}, "vol_target_0.1": {"sharpe": 1.837, "cagr": 0.2127, "max_dd": -0.1613}, "vol_target_0.15": {"sharpe": 1.837, "cagr": 0.3271, "max_dd": -0.233}, "vol_target_0.2": {"sharpe": 1.835, "cagr": 0.4481, "max_dd": -0.2993}, "dd_brake_0.1": {"sharpe": 1.657, "cagr": 0.5084, "max_dd": -0.2766}, "dd_brake_0.2": {"sharpe": 1.69, "cagr": 0.613, "max_dd": -0.3172}, "equity_ma_42": {"sharpe": 1.439, "cagr": 0.3978, "max_dd": -0.3749}, "equity_ma_128": {"sharpe": 1.555, "cagr": 0.4993, "max_dd": -0.4926}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +40.3%, Sharpe 1.405, maks. düşüş -38.3%, MC P(≤−%50) 0.6%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -13.8% | -21.1% |
| lira_aug_2018 | -4.0% | -13.2% |
| covid_2020 | -16.9% | -36.3% |
| agbal_mar_2021 | -12.3% | -13.4% |
| lira_dec_2021 | +18.1% | -20.8% |
| earthquake_2023 | +17.3% | -13.7% |
| imamoglu_mar_2025 | -10.1% | -12.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 1.122 · -29% / (0.1, 0.2): 6/7 · 1.19 · -29% / (0.12, 0.25): 6/7 · 1.3 · -25% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.348 · -18% / 0.15: 7/7 · 1.373 · -24% / 0.25: 7/7 · 1.369 · -29% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.292 · -29% / 60: 5/7 · 1.236 · -39% / 90: 5/7 · 1.206 · -32% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.223 · -35% / 0.05: 4/7 · 1.313 · -37% / 0.07: 3/7 · 1.412 · -39% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 1.273 · -36% / 0.06: 3/7 · 1.383 · -39% / 0.08: 4/7 · 1.408 · -36% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.782 / OOS 1.741 — `value_ep|top_n=3,freq=QE`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.662 / OOS 4.342 — `value_ep|top_n=3,freq=QE`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.403 / OOS 2.176 — `value_ep|top_n=3,freq=QE`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.514 / OOS 3.867 — `value_ep|top_n=3,freq=QE`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.713 / OOS 1.619 — `value_ep|top_n=3,freq=QE`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.634 / OOS 1.24 — `value_ep|top_n=3,freq=ME`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.527 / OOS 2.86 — `value_ep|top_n=5,freq=ME`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.699 / OOS -0.366 — `value_ep|top_n=10,freq=QE`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.239 / OOS -0.05 — `value_ep|top_n=10,freq=QE`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 2.004 / OOS 0.998 — `value_ep|top_n=5,freq=ME`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.463 / OOS 0.095 — `value_ep|top_n=5,freq=ME`
- 2026-07-16 00:00:00 → 2026-12-04 00:00:00: IS 1.289 / OOS -0.726 — `value_ep|top_n=10,freq=ME`

## Best variants (full sample, reference only)
- value_ep|top_n=3,freq=ME: Sharpe 1.596
- value_ep|top_n=5,freq=ME: Sharpe 1.564
- value_ep|top_n=5,freq=QE: Sharpe 1.522
- value_ep|top_n=3,freq=QE: Sharpe 1.52
- value_ep|top_n=10,freq=ME: Sharpe 1.401
- value_ep|top_n=10,freq=QE: Sharpe 1.379

## Current targets / signals
```json
{
 "AKBNK.IS": 0.1,
 "FROTO.IS": 0.1,
 "GARAN.IS": 0.1,
 "ISCTR.IS": 0.1,
 "SISE.IS": 0.1,
 "THYAO.IS": 0.1,
 "YKBNK.IS": 0.1,
 "TTKOM.IS": 0.1,
 "OYAKC.IS": 0.1,
 "PGSUS.IS": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).