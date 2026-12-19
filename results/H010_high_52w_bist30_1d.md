# H010 — high_52w on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: George & Hwang (2004) The 52-Week High and Momentum Investing
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `high_52w|top_n=10`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) 0.47208111994194574 < 0.5
- OOS MaxDD -0.5104 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H010_high_52w_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.4661 | 0.4244 |
| vol | 0.2781 | 0.2647 |
| sharpe | 1.516 | 1.469785473458522 |
| sharpe_excess_rf | 1.435 | None |
| sortino | 2.128 | 2.167 |
| max_dd | -0.3271 | -0.3222 |
| max_dd_bars | 375 | 371 |
| calmar | 1.425 | 1.317 |
| ulcer | 0.0988 | 0.0891 |
| var95 | -0.0241 | -0.0241 |
| cvar95 | -0.0392 | -0.0377 |
| omega | 1.306 | 1.299 |
| tail_ratio | 1.184 | 1.085 |
| skew | -0.087 | -0.045 |
| kurtosis | 6.862 | 8.843 |
| hit_rate | 0.539 | 0.537 |
| turnover_ann | 11.71 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.47208111994194574**
- Deflated Sharpe: **0.9999987619336242** · PBO: **0.34692767808591624** · Reality Check p: **0.1437125748502994**
- PSR 1.0 · Info ratio 0.255 · Beta 0.936 · Up/Down capture 0.94/0.896
- Sharpe with 2× costs: 1.4312338216107867 · Walk-forward efficiency: 0.913
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.2705, 'maxdd_p05': -0.4927, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.94, '2017': 2.5, '2018': -0.67, '2019': 2.63, '2020': 1.48, '2021': 1.3, '2022': 4.77, '2023': 1.5, '2024': 1.84, '2025': 0.49, '2026': 0.16}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR 0.1292 · Sharpe 0.542 · excess-rf Sharpe 0.472 · MaxDD -0.5104

![monthly](charts/H010_high_52w_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.3, "ann_ret": 0.6437, "bars": 2075}, "bear": {"sharpe": -0.8, "ann_ret": -0.2148, "bars": 724}, "calm": {"sharpe": 2.08, "ann_ret": 0.4409, "bars": 1462}, "stressed": {"sharpe": 1.19, "ann_ret": 0.4005, "bars": 1337}, "vix_lt_20": {"sharpe": 1.88, "ann_ret": 0.4979, "bars": 1950}, "vix_20_30": {"sharpe": 0.91, "ann_ret": 0.267, "bars": 695}, "vix_ge_30": {"sharpe": 0.42, "ann_ret": 0.1535, "bars": 154}, "curve_inverted": {"sharpe": 1.68, "ann_ret": 0.5671, "bars": 613}, "curve_normal": {"sharpe": 1.47, "ann_ret": 0.3808, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00315, "1": 0.00104, "2": -2e-05, "3": 0.00265, "4": 0.00141}, "month": {"1": 0.00299, "2": 0.00133, "3": -0.00068, "4": 0.00259, "5": 0.00147, "6": 0.0017, "7": 0.00263, "8": 0.00134, "9": 0.00088, "10": -0.0002, "11": 0.00283, "12": 0.00292}}`

## Robustness
- **delay**: `{"sharpe": 1.461, "sharpe_delayed_1bar": 1.503, "retained": 1.028}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 1.436, "neighbour_median": 1.274, "share_positive": 1.0, "stability": 0.887}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.427, "sharpe_median": 1.454}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.516, "cagr": 0.4661, "max_dd": -0.3271}, "vol_target_0.1": {"sharpe": 1.497, "cagr": 0.1701, "max_dd": -0.1354}, "vol_target_0.15": {"sharpe": 1.498, "cagr": 0.2569, "max_dd": -0.1973}, "vol_target_0.2": {"sharpe": 1.496, "cagr": 0.3464, "max_dd": -0.2554}, "dd_brake_0.1": {"sharpe": 1.469, "cagr": 0.3774, "max_dd": -0.2631}, "dd_brake_0.2": {"sharpe": 1.474, "cagr": 0.4324, "max_dd": -0.2838}, "equity_ma_42": {"sharpe": 1.492, "cagr": 0.3419, "max_dd": -0.3138}, "equity_ma_128": {"sharpe": 1.415, "cagr": 0.3778, "max_dd": -0.2922}, "best_by_calmar": "dd_brake_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +40.5%, Sharpe 1.461, maks. düşüş -32.7%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -11.2% | -19.2% |
| lira_aug_2018 | +4.6% | -9.5% |
| covid_2020 | -19.4% | -31.3% |
| agbal_mar_2021 | -7.5% | -11.4% |
| lira_dec_2021 | +15.9% | -21.2% |
| earthquake_2023 | +17.5% | -13.3% |
| imamoglu_mar_2025 | -14.4% | -18.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 1.308 · -30% / (0.1, 0.2): 6/7 · 1.232 · -30% / (0.12, 0.25): 5/7 · 1.338 · -25% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.355 · -19% / 0.15: 7/7 · 1.373 · -28% / 0.25: 5/7 · 1.455 · -31% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 7/7 · 1.4 · -27% / 60: 5/7 · 1.318 · -33% / 90: 5/7 · 1.095 · -34% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/7 · 1.314 · -34% / 0.05: 4/7 · 1.364 · -34% / 0.07: 4/7 · 1.476 · -30% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.322 · -34% / 0.06: 2/7 · 1.422 · -33% / 0.08: 3/7 · 1.457 · -31% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.242 / OOS 1.455 — `high_52w|top_n=5`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.404 / OOS 3.542 — `high_52w|top_n=10`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.094 / OOS 2.177 — `high_52w|top_n=10`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.385 / OOS 5.904 — `high_52w|top_n=10`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.753 / OOS 1.537 — `high_52w|top_n=10`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.678 / OOS 2.67 — `high_52w|top_n=10`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.679 / OOS 3.091 — `high_52w|top_n=10`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.833 / OOS -0.06 — `high_52w|top_n=10`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.432 / OOS -0.027 — `high_52w|top_n=10`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 2.109 / OOS 1.357 — `high_52w|top_n=10`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.425 / OOS 0.503 — `high_52w|top_n=10`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.281 / OOS -0.799 — `high_52w|top_n=10`

## Best variants (full sample, reference only)
- high_52w|top_n=10: Sharpe 1.436
- high_52w|top_n=5: Sharpe 1.322
- high_52w|top_n=3: Sharpe 1.226

## Current targets / signals
```json
{
 "ASELS.IS": 0.1,
 "BIMAS.IS": 0.1,
 "GARAN.IS": 0.1,
 "KCHOL.IS": 0.1,
 "THYAO.IS": 0.1,
 "TOASO.IS": 0.1,
 "TUPRS.IS": 0.1,
 "ALARK.IS": 0.1,
 "TAVHL.IS": 0.1,
 "PGSUS.IS": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).