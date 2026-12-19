# H005 — xs_momentum on sp_megacap [1d]  🟡 WATCH

- Kind: strategy · Source: Jegadeesh & Titman (1993) Returns to Buying Winners and Selling Losers
- For system: `global_momentum_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `xs_momentum|lookback=252,skip=0,top_n=10`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 18 trials)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H005_xs_momentum_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.298 | 0.1956 |
| vol | 0.2574 | 0.1624 |
| sharpe | 1.142 | 1.1817728370202778 |
| sharpe_excess_rf | 1.068 | None |
| sortino | 1.591 | 1.7 |
| max_dd | -0.2905 | -0.279 |
| max_dd_bars | 321 | 314 |
| calmar | 1.026 | 0.701 |
| ulcer | 0.0859 | 0.0443 |
| var95 | -0.0238 | -0.0148 |
| cvar95 | -0.0371 | -0.0242 |
| omega | 1.235 | 1.254 |
| tail_ratio | 1.036 | 0.966 |
| skew | 0.3 | -0.29 |
| kurtosis | 8.986 | 15.305 |
| hit_rate | 0.549 | 0.562 |
| turnover_ann | 7.11 | None |

- **Gate Sharpe (excess of T-bill): 1.0678241161123876**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 1.0 · Info ratio 0.572 · Beta 1.153 · Up/Down capture 1.251/1.179
- Sharpe with 2× costs: 1.1283524602529904 · Walk-forward efficiency: 0.76
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1773, 'maxdd_p05': -0.4692, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.1, '2015': 1.67, '2016': 1.64, '2017': 1.27, '2018': 0.39, '2019': 1.24, '2020': 1.09, '2021': 1.41, '2022': 0.79, '2023': 2.09, '2024': 2.12, '2025': 0.47, '2026': -0.08}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H005_xs_momentum_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.65, "ann_ret": 0.3871, "bars": 2727}, "bear": {"sharpe": -0.55, "ann_ret": -0.1913, "bars": 523}, "calm": {"sharpe": 1.76, "ann_ret": 0.3681, "bars": 1688}, "stressed": {"sharpe": 0.71, "ann_ret": 0.2139, "bars": 1562}, "vix_lt_20": {"sharpe": 2.45, "ann_ret": 0.5361, "bars": 2353}, "vix_20_30": {"sharpe": -1.09, "ann_ret": -0.3013, "bars": 738}, "vix_ge_30": {"sharpe": -1.0, "ann_ret": -0.5259, "bars": 159}, "curve_inverted": {"sharpe": 1.6, "ann_ret": 0.4268, "bars": 614}, "curve_normal": {"sharpe": 1.03, "ann_ret": 0.2631, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00135, "1": 0.00101, "2": 0.00244, "3": 0.00061, "4": 0.00041}, "month": {"1": 0.00077, "2": 0.00113, "3": 0.00023, "4": 0.00077, "5": 0.00286, "6": 0.00164, "7": 0.00118, "8": 0.0017, "9": 0.00032, "10": 0.00146, "11": 0.00221, "12": -0.00032}}`

## Robustness
- **delay**: `{"sharpe": 1.196, "sharpe_delayed_1bar": 1.177, "retained": 0.984}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.157, "neighbour_median": 1.14, "share_positive": 1.0, "stability": 0.985}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.167, "sharpe_median": 1.194}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.142, "cagr": 0.298, "max_dd": -0.2905}, "vol_target_0.1": {"sharpe": 1.139, "cagr": 0.1274, "max_dd": -0.1205}, "vol_target_0.15": {"sharpe": 1.131, "cagr": 0.1882, "max_dd": -0.1777}, "vol_target_0.2": {"sharpe": 1.125, "cagr": 0.2482, "max_dd": -0.2327}, "dd_brake_0.1": {"sharpe": 1.093, "cagr": 0.2425, "max_dd": -0.2278}, "dd_brake_0.2": {"sharpe": 1.096, "cagr": 0.2752, "max_dd": -0.2981}, "equity_ma_41": {"sharpe": 0.844, "cagr": 0.1508, "max_dd": -0.3356}, "equity_ma_125": {"sharpe": 0.842, "cagr": 0.1706, "max_dd": -0.3517}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +23.6%, Sharpe 1.196, maks. düşüş -28.2%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -15.0% | -16.0% |
| china_2015 | -3.8% | -11.5% |
| q4_2018 | -24.5% | -24.5% |
| covid_2020 | -21.0% | -28.2% |
| bear_2022 | -3.6% | -15.0% |
| tariff_apr_2025 | -1.4% | -10.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 1.083 · -18% / (0.1, 0.2): 5/6 · 1.156 · -20% / (0.12, 0.25): 4/6 · 1.164 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 1.252 · -11% / 0.15: 6/6 · 1.287 · -16% / 0.25: 3/6 · 1.26 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.752 · -20% / 60: 5/6 · 0.716 · -27% / 90: 5/6 · 0.947 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 1.138 · -28% / 0.05: 0/6 · 1.122 · -41% / 0.07: 0/6 · 1.157 · -38% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 1.147 · -37% / 0.06: 0/6 · 1.125 · -41% / 0.08: 0/6 · 1.157 · -38% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 1.113 / OOS 1.835 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.023 / OOS 0.942 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.308 / OOS -0.296 — `xs_momentum|lookback=252,skip=0,top_n=10`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.963 / OOS 1.673 — `xs_momentum|lookback=189,skip=0,top_n=3`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.032 / OOS 2.969 — `xs_momentum|lookback=252,skip=0,top_n=3`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.371 / OOS 1.419 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.415 / OOS 4.395 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.929 / OOS 0.434 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.72 / OOS 0.171 — `xs_momentum|lookback=252,skip=0,top_n=5`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.691 / OOS 0.456 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.503 / OOS -0.223 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.428 / OOS 0.494 — `xs_momentum|lookback=252,skip=0,top_n=10`

## Best variants (full sample, reference only)
- xs_momentum|lookback=252,skip=0,top_n=5: Sharpe 1.162
- xs_momentum|lookback=252,skip=0,top_n=10: Sharpe 1.157
- xs_momentum|lookback=252,skip=0,top_n=3: Sharpe 1.142
- xs_momentum|lookback=126,skip=0,top_n=10: Sharpe 1.14
- xs_momentum|lookback=189,skip=0,top_n=10: Sharpe 1.101
- xs_momentum|lookback=126,skip=0,top_n=5: Sharpe 1.099
- xs_momentum|lookback=189,skip=21,top_n=10: Sharpe 1.078
- xs_momentum|lookback=189,skip=0,top_n=5: Sharpe 1.075
- xs_momentum|lookback=126,skip=0,top_n=3: Sharpe 1.073
- xs_momentum|lookback=252,skip=21,top_n=10: Sharpe 1.051

## Current targets / signals
```json
{
 "AAPL": 0.1,
 "V": 0.1,
 "XOM": 0.1,
 "COST": 0.1,
 "LLY": 0.1,
 "MRK": 0.1,
 "KO": 0.1,
 "CVX": 0.1,
 "CSCO": 0.1,
 "ABBV": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).