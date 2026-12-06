# H038 — dual_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Antonacci (2014) Dual Momentum Investing
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `dual_momentum|lookback=252,top_n=5`

## Verdict reasons
- DSR 0.831 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.3 < 0.5
- OOS MaxDD -0.5552 worse than -0.45 (local or USD)
- only 54% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H038_dual_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0655 | 0.0833 |
| vol | 0.274 | 0.2482 |
| sharpe | 0.37 | 0.447 |
| sharpe_excess_rf | 0.3 | None |
| sortino | 0.409 | 0.624 |
| max_dd | -0.5552 | -0.4505 |
| max_dd_bars | 1158 | 890 |
| calmar | 0.118 | 0.185 |
| ulcer | 0.2799 | 0.1715 |
| var95 | -0.0254 | -0.0241 |
| cvar95 | -0.0439 | -0.0368 |
| omega | 1.077 | 1.081 |
| tail_ratio | 1.07 | 1.006 |
| skew | -0.793 | -0.463 |
| kurtosis | 8.252 | 5.227 |
| hit_rate | 0.447 | 0.522 |
| turnover_ann | 5.2 | None |

- **Gate Sharpe (excess of T-bill): 0.3**
- Deflated Sharpe: **0.831** · PBO: **0.742** · Reality Check p: **0.55**
- PSR 0.906 · Info ratio -0.058 · Beta 0.885 · Up/Down capture 0.862/0.858
- Sharpe with 2× costs: 0.36 · Walk-forward efficiency: 0.848
- Bootstrap: {'p_sharpe_pos': 0.927, 'cagr_p05': -0.0487, 'maxdd_p05': -0.7743, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.87, '2015': -0.93, '2016': 0.15, '2017': 1.69, '2018': 0.66, '2019': 1.61, '2020': 0.96, '2021': -0.07, '2022': -1.16, '2023': -2.05, '2024': 0.14, '2025': 2.68, '2026': -0.27}

![monthly](charts/H038_dual_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.95, "ann_ret": 0.2839, "bars": 2038}, "bear": {"sharpe": -0.92, "ann_ret": -0.2075, "bars": 1205}, "calm": {"sharpe": 0.43, "ann_ret": 0.0949, "bars": 1712}, "stressed": {"sharpe": 0.34, "ann_ret": 0.1086, "bars": 1531}, "vix_lt_20": {"sharpe": 0.85, "ann_ret": 0.2118, "bars": 2353}, "vix_20_30": {"sharpe": -0.6, "ann_ret": -0.1771, "bars": 731}, "vix_ge_30": {"sharpe": -0.55, "ann_ret": -0.2535, "bars": 159}, "curve_inverted": {"sharpe": -0.24, "ann_ret": -0.0508, "bars": 614}, "curve_normal": {"sharpe": 0.48, "ann_ret": 0.1369, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00158, "1": 0.00055, "2": 0.00051, "3": -0.00051, "4": -4e-05}, "month": {"1": 0.00125, "2": 0.00126, "3": -0.00101, "4": 0.00162, "5": -8e-05, "6": 0.0001, "7": 0.00143, "8": 0.0007, "9": -0.00076, "10": -0.00042, "11": -0.0007, "12": 0.00168}}`

## Robustness
- **delay**: `{"sharpe": 0.302, "sharpe_delayed_1bar": 0.285, "retained": 0.943}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.293, "neighbour_median": 0.352, "share_positive": 1.0, "stability": 1.204}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.295, "sharpe_median": 0.306}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.37, "cagr": 0.0655, "max_dd": -0.5552}, "vol_target_0.1": {"sharpe": 0.293, "cagr": 0.0269, "max_dd": -0.4069}, "vol_target_0.15": {"sharpe": 0.322, "cagr": 0.0399, "max_dd": -0.5289}, "vol_target_0.2": {"sharpe": 0.324, "cagr": 0.0469, "max_dd": -0.6208}, "dd_brake_0.1": {"sharpe": 0.326, "cagr": 0.0451, "max_dd": -0.4143}, "dd_brake_0.2": {"sharpe": 0.324, "cagr": 0.0487, "max_dd": -0.4204}, "equity_ma_41": {"sharpe": 0.435, "cagr": 0.069, "max_dd": -0.3598}, "equity_ma_125": {"sharpe": 0.429, "cagr": 0.0734, "max_dd": -0.427}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.3%, Sharpe 0.302, maks. düşüş -48.4%, MC P(≤−%50) 1.2%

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
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.348 · -29% / 0.15: 4/5 · 0.309 · -38% / 0.25: 3/5 · 0.302 · -43% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.009 · -53% / 60: 5/5 · 0.129 · -39% / 90: 5/5 · 0.215 · -40% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/5 · 0.297 · -52% / 0.05: 3/5 · 0.295 · -52% / 0.07: 2/5 · 0.299 · -53% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · 0.27 · -52% / 0.06: 0/5 · 0.298 · -48% / 0.08: 0/5 · 0.302 · -48% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.768 / OOS 0.706 — `dual_momentum|lookback=252,top_n=3`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.002 / OOS -1.532 — `dual_momentum|lookback=126,top_n=5`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.778 / OOS -1.373 — `dual_momentum|lookback=126,top_n=5`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.63 / OOS -2.215 — `dual_momentum|lookback=252,top_n=3`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.355 / OOS -1.751 — `dual_momentum|lookback=252,top_n=3`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.334 / OOS -1.024 — `dual_momentum|lookback=126,top_n=5`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS -0.307 / OOS 0.493 — `dual_momentum|lookback=126,top_n=5`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS -0.334 / OOS 0.301 — `dual_momentum|lookback=252,top_n=5`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS -0.068 / OOS 2.168 — `dual_momentum|lookback=252,top_n=5`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.437 / OOS 2.669 — `dual_momentum|lookback=126,top_n=5`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.054 / OOS 0.515 — `dual_momentum|lookback=252,top_n=5`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 1.05 / OOS -1.136 — `dual_momentum|lookback=252,top_n=5`

## Best variants (full sample, reference only)
- dual_momentum|lookback=126,top_n=5: Sharpe 0.429
- dual_momentum|lookback=126,top_n=3: Sharpe 0.385
- dual_momentum|lookback=126,top_n=1: Sharpe 0.366
- dual_momentum|lookback=252,top_n=3: Sharpe 0.352
- dual_momentum|lookback=252,top_n=5: Sharpe 0.293
- dual_momentum|lookback=252,top_n=1: Sharpe 0.21

## Current targets / signals
```json
{
 "GDX": 0.2,
 "CPER": 0.2
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).