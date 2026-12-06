# H004 — turn_of_month on bist_index [1d]  ❌ REJECT

- Kind: strategy · Source: Ariel (1987); Lakonishok & Smidt (1988) Turn-of-the-month effect
- For system: `bist_orderflow_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 4 assets · 250.9 bars/year · survivorship mask: False
- Costs: {'commission': 0.0005, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 9 (failed: 0)
- Final variant: `turn_of_month|days_before=2,days_after=4`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.752 < 0.5
- OOS MaxDD -0.9012 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H004_turn_of_month_bist_index_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0849 | 0.2468 |
| vol | 0.1288 | 0.2579 |
| sharpe | 0.697 | 0.985 |
| sharpe_excess_rf | 0.549 | None |
| sortino | 0.83 | 1.422 |
| max_dd | -0.3259 | -0.3445 |
| max_dd_bars | 1815 | 532 |
| calmar | 0.261 | 0.716 |
| ulcer | 0.1366 | 0.1252 |
| var95 | -0.0097 | -0.0234 |
| cvar95 | -0.0204 | -0.0374 |
| omega | 1.262 | 1.188 |
| tail_ratio | 1.414 | 1.136 |
| skew | 0.295 | -0.322 |
| kurtosis | 16.822 | 3.67 |
| hit_rate | 0.144 | 0.536 |
| turnover_ann | 23.97 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.752**
- Deflated Sharpe: **0.958** · PBO: **0.127** · Reality Check p: **0.986**
- PSR 0.994 · Info ratio -0.733 · Beta 0.248 · Up/Down capture 0.265/0.249
- Sharpe with 2× costs: 0.51 · Walk-forward efficiency: 0.863
- Bootstrap: {'p_sharpe_pos': 0.983, 'cagr_p05': 0.0153, 'maxdd_p05': -0.4357, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.08, '2015': -0.61, '2016': -0.37, '2017': 0.83, '2018': -1.9, '2019': 0.8, '2020': -0.19, '2021': 3.88, '2022': 3.46, '2023': 0.81, '2024': -0.46, '2025': 1.02, '2026': 0.67}
- In USD: CAGR -0.1509 · Sharpe -0.662 · excess-rf Sharpe -0.752 · MaxDD -0.9012

![monthly](charts/H004_turn_of_month_bist_index_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.26, "ann_ret": 0.1623, "bars": 2338}, "bear": {"sharpe": -0.78, "ann_ret": -0.0993, "bars": 896}, "calm": {"sharpe": 0.59, "ann_ret": 0.0612, "bars": 1678}, "stressed": {"sharpe": 0.8, "ann_ret": 0.1206, "bars": 1556}, "vix_lt_20": {"sharpe": 0.82, "ann_ret": 0.0998, "bars": 2347}, "vix_20_30": {"sharpe": 0.45, "ann_ret": 0.0598, "bars": 729}, "vix_ge_30": {"sharpe": 0.43, "ann_ret": 0.079, "bars": 158}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00119, "1": 0.00011, "2": -0.00025, "3": 0.0004, "4": 0.00034}, "month": {"1": 0.00033, "2": -0.00042, "3": 0.00077, "4": 3e-05, "5": -0.00027, "6": 0.001, "7": 0.00107, "8": -0.0004, "9": 0.00056, "10": -0.00013, "11": 0.00113, "12": 0.00054}}`

