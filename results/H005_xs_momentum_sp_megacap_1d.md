# H005 — xs_momentum on sp_megacap [1d]  🟡 WATCH

- Kind: strategy · Source: Jegadeesh & Titman (1993) Returns to Buying Winners and Selling Losers
- For system: `global_momentum_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 30 assets · 251.6 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `xs_momentum|lookback=252,skip=0,top_n=10`

## Verdict reasons
- with 2x costs it does not beat the equal-weight benchmark

## Walk-forward out-of-sample
![equity](charts/H005_xs_momentum_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.2965 | 0.2003 |
| vol | 0.2551 | 0.1624 |
| sharpe | 1.146 | 1.206 |
| sharpe_excess_rf | 1.071 | None |
| sortino | 1.593 | 1.737 |
| max_dd | -0.2905 | -0.279 |
| max_dd_bars | 321 | 314 |
| calmar | 1.02 | 0.718 |
| ulcer | 0.0857 | 0.0442 |
| var95 | -0.0238 | -0.0148 |
| cvar95 | -0.0368 | -0.0242 |
| omega | 1.235 | 1.26 |
| tail_ratio | 1.021 | 0.967 |
| skew | 0.244 | -0.292 |
| kurtosis | 8.742 | 15.335 |
| hit_rate | 0.548 | 0.563 |
| turnover_ann | 7.1 | None |

- **Gate Sharpe (excess of T-bill): 1.071**
- Deflated Sharpe: **1.0** · PBO: **0.437** · Reality Check p: **0.0**
- PSR 1.0 · Info ratio 0.544 · Beta 1.138 · Up/Down capture 1.231/1.163
- Sharpe with 2× costs: 1.132 · Walk-forward efficiency: 0.764
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1714, 'maxdd_p05': -0.4613, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.07, '2015': 1.69, '2016': 1.64, '2017': 1.24, '2018': 0.4, '2019': 1.24, '2020': 1.06, '2021': 1.38, '2022': 0.73, '2023': 2.1, '2024': 2.05, '2025': 0.45, '2026': 0.18}

![monthly](charts/H005_xs_momentum_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.66, "ann_ret": 0.3871, "bars": 2726}, "bear": {"sharpe": -0.61, "ann_ret": -0.2101, "bars": 515}, "calm": {"sharpe": 1.77, "ann_ret": 0.37, "bars": 1689}, "stressed": {"sharpe": 0.7, "ann_ret": 0.2076, "bars": 1552}, "vix_lt_20": {"sharpe": 2.49, "ann_ret": 0.5416, "bars": 2352}, "vix_20_30": {"sharpe": -1.14, "ann_ret": -0.3112, "bars": 730}, "vix_ge_30": {"sharpe": -1.21, "ann_ret": -0.6255, "bars": 159}, "curve_inverted": {"sharpe": 1.61, "ann_ret": 0.4284, "bars": 614}, "curve_normal": {"sharpe": 1.03, "ann_ret": 0.2604, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00145, "1": 0.00104, "2": 0.00231, "3": 0.0007, "4": 0.0003}, "month": {"1": 0.00091, "2": 0.00117, "3": 0.00044, "4": 0.00038, "5": 0.00281, "6": 0.00157, "7": 0.00116, "8": 0.0017, "9": 0.00032, "10": 0.00146, "11": 0.00221, "12": -0.00034}}`

## Robustness
- **delay**: `{"sharpe": 1.199, "sharpe_delayed_1bar": 1.18, "retained": 0.984}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 1.16, "neighbour_median": 1.147, "share_positive": 1.0, "stability": 0.989}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.177, "sharpe_median": 1.196}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.146, "cagr": 0.2965, "max_dd": -0.2905}, "vol_target_0.1": {"sharpe": 1.148, "cagr": 0.128, "max_dd": -0.1205}, "vol_target_0.15": {"sharpe": 1.142, "cagr": 0.1895, "max_dd": -0.1777}, "vol_target_0.2": {"sharpe": 1.137, "cagr": 0.2503, "max_dd": -0.2327}, "dd_brake_0.1": {"sharpe": 1.08, "cagr": 0.2372, "max_dd": -0.2308}, "dd_brake_0.2": {"sharpe": 1.097, "cagr": 0.2741, "max_dd": -0.2981}, "equity_ma_41": {"sharpe": 0.843, "cagr": 0.1503, "max_dd": -0.3435}, "equity_ma_125": {"sharpe": 0.886, "cagr": 0.1806, "max_dd": -0.3502}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +23.7%, Sharpe 1.199, maks. düşüş -28.2%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 1.085 · -18% / (0.1, 0.2): 5/6 · 1.159 · -20% / (0.12, 0.25): 4/6 · 1.168 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 1.257 · -11% / 0.15: 6/6 · 1.293 · -16% / 0.25: 3/6 · 1.263 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.76 · -20% / 60: 5/6 · 0.721 · -27% / 90: 5/6 · 0.954 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 1.141 · -28% / 0.05: 0/6 · 1.125 · -41% / 0.07: 0/6 · 1.16 · -38% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 1.15 · -37% / 0.06: 0/6 · 1.128 · -41% / 0.08: 0/6 · 1.16 · -38% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 1.13 / OOS 1.495 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 1.001 / OOS 0.938 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 1.29 / OOS -0.16 — `xs_momentum|lookback=252,skip=0,top_n=10`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.982 / OOS 1.503 — `xs_momentum|lookback=189,skip=0,top_n=3`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 1.028 / OOS 3.133 — `xs_momentum|lookback=252,skip=0,top_n=3`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 1.387 / OOS 1.18 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS 1.398 / OOS 4.425 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 1.92 / OOS 0.477 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 1.716 / OOS 0.055 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 1.709 / OOS 0.402 — `xs_momentum|lookback=126,skip=0,top_n=3`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.512 / OOS -0.104 — `xs_momentum|lookback=126,skip=0,top_n=5`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.44 / OOS 0.889 — `xs_momentum|lookback=252,skip=0,top_n=10`

## Best variants (full sample, reference only)
- xs_momentum|lookback=252,skip=0,top_n=5: Sharpe 1.175
- xs_momentum|lookback=252,skip=0,top_n=10: Sharpe 1.16
- xs_momentum|lookback=252,skip=0,top_n=3: Sharpe 1.155
- xs_momentum|lookback=126,skip=0,top_n=10: Sharpe 1.147
- xs_momentum|lookback=126,skip=0,top_n=5: Sharpe 1.106
- xs_momentum|lookback=189,skip=0,top_n=10: Sharpe 1.1
- xs_momentum|lookback=189,skip=0,top_n=5: Sharpe 1.082
- xs_momentum|lookback=189,skip=21,top_n=10: Sharpe 1.079
- xs_momentum|lookback=126,skip=0,top_n=3: Sharpe 1.075
- xs_momentum|lookback=126,skip=21,top_n=10: Sharpe 1.057

## Current targets / signals
```json
{
 "AAPL": 0.1,
 "V": 0.1,
 "XOM": 0.1,
 "JNJ": 0.1,
 "LLY": 0.1,
 "MRK": 0.1,
 "KO": 0.1,
 "CVX": 0.1,
 "CSCO": 0.1,
 "ABBV": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).