# H038 — dual_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Antonacci (2014) Dual Momentum Investing
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `dual_momentum|lookback=252,top_n=5`

## Verdict reasons
- DSR 0.825 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.295 < 0.5
- OOS MaxDD -0.5427 worse than -0.45 (local or USD)
- only 54% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H038_dual_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0641 | 0.0804 |
| vol | 0.2744 | 0.2481 |
| sharpe | 0.365 | 0.436 |
| sharpe_excess_rf | 0.295 | None |
| sortino | 0.402 | 0.609 |
| max_dd | -0.5427 | -0.4505 |
| max_dd_bars | 1152 | 890 |
| calmar | 0.118 | 0.178 |
| ulcer | 0.2783 | 0.1711 |
| var95 | -0.0254 | -0.0241 |
| cvar95 | -0.0439 | -0.0368 |
| omega | 1.076 | 1.079 |
| tail_ratio | 1.069 | 1.006 |
| skew | -0.791 | -0.463 |
| kurtosis | 8.194 | 5.233 |
| hit_rate | 0.447 | 0.521 |
| turnover_ann | 5.2 | None |

- **Gate Sharpe (excess of T-bill): 0.295**
- Deflated Sharpe: **0.825** · PBO: **0.736** · Reality Check p: **0.516**
- PSR 0.903 · Info ratio -0.049 · Beta 0.886 · Up/Down capture 0.865/0.861
- Sharpe with 2× costs: 0.356 · Walk-forward efficiency: 0.834
- Bootstrap: {'p_sharpe_pos': 0.918, 'cagr_p05': -0.0548, 'maxdd_p05': -0.7719, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.78, '2015': -1.18, '2016': 0.13, '2017': 1.61, '2018': 0.27, '2019': 1.7, '2020': 0.96, '2021': -0.06, '2022': -1.08, '2023': -1.98, '2024': 0.13, '2025': 2.73, '2026': -0.28}

![monthly](charts/H038_dual_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.96, "ann_ret": 0.2859, "bars": 2038}, "bear": {"sharpe": -0.95, "ann_ret": -0.2145, "bars": 1203}, "calm": {"sharpe": 0.39, "ann_ret": 0.0871, "bars": 1713}, "stressed": {"sharpe": 0.36, "ann_ret": 0.1147, "bars": 1528}, "vix_lt_20": {"sharpe": 0.84, "ann_ret": 0.2095, "bars": 2352}, "vix_20_30": {"sharpe": -0.58, "ann_ret": -0.1712, "bars": 730}, "vix_ge_30": {"sharpe": -0.59, "ann_ret": -0.272, "bars": 159}, "curve_inverted": {"sharpe": -0.19, "ann_ret": -0.0397, "bars": 614}, "curve_normal": {"sharpe": 0.46, "ann_ret": 0.1328, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00163, "1": 0.0005, "2": 0.00053, "3": -0.00054, "4": -6e-05}, "month": {"1": 0.00107, "2": 0.00127, "3": -0.00109, "4": 0.00163, "5": -9e-05, "6": 0.0002, "7": 0.00151, "8": 0.0007, "9": -0.00076, "10": -0.00042, "11": -0.0007, "12": 0.00169}}`

## Robustness
- **delay**: `{"sharpe": 0.302, "sharpe_delayed_1bar": 0.284, "retained": 0.943}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.292, "neighbour_median": 0.351, "share_positive": 1.0, "stability": 1.203}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.293, "sharpe_median": 0.303}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.365, "cagr": 0.0641, "max_dd": -0.5427}, "vol_target_0.1": {"sharpe": 0.288, "cagr": 0.0264, "max_dd": -0.3991}, "vol_target_0.15": {"sharpe": 0.319, "cagr": 0.0393, "max_dd": -0.5195}, "vol_target_0.2": {"sharpe": 0.321, "cagr": 0.0463, "max_dd": -0.61}, "dd_brake_0.1": {"sharpe": 0.318, "cagr": 0.0434, "max_dd": -0.4062}, "dd_brake_0.2": {"sharpe": 0.335, "cagr": 0.051, "max_dd": -0.416}, "equity_ma_41": {"sharpe": 0.455, "cagr": 0.0734, "max_dd": -0.3333}, "equity_ma_125": {"sharpe": 0.421, "cagr": 0.0716, "max_dd": -0.427}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.3%, Sharpe 0.302, maks. düşüş -48.4%, MC P(≤−%50) 1.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -24.8% | -26.5% |
| gold_crash_2013 | -3.3% | -6.6% |
| covid_2020 | -15.8% | -31.9% |
| rates_2022 | -14.1% | -17.8% |
| tariff_apr_2025 | -5.7% | -11.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.23 · -29% / (0.1, 0.2): 5/5 · 0.104 · -42% / (0.12, 0.25): 5/5 · 0.15 · -38% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.347 · -29% / 0.15: 4/5 · 0.309 · -38% / 0.25: 3/5 · 0.302 · -43% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.009 · -53% / 60: 5/5 · 0.129 · -39% / 90: 5/5 · 0.215 · -40% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/5 · 0.296 · -52% / 0.05: 3/5 · 0.294 · -52% / 0.07: 2/5 · 0.298 · -53% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · 0.269 · -52% / 0.06: 0/5 · 0.297 · -48% / 0.08: 0/5 · 0.302 · -48% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.743 / OOS 0.807 — `dual_momentum|lookback=252,top_n=3`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 0.993 / OOS -1.436 — `dual_momentum|lookback=126,top_n=5`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 0.778 / OOS -1.231 — `dual_momentum|lookback=126,top_n=5`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.63 / OOS -1.922 — `dual_momentum|lookback=252,top_n=3`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 0.376 / OOS -1.825 — `dual_momentum|lookback=252,top_n=3`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 0.34 / OOS -1.086 — `dual_momentum|lookback=126,top_n=5`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS -0.306 / OOS 0.385 — `dual_momentum|lookback=126,top_n=5`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS -0.352 / OOS 0.424 — `dual_momentum|lookback=252,top_n=5`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS -0.054 / OOS 2.172 — `dual_momentum|lookback=252,top_n=5`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.427 / OOS 2.697 — `dual_momentum|lookback=126,top_n=5`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.05 / OOS 0.665 — `dual_momentum|lookback=252,top_n=5`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.094 / OOS -1.358 — `dual_momentum|lookback=252,top_n=5`

## Best variants (full sample, reference only)
- dual_momentum|lookback=126,top_n=5: Sharpe 0.429
- dual_momentum|lookback=126,top_n=3: Sharpe 0.385
- dual_momentum|lookback=126,top_n=1: Sharpe 0.366
- dual_momentum|lookback=252,top_n=3: Sharpe 0.351
- dual_momentum|lookback=252,top_n=5: Sharpe 0.292
- dual_momentum|lookback=252,top_n=1: Sharpe 0.208

## Current targets / signals
```json
{
 "CPER": 0.2,
 "COPX": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).