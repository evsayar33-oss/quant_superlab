# H031 — usdtry_hedge_switch on bist_index [1d]  ❌ REJECT

- Kind: strategy · Source: BIST: step aside when the lira is in acute depreciation
- For system: `macro-model`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 4 assets · 250.9 bars/year · survivorship mask: False
- Costs: {'commission': 0.0005, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 4 (failed: 0)
- Final variant: `usdtry_hedge_switch|n=20,thr=0.03`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.3464042933784802 < 0.5
- OOS MaxDD -0.8567 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H031_usdtry_hedge_switch_bist_index_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.93 | 12.93 |
| cagr | 0.1364 | 0.2458 |
| vol | 0.2169 | 0.2577 |
| sharpe | 0.698 | 0.9822042837667487 |
| sharpe_excess_rf | 0.61 | None |
| sortino | 0.884 | 1.418 |
| max_dd | -0.34 | -0.3445 |
| max_dd_bars | 1126 | 532 |
| calmar | 0.401 | 0.713 |
| ulcer | 0.1325 | 0.1259 |
| var95 | -0.0199 | -0.0234 |
| cvar95 | -0.0324 | -0.0373 |
| omega | 1.157 | 1.187 |
| tail_ratio | 1.166 | 1.136 |
| skew | -0.172 | -0.322 |
| kurtosis | 6.449 | 3.67 |
| hit_rate | 0.373 | 0.536 |
| turnover_ann | 9.67 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.3464042933784802**
- Deflated Sharpe: **0.970407045642994** · PBO: **0.19684611201740077** · Reality Check p: **0.9960079840319361**
- PSR 0.994 · Info ratio -0.728 · Beta 0.708 · Up/Down capture 0.695/0.714
- Sharpe with 2× costs: 0.6537474716976672 · Walk-forward efficiency: 0.899
- Bootstrap: {'p_sharpe_pos': 0.991, 'cagr_p05': 0.0314, 'maxdd_p05': -0.5779, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.19, '2015': -1.63, '2016': 0.57, '2017': 1.87, '2018': 0.03, '2019': 1.04, '2020': 0.2, '2021': 0.24, '2022': 2.9, '2023': 0.24, '2024': 1.37, '2025': 0.61, '2026': 0.03}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.1105 · Sharpe -0.278 · excess-rf Sharpe -0.346 · MaxDD -0.8567

![monthly](charts/H031_usdtry_hedge_switch_bist_index_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.45, "ann_ret": 0.3215, "bars": 2338}, "bear": {"sharpe": -1.44, "ann_ret": -0.2872, "bars": 906}, "calm": {"sharpe": 0.98, "ann_ret": 0.1689, "bars": 1688}, "stressed": {"sharpe": 0.52, "ann_ret": 0.1326, "bars": 1556}, "vix_lt_20": {"sharpe": 1.11, "ann_ret": 0.2287, "bars": 2348}, "vix_20_30": {"sharpe": -0.04, "ann_ret": -0.0087, "bars": 738}, "vix_ge_30": {"sharpe": -0.97, "ann_ret": -0.2476, "bars": 158}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00183, "1": -7e-05, "2": -0.00084, "3": 0.00142, "4": 0.00067}, "month": {"1": 0.00227, "2": 0.00023, "3": -0.00079, "4": 0.0012, "5": 0.00057, "6": 0.00066, "7": 0.00077, "8": 0.00079, "9": -0.00062, "10": -0.00034, "11": 0.00189, "12": 0.00064}}`

## Robustness
- **delay**: `{"sharpe": 0.624, "sharpe_delayed_1bar": 0.371, "retained": 0.594}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.623, "neighbour_median": 0.442, "share_positive": 1.0, "stability": 0.71}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.623, "sharpe_median": 0.626}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.698, "cagr": 0.1364, "max_dd": -0.34}, "vol_target_0.1": {"sharpe": 0.694, "cagr": 0.0778, "max_dd": -0.2934}, "vol_target_0.15": {"sharpe": 0.692, "cagr": 0.1087, "max_dd": -0.3783}, "vol_target_0.2": {"sharpe": 0.689, "cagr": 0.1344, "max_dd": -0.4436}, "dd_brake_0.1": {"sharpe": 0.597, "cagr": 0.0938, "max_dd": -0.253}, "dd_brake_0.2": {"sharpe": 0.632, "cagr": 0.1145, "max_dd": -0.3011}, "equity_ma_41": {"sharpe": 0.614, "cagr": 0.0878, "max_dd": -0.2555}, "equity_ma_125": {"sharpe": 0.401, "cagr": 0.0581, "max_dd": -0.3073}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +11.4%, Sharpe 0.624, maks. düşüş -41.8%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -8.8% | -11.2% |
| lira_aug_2018 | +0.0% | 0.0% |
| covid_2020 | -17.3% | -19.1% |
| agbal_mar_2021 | +0.0% | 0.0% |
| lira_dec_2021 | +1.6% | -3.0% |
| earthquake_2023 | +11.7% | -9.8% |
| imamoglu_mar_2025 | -11.6% | -11.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 0.323 · -31% / (0.1, 0.2): 4/7 · 0.365 · -27% / (0.12, 0.25): 2/7 · 0.494 · -29% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/7 · 0.658 · -22% / 0.15: 5/7 · 0.658 · -28% / 0.25: 4/7 · 0.61 · -41% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/7 · 0.793 · -29% / 60: 3/7 · 0.605 · -27% / 90: 4/7 · 0.58 · -28% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/7 · 0.513 · -44% / 0.05: 3/7 · 0.537 · -43% / 0.07: 1/7 · 0.598 · -42% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/7 · 0.503 · -44% / 0.06: 2/7 · 0.577 · -42% / 0.08: 1/7 · 0.613 · -42% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-25 00:00:00: IS 0.813 / OOS 0.61 — `usdtry_hedge_switch|n=20,thr=0.03`
- 2021-06-28 00:00:00 → 2021-12-28 00:00:00: IS 0.835 / OOS 0.456 — `usdtry_hedge_switch|n=20,thr=0.03`
- 2021-12-29 00:00:00 → 2022-06-27 00:00:00: IS 0.802 / OOS 1.426 — `usdtry_hedge_switch|n=20,thr=0.03`
- 2022-06-28 00:00:00 → 2022-12-23 00:00:00: IS 0.69 / OOS 4.025 — `usdtry_hedge_switch|n=20,thr=0.03`
- 2022-12-26 00:00:00 → 2023-06-27 00:00:00: IS 1.399 / OOS -0.275 — `usdtry_hedge_switch|n=20,thr=0.03`
- 2023-07-03 00:00:00 → 2023-12-26 00:00:00: IS 1.217 / OOS 0.845 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2023-12-27 00:00:00 → 2024-07-01 00:00:00: IS 1.323 / OOS 3.204 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2024-07-02 00:00:00 → 2024-12-27 00:00:00: IS 1.594 / OOS -0.037 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2024-12-30 00:00:00 → 2025-07-02 00:00:00: IS 1.477 / OOS 0.302 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2025-07-03 00:00:00 → 2025-12-29 00:00:00: IS 1.287 / OOS 0.753 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2025-12-30 00:00:00 → 2026-07-02 00:00:00: IS 0.638 / OOS 1.904 — `usdtry_hedge_switch|n=20,thr=0.05`
- 2026-07-03 00:00:00 → 2026-12-18 00:00:00: IS 1.154 / OOS -2.037 — `usdtry_hedge_switch|n=20,thr=0.03`

## Best variants (full sample, reference only)
- usdtry_hedge_switch|n=20,thr=0.03: Sharpe 0.623
- usdtry_hedge_switch|n=20,thr=0.05: Sharpe 0.591
- usdtry_hedge_switch|n=50,thr=0.05: Sharpe 0.324
- usdtry_hedge_switch|n=50,thr=0.03: Sharpe 0.293

## Current targets / signals
```json
{
 "XU100.IS": 0.25,
 "XU030.IS": 0.25,
 "XBANK.IS": 0.25,
 "XUSIN.IS": 0.25
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).