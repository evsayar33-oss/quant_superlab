# H007 — ts_momentum on us_sectors [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 11 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.1`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.2889122222581132 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H007_ts_momentum_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0395 | 0.112 |
| vol | 0.0784 | 0.161 |
| sharpe | 0.533 | 0.7404567739615199 |
| sharpe_excess_rf | 0.289 | None |
| sortino | 0.379 | 1.035 |
| max_dd | -0.1517 | -0.3634 |
| max_dd_bars | 658 | 329 |
| calmar | 0.26 | 0.308 |
| ulcer | 0.0553 | 0.0538 |
| var95 | -0.0076 | -0.0145 |
| cvar95 | -0.0127 | -0.0242 |
| omega | 1.106 | 1.156 |
| tail_ratio | 0.956 | 0.981 |
| skew | -1.278 | -0.565 |
| kurtosis | 10.791 | 19.116 |
| hit_rate | 0.542 | 0.551 |
| turnover_ann | 2.64 | None |

- **Gate Sharpe (excess of T-bill): 0.2889122222581132**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.969 · Info ratio -0.668 · Beta 0.359 · Up/Down capture 0.475/0.494
- Sharpe with 2× costs: 0.5197353482729352 · Walk-forward efficiency: 0.658
- Bootstrap: {'p_sharpe_pos': 0.983, 'cagr_p05': 0.0067, 'maxdd_p05': -0.3043, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.24, '2015': -0.07, '2016': 0.49, '2017': 2.42, '2018': -0.34, '2019': 1.11, '2020': -0.52, '2021': 1.32, '2022': -0.92, '2023': 0.34, '2024': 1.45, '2025': 0.78, '2026': 0.74}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H007_ts_momentum_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.12, "ann_ret": 0.0826, "bars": 2727}, "bear": {"sharpe": -1.74, "ann_ret": -0.1707, "bars": 523}, "calm": {"sharpe": 1.08, "ann_ret": 0.066, "bars": 1688}, "stressed": {"sharpe": 0.17, "ann_ret": 0.0157, "bars": 1562}, "vix_lt_20": {"sharpe": 2.44, "ann_ret": 0.1604, "bars": 2353}, "vix_20_30": {"sharpe": -2.22, "ann_ret": -0.2014, "bars": 738}, "vix_ge_30": {"sharpe": -4.11, "ann_ret": -0.5843, "bars": 159}, "curve_inverted": {"sharpe": -0.17, "ann_ret": -0.0136, "bars": 614}, "curve_normal": {"sharpe": 0.7, "ann_ret": 0.0547, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0002, "1": 6e-05, "2": 0.00029, "3": 6e-05, "4": 0.00022}, "month": {"1": 0.00015, "2": -6e-05, "3": 0.0001, "4": 0.00017, "5": 0.00022, "6": 0.00032, "7": 0.00052, "8": 0.00026, "9": -0.00034, "10": 0.00013, "11": 0.00067, "12": -0.00018}}`

## Robustness
- **delay**: `{"sharpe": 0.708, "sharpe_delayed_1bar": 0.672, "retained": 0.949}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.685, "neighbour_median": 0.685, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.698, "sharpe_median": 0.706}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.533, "cagr": 0.0395, "max_dd": -0.1517}, "vol_target_0.1": {"sharpe": 0.602, "cagr": 0.0599, "max_dd": -0.1682}, "vol_target_0.15": {"sharpe": 0.575, "cagr": 0.0707, "max_dd": -0.2069}, "vol_target_0.2": {"sharpe": 0.555, "cagr": 0.0731, "max_dd": -0.2353}, "dd_brake_0.1": {"sharpe": 0.486, "cagr": 0.035, "max_dd": -0.1649}, "dd_brake_0.2": {"sharpe": 0.533, "cagr": 0.0395, "max_dd": -0.1517}, "equity_ma_41": {"sharpe": 0.372, "cagr": 0.0185, "max_dd": -0.1352}, "equity_ma_125": {"sharpe": 0.293, "cagr": 0.0161, "max_dd": -0.1546}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.4%, Sharpe 0.708, maks. düşüş -19.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -7.2% | -11.0% |
| china_2015 | -3.9% | -6.4% |
| q4_2018 | -7.4% | -7.4% |
| covid_2020 | -16.8% | -19.9% |
| bear_2022 | -4.7% | -5.7% |
| tariff_apr_2025 | -2.1% | -5.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.606 · -15% / (0.1, 0.2): 1/6 · 0.709 · -15% / (0.12, 0.25): 1/6 · 0.715 · -16% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.743 · -11% / 0.15: 1/6 · 0.742 · -15% / 0.25: 1/6 · 0.714 · -18% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.144 · -20% / 60: 6/6 · 0.373 · -14% / 90: 5/6 · 0.356 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.625 · -25% / 0.05: 0/6 · 0.686 · -22% / 0.07: 0/6 · 0.708 · -20% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.685 · -21% / 0.06: 0/6 · 0.623 · -27% / 0.08: 0/6 · 0.66 · -25% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.086 / OOS 2.429 — `ts_momentum|lookback=63,vol_target=0.1`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 0.496 / OOS 0.608 — `ts_momentum|lookback=63,vol_target=0.15`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.773 / OOS -1.214 — `ts_momentum|lookback=63,vol_target=0.15`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.525 / OOS -0.445 — `ts_momentum|lookback=63,vol_target=0.15`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.271 / OOS 1.019 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.888 / OOS -0.563 — `ts_momentum|lookback=63,vol_target=0.1`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 0.636 / OOS 1.674 — `ts_momentum|lookback=252,vol_target=0.1`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 0.527 / OOS 2.088 — `ts_momentum|lookback=252,vol_target=0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.662 / OOS -0.161 — `ts_momentum|lookback=252,vol_target=0.1`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.716 / OOS 1.484 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 0.808 / OOS 1.503 — `ts_momentum|lookback=252,vol_target=0.1`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.036 / OOS -0.143 — `ts_momentum|lookback=252,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.695
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.695
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.685
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.685
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.678
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.678

## Current targets / signals
```json
{
 "XLRE": 0.0568,
 "XLU": 0.0562,
 "XLP": 0.0496,
 "XLF": 0.0483,
 "XLV": 0.0462,
 "XLB": 0.0426,
 "XLI": 0.039,
 "XLE": 0.0342,
 "XLK": 0.0213
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).