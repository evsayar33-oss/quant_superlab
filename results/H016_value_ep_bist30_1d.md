# H016 — value_ep on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Basu (1977) earnings yield
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `value_ep|top_n=10,freq=ME`

## Verdict reasons
- OOS MaxDD -0.5189 worse than -0.45 (local or USD)

## Walk-forward out-of-sample
![equity](charts/H016_value_ep_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.6486 | 0.4244 |
| vol | 0.3181 | 0.2647 |
| sharpe | 1.732 | 1.469785473458522 |
| sharpe_excess_rf | 1.661 | None |
| sortino | 2.578 | 2.167 |
| max_dd | -0.3942 | -0.3222 |
| max_dd_bars | 210 | 371 |
| calmar | 1.645 | 1.317 |
| ulcer | 0.0961 | 0.0891 |
| var95 | -0.0272 | -0.0241 |
| cvar95 | -0.0424 | -0.0377 |
| omega | 1.351 | 1.299 |
| tail_ratio | 1.276 | 1.085 |
| skew | 0.159 | -0.045 |
| kurtosis | 4.192 | 8.843 |
| hit_rate | 0.533 | 0.537 |
| turnover_ann | 2.05 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.7809536973565246**
- Deflated Sharpe: **0.9999999308795374** · PBO: **0.36976617727025557** · Reality Check p: **0.001996007984031936**
- PSR 1.0 · Info ratio 0.941 · Beta 1.011 · Up/Down capture 1.052/0.943
- Sharpe with 2× costs: 1.7190686706692395 · Walk-forward efficiency: 0.861
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.4082, 'maxdd_p05': -0.4998, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.87, '2017': 4.32, '2018': 0.42, '2019': 2.26, '2020': 2.19, '2021': 2.29, '2022': 3.65, '2023': 0.93, '2024': 1.37, '2025': 0.17, '2026': 0.01}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR 0.2698 · Sharpe 0.843 · excess-rf Sharpe 0.781 · MaxDD -0.5189

![monthly](charts/H016_value_ep_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.4, "ann_ret": 0.77, "bars": 2075}, "bear": {"sharpe": -0.25, "ann_ret": -0.0773, "bars": 724}, "calm": {"sharpe": 2.34, "ann_ret": 0.5977, "bars": 1462}, "stressed": {"sharpe": 1.33, "ann_ret": 0.4997, "bars": 1337}, "vix_lt_20": {"sharpe": 2.03, "ann_ret": 0.5994, "bars": 1950}, "vix_20_30": {"sharpe": 1.3, "ann_ret": 0.4545, "bars": 695}, "vix_ge_30": {"sharpe": 0.86, "ann_ret": 0.3703, "bars": 154}, "curve_inverted": {"sharpe": 1.24, "ann_ret": 0.4445, "bars": 613}, "curve_normal": {"sharpe": 1.9, "ann_ret": 0.5807, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00402, "1": 0.00152, "2": -0.0003, "3": 0.00284, "4": 0.00268}, "month": {"1": 0.0034, "2": 0.00153, "3": 0.00187, "4": 0.00263, "5": 0.00221, "6": 0.00275, "7": 0.00269, "8": 0.00102, "9": 0.00104, "10": -0.0, "11": 0.0037, "12": 0.00296}}`

## Robustness
- **delay**: `{"sharpe": 1.403, "sharpe_delayed_1bar": 1.385, "retained": 0.988}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.398, "neighbour_median": 1.543, "share_positive": 1.0, "stability": 1.104}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.402, "sharpe_median": 1.405}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.732, "cagr": 0.6486, "max_dd": -0.3942}, "vol_target_0.1": {"sharpe": 1.831, "cagr": 0.2115, "max_dd": -0.1613}, "vol_target_0.15": {"sharpe": 1.83, "cagr": 0.3251, "max_dd": -0.233}, "vol_target_0.2": {"sharpe": 1.828, "cagr": 0.4453, "max_dd": -0.2993}, "dd_brake_0.1": {"sharpe": 1.672, "cagr": 0.5124, "max_dd": -0.2766}, "dd_brake_0.2": {"sharpe": 1.697, "cagr": 0.6122, "max_dd": -0.3067}, "equity_ma_42": {"sharpe": 1.443, "cagr": 0.396, "max_dd": -0.3752}, "equity_ma_128": {"sharpe": 1.574, "cagr": 0.505, "max_dd": -0.463}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +40.2%, Sharpe 1.403, maks. düşüş -38.3%, MC P(≤−%50) 0.7%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -13.8% | -21.1% |
| lira_aug_2018 | -4.0% | -13.2% |
| covid_2020 | -16.9% | -37.2% |
| agbal_mar_2021 | -12.3% | -14.9% |
| lira_dec_2021 | +18.1% | -20.8% |
| earthquake_2023 | +17.3% | -15.2% |
| imamoglu_mar_2025 | -10.1% | -12.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 1.122 · -29% / (0.1, 0.2): 6/7 · 1.189 · -29% / (0.12, 0.25): 6/7 · 1.302 · -25% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.345 · -18% / 0.15: 7/7 · 1.369 · -24% / 0.25: 7/7 · 1.366 · -29% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.264 · -29% / 60: 5/7 · 1.243 · -37% / 90: 5/7 · 1.219 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.221 · -35% / 0.05: 4/7 · 1.311 · -37% / 0.07: 3/7 · 1.409 · -39% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 1.271 · -36% / 0.06: 3/7 · 1.38 · -39% / 0.08: 4/7 · 1.405 · -36% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.782 / OOS 1.741 — `value_ep|top_n=3,freq=QE`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.662 / OOS 4.342 — `value_ep|top_n=3,freq=QE`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.403 / OOS 2.176 — `value_ep|top_n=3,freq=QE`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.514 / OOS 3.867 — `value_ep|top_n=3,freq=QE`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.713 / OOS 1.619 — `value_ep|top_n=3,freq=QE`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.634 / OOS 1.24 — `value_ep|top_n=3,freq=ME`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.507 / OOS 2.86 — `value_ep|top_n=5,freq=ME`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.699 / OOS -0.366 — `value_ep|top_n=10,freq=QE`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.239 / OOS -0.05 — `value_ep|top_n=10,freq=QE`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.978 / OOS 0.772 — `value_ep|top_n=5,freq=ME`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.458 / OOS 0.188 — `value_ep|top_n=10,freq=ME`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.283 / OOS -0.666 — `value_ep|top_n=10,freq=ME`

## Best variants (full sample, reference only)
- value_ep|top_n=3,freq=ME: Sharpe 1.616
- value_ep|top_n=5,freq=ME: Sharpe 1.543
- value_ep|top_n=3,freq=QE: Sharpe 1.53
- value_ep|top_n=5,freq=QE: Sharpe 1.494
- value_ep|top_n=10,freq=ME: Sharpe 1.398
- value_ep|top_n=10,freq=QE: Sharpe 1.37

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