## Robustness
- **delay**: `{"sharpe": 0.829, "sharpe_delayed_1bar": 0.635, "retained": 0.767}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.829, "neighbour_median": 0.657, "share_positive": 1.0, "stability": 0.793}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.817, "sharpe_median": 0.828}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.697, "cagr": 0.0849, "max_dd": -0.3259}, "vol_target_0.1": {"sharpe": 0.543, "cagr": 0.0571, "max_dd": -0.368}, "vol_target_0.15": {"sharpe": 0.557, "cagr": 0.0819, "max_dd": -0.4878}, "vol_target_0.2": {"sharpe": 0.582, "cagr": 0.1048, "max_dd": -0.5568}, "dd_brake_0.1": {"sharpe": 0.752, "cagr": 0.0733, "max_dd": -0.2657}, "dd_brake_0.2": {"sharpe": 0.709, "cagr": 0.0811, "max_dd": -0.2673}, "equity_ma_41": {"sharpe": 1.05, "cagr": 0.0964, "max_dd": -0.1244}, "equity_ma_125": {"sharpe": 0.74, "cagr": 0.07, "max_dd": -0.218}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +10.8%, Sharpe 0.829, maks. düşüş -29.5%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -9.7% | -12.8% |
| lira_aug_2018 | -3.6% | -5.3% |
| covid_2020 | +0.6% | -8.6% |
| agbal_mar_2021 | +1.7% | -1.4% |
| lira_dec_2021 | +5.6% | -2.2% |
| earthquake_2023 | +6.5% | -1.7% |
| imamoglu_mar_2025 | -3.0% | -3.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 0.694 · -22% / (0.1, 0.2): 5/7 · 0.845 · -25% / (0.12, 0.25): 5/7 · 0.863 · -25% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/7 · 0.663 · -30% / 0.15: 4/7 · 0.739 · -30% / 0.25: 2/7 · 0.821 · -29% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.843 · -20% / 60: 3/7 · 0.706 · -19% / 90: 4/7 · 0.718 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/7 · 0.818 · -28% / 0.05: 0/7 · 0.797 · -29% / 0.07: 0/7 · 0.809 · -29% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/7 · 0.743 · -30% / 0.06: 0/7 · 0.775 · -30% / 0.08: 0/7 · 0.785 · -29% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-25 00:00:00: IS -0.08 / OOS 3.602 — `turn_of_month|days_before=2,days_after=4`
- 2021-06-28 00:00:00 → 2021-12-28 00:00:00: IS 0.853 / OOS 5.101 — `turn_of_month|days_before=2,days_after=4`
- 2021-12-29 00:00:00 → 2022-06-27 00:00:00: IS 1.521 / OOS 3.536 — `turn_of_month|days_before=2,days_after=4`
- 2022-06-28 00:00:00 → 2022-12-23 00:00:00: IS 2.006 / OOS 3.189 — `turn_of_month|days_before=2,days_after=4`
- 2022-12-26 00:00:00 → 2023-06-27 00:00:00: IS 2.266 / OOS -0.727 — `turn_of_month|days_before=1,days_after=4`
- 2023-07-03 00:00:00 → 2023-12-26 00:00:00: IS 1.939 / OOS 3.092 — `turn_of_month|days_before=2,days_after=4`
- 2023-12-27 00:00:00 → 2024-07-01 00:00:00: IS 2.501 / OOS 1.052 — `turn_of_month|days_before=2,days_after=4`
- 2024-07-02 00:00:00 → 2024-12-27 00:00:00: IS 2.201 / OOS -1.111 — `turn_of_month|days_before=2,days_after=4`
- 2024-12-30 00:00:00 → 2025-07-02 00:00:00: IS 1.467 / OOS 1.775 — `turn_of_month|days_before=2,days_after=4`
- 2025-07-03 00:00:00 → 2025-12-29 00:00:00: IS 1.242 / OOS -0.541 — `turn_of_month|days_before=2,days_after=4`
- 2025-12-30 00:00:00 → 2026-07-02 00:00:00: IS 0.66 / OOS 1.498 — `turn_of_month|days_before=2,days_after=4`
- 2026-07-03 00:00:00 → 2026-12-04 00:00:00: IS 1.002 / OOS -0.157 — `turn_of_month|days_before=2,days_after=4`

## Best variants (full sample, reference only)
- turn_of_month|days_before=2,days_after=4: Sharpe 0.829
- turn_of_month|days_before=2,days_after=3: Sharpe 0.703
- turn_of_month|days_before=2,days_after=2: Sharpe 0.681
- turn_of_month|days_before=3,days_after=4: Sharpe 0.633
- turn_of_month|days_before=1,days_after=4: Sharpe 0.599
- turn_of_month|days_before=3,days_after=3: Sharpe 0.499
- turn_of_month|days_before=3,days_after=2: Sharpe 0.455
- turn_of_month|days_before=1,days_after=3: Sharpe 0.443
- turn_of_month|days_before=1,days_after=2: Sharpe 0.405

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).