# H016 — value_ep on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Basu (1977) earnings yield
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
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
| cagr | 0.657 | 0.4302 |
| vol | 0.32 | 0.2648 |
| sharpe | 1.739 | 1.484 |
| sharpe_excess_rf | 1.669 | None |
| sortino | 2.593 | 2.19 |
| max_dd | -0.3942 | -0.3222 |
| max_dd_bars | 198 | 371 |
| calmar | 1.667 | 1.335 |
| ulcer | 0.095 | 0.0877 |
| var95 | -0.0274 | -0.0241 |
| cvar95 | -0.0426 | -0.0377 |
| omega | 1.353 | 1.302 |
| tail_ratio | 1.268 | 1.086 |
| skew | 0.16 | -0.045 |
| kurtosis | 4.158 | 8.863 |
| hit_rate | 0.535 | 0.537 |
| turnover_ann | 2.2 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.793**
- Deflated Sharpe: **1.0** · PBO: **0.561** · Reality Check p: **0.0**
- PSR 1.0 · Info ratio 0.941 · Beta 1.015 · Up/Down capture 1.054/0.945
- Sharpe with 2× costs: 1.726 · Walk-forward efficiency: 0.864
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.398, 'maxdd_p05': -0.5035, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.87, '2017': 4.32, '2018': 0.42, '2019': 2.26, '2020': 2.19, '2021': 2.29, '2022': 3.65, '2023': 0.93, '2024': 1.37, '2025': 0.27, '2026': 0.06}
- In USD: CAGR 0.2761 · Sharpe 0.854 · excess-rf Sharpe 0.793 · MaxDD -0.5189

![monthly](charts/H016_value_ep_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.39, "ann_ret": 0.7722, "bars": 2075}, "bear": {"sharpe": -0.23, "ann_ret": -0.072, "bars": 712}, "calm": {"sharpe": 2.36, "ann_ret": 0.6036, "bars": 1450}, "stressed": {"sharpe": 1.34, "ann_ret": 0.5055, "bars": 1337}, "vix_lt_20": {"sharpe": 2.04, "ann_ret": 0.6064, "bars": 1948}, "vix_20_30": {"sharpe": 1.31, "ann_ret": 0.4615, "bars": 685}, "vix_ge_30": {"sharpe": 0.81, "ann_ret": 0.3488, "bars": 154}, "curve_inverted": {"sharpe": 1.24, "ann_ret": 0.4444, "bars": 613}, "curve_normal": {"sharpe": 1.91, "ann_ret": 0.5882, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00407, "1": 0.00156, "2": -0.00037, "3": 0.00283, "4": 0.00277}, "month": {"1": 0.00334, "2": 0.00155, "3": 0.00167, "4": 0.00272, "5": 0.00223, "6": 0.00291, "7": 0.0027, "8": 0.00106, "9": 0.00104, "10": -5e-05, "11": 0.00371, "12": 0.00325}}`

## Robustness
- **delay**: `{"sharpe": 1.412, "sharpe_delayed_1bar": 1.396, "retained": 0.989}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.408, "neighbour_median": 1.567, "share_positive": 1.0, "stability": 1.113}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.412, "sharpe_median": 1.415}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.739, "cagr": 0.657, "max_dd": -0.3942}, "vol_target_0.1": {"sharpe": 1.844, "cagr": 0.2137, "max_dd": -0.1613}, "vol_target_0.15": {"sharpe": 1.844, "cagr": 0.3287, "max_dd": -0.233}, "vol_target_0.2": {"sharpe": 1.842, "cagr": 0.4504, "max_dd": -0.2993}, "dd_brake_0.1": {"sharpe": 1.662, "cagr": 0.5106, "max_dd": -0.2766}, "dd_brake_0.2": {"sharpe": 1.694, "cagr": 0.6154, "max_dd": -0.3172}, "equity_ma_42": {"sharpe": 1.439, "cagr": 0.398, "max_dd": -0.3749}, "equity_ma_128": {"sharpe": 1.555, "cagr": 0.4997, "max_dd": -0.4926}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +40.5%, Sharpe 1.412, maks. düşüş -38.3%, MC P(≤−%50) 0.6%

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
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.355 · -18% / 0.15: 7/7 · 1.38 · -24% / 0.25: 7/7 · 1.376 · -29% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.292 · -29% / 60: 5/7 · 1.237 · -39% / 90: 5/7 · 1.206 · -32% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.231 · -35% / 0.05: 4/7 · 1.321 · -37% / 0.07: 3/7 · 1.419 · -39% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 1.28 · -36% / 0.06: 3/7 · 1.39 · -39% / 0.08: 4/7 · 1.415 · -36% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.782 / OOS 1.741 — `value_ep|top_n=3,freq=QE`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.662 / OOS 4.342 — `value_ep|top_n=3,freq=QE`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.403 / OOS 2.176 — `value_ep|top_n=3,freq=QE`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.514 / OOS 3.867 — `value_ep|top_n=3,freq=QE`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.712 / OOS 1.619 — `value_ep|top_n=3,freq=QE`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.634 / OOS 1.24 — `value_ep|top_n=3,freq=ME`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.526 / OOS 2.859 — `value_ep|top_n=5,freq=ME`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.699 / OOS -0.366 — `value_ep|top_n=10,freq=QE`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.239 / OOS -0.05 — `value_ep|top_n=10,freq=QE`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 2.004 / OOS 0.998 — `value_ep|top_n=5,freq=ME`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.463 / OOS 0.095 — `value_ep|top_n=5,freq=ME`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.289 / OOS -0.511 — `value_ep|top_n=10,freq=ME`

## Best variants (full sample, reference only)
- value_ep|top_n=3,freq=ME: Sharpe 1.599
- value_ep|top_n=5,freq=ME: Sharpe 1.567
- value_ep|top_n=5,freq=QE: Sharpe 1.525
- value_ep|top_n=3,freq=QE: Sharpe 1.522
- value_ep|top_n=10,freq=ME: Sharpe 1.408
- value_ep|top_n=10,freq=QE: Sharpe 1.386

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