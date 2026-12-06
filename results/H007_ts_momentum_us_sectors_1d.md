# H007 — ts_momentum on us_sectors [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 11 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.1`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.459 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H007_ts_momentum_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0545 | 0.1171 |
| vol | 0.0811 | 0.161 |
| sharpe | 0.694 | 0.769 |
| sharpe_excess_rf | 0.459 | None |
| sortino | 0.613 | 1.076 |
| max_dd | -0.1326 | -0.3634 |
| max_dd_bars | 567 | 329 |
| calmar | 0.411 | 0.322 |
| ulcer | 0.0469 | 0.0538 |
| var95 | -0.0075 | -0.0145 |
| cvar95 | -0.0129 | -0.0241 |
| omega | 1.141 | 1.162 |
| tail_ratio | 0.999 | 0.983 |
| skew | -1.171 | -0.566 |
| kurtosis | 10.827 | 19.189 |
| hit_rate | 0.543 | 0.552 |
| turnover_ann | 2.73 | None |

- **Gate Sharpe (excess of T-bill): 0.459**
- Deflated Sharpe: **0.992** · PBO: **0.773** · Reality Check p: **1.0**
- PSR 0.992 · Info ratio -0.571 · Beta 0.358 · Up/Down capture 0.499/0.506
- Sharpe with 2× costs: 0.681 · Walk-forward efficiency: 0.857
- Bootstrap: {'p_sharpe_pos': 0.999, 'cagr_p05': 0.0195, 'maxdd_p05': -0.2452, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.07, '2015': -0.07, '2016': 0.48, '2017': 2.42, '2018': -0.23, '2019': 1.2, '2020': -0.13, '2021': 1.58, '2022': -0.84, '2023': 0.22, '2024': 1.48, '2025': 0.64, '2026': 1.19}

![monthly](charts/H007_ts_momentum_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.14, "ann_ret": 0.0911, "bars": 2727}, "bear": {"sharpe": -1.48, "ann_ret": -0.1273, "bars": 516}, "calm": {"sharpe": 1.09, "ann_ret": 0.0739, "bars": 1688}, "stressed": {"sharpe": 0.4, "ann_ret": 0.0372, "bars": 1555}, "vix_lt_20": {"sharpe": 2.32, "ann_ret": 0.1661, "bars": 2353}, "vix_20_30": {"sharpe": -1.89, "ann_ret": -0.163, "bars": 731}, "vix_ge_30": {"sharpe": -3.84, "ann_ret": -0.5598, "bars": 159}, "curve_inverted": {"sharpe": 0.17, "ann_ret": 0.0148, "bars": 614}, "curve_normal": {"sharpe": 0.83, "ann_ret": 0.066, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00035, "1": -2e-05, "2": 0.0003, "3": 0.00016, "4": 0.00034}, "month": {"1": 0.00032, "2": 4e-05, "3": 0.00014, "4": 0.00017, "5": 0.00029, "6": 0.00034, "7": 0.00054, "8": 0.00017, "9": -0.00032, "10": 0.00016, "11": 0.00079, "12": 5e-05}}`

## Robustness
- **delay**: `{"sharpe": 0.718, "sharpe_delayed_1bar": 0.682, "retained": 0.95}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.695, "neighbour_median": 0.695, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.702, "sharpe_median": 0.715}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.694, "cagr": 0.0545, "max_dd": -0.1326}, "vol_target_0.1": {"sharpe": 0.648, "cagr": 0.0647, "max_dd": -0.163}, "vol_target_0.15": {"sharpe": 0.672, "cagr": 0.0863, "max_dd": -0.2123}, "vol_target_0.2": {"sharpe": 0.683, "cagr": 0.0969, "max_dd": -0.2484}, "dd_brake_0.1": {"sharpe": 0.582, "cagr": 0.0441, "max_dd": -0.2055}, "dd_brake_0.2": {"sharpe": 0.694, "cagr": 0.0545, "max_dd": -0.1326}, "equity_ma_41": {"sharpe": 0.454, "cagr": 0.0245, "max_dd": -0.1352}, "equity_ma_125": {"sharpe": 0.349, "cagr": 0.0214, "max_dd": -0.2162}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.5%, Sharpe 0.718, maks. düşüş -19.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -7.2% | -10.9% |
| china_2015 | -3.9% | -6.4% |
| q4_2018 | -7.4% | -7.3% |
| covid_2020 | -16.8% | -19.9% |
| bear_2022 | -4.7% | -5.7% |
| tariff_apr_2025 | -2.1% | -5.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.618 · -15% / (0.1, 0.2): 1/6 · 0.721 · -15% / (0.12, 0.25): 1/6 · 0.726 · -16% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.755 · -11% / 0.15: 1/6 · 0.753 · -15% / 0.25: 1/6 · 0.725 · -18% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.165 · -20% / 60: 6/6 · 0.379 · -14% / 90: 5/6 · 0.374 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.635 · -25% / 0.05: 0/6 · 0.696 · -22% / 0.07: 0/6 · 0.718 · -20% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.696 · -21% / 0.06: 0/6 · 0.633 · -27% / 0.08: 0/6 · 0.67 · -25% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.086 / OOS 2.427 — `ts_momentum|lookback=63,vol_target=0.15`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 0.496 / OOS 0.607 — `ts_momentum|lookback=63,vol_target=0.1`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.773 / OOS -1.214 — `ts_momentum|lookback=63,vol_target=0.1`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.525 / OOS -0.447 — `ts_momentum|lookback=63,vol_target=0.15`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.271 / OOS 1.019 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.888 / OOS -0.56 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 0.636 / OOS 1.674 — `ts_momentum|lookback=252,vol_target=0.15`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 0.527 / OOS 2.084 — `ts_momentum|lookback=252,vol_target=0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.662 / OOS -0.161 — `ts_momentum|lookback=252,vol_target=0.1`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.716 / OOS 1.486 — `ts_momentum|lookback=252,vol_target=0.1`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 0.808 / OOS 1.506 — `ts_momentum|lookback=252,vol_target=0.1`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 1.036 / OOS 0.777 — `ts_momentum|lookback=252,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.702
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.702
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.695
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.695
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.69
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.69

## Current targets / signals
```json
{
 "XLU": 0.0592,
 "XLRE": 0.0567,
 "XLF": 0.0521,
 "XLP": 0.0504,
 "XLB": 0.0478,
 "XLV": 0.0461,
 "XLI": 0.043,
 "XLY": 0.0402,
 "XLE": 0.0367,
 "XLK": 0.0227
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).