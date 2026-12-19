# H033 — ts_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.15`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.06249220111584715 < 0.5
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H033_ts_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0212 | 0.0776 |
| vol | 0.0755 | 0.2487 |
| sharpe | 0.316 | 0.42566425997818347 |
| sharpe_excess_rf | 0.062 | None |
| sortino | 0.084 | 0.593 |
| max_dd | -0.1906 | -0.4505 |
| max_dd_bars | 1085 | 890 |
| calmar | 0.111 | 0.172 |
| ulcer | 0.0793 | 0.1723 |
| var95 | -0.0072 | -0.0242 |
| cvar95 | -0.0123 | -0.0371 |
| omega | 1.068 | 1.077 |
| tail_ratio | 1.019 | 1.009 |
| skew | -0.875 | -0.472 |
| kurtosis | 11.21 | 5.2 |
| hit_rate | 0.444 | 0.522 |
| turnover_ann | 1.83 | None |

- **Gate Sharpe (excess of T-bill): 0.06249220111584715**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.87 · Info ratio -0.423 · Beta 0.242 · Up/Down capture 0.241/0.242
- Sharpe with 2× costs: 0.30417036336295517 · Walk-forward efficiency: 0.941
- Bootstrap: {'p_sharpe_pos': 0.89, 'cagr_p05': -0.0113, 'maxdd_p05': -0.3283, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -1.21, '2015': -1.18, '2016': 0.24, '2017': 1.49, '2018': -0.4, '2019': 1.13, '2020': 0.65, '2021': -0.21, '2022': -0.95, '2023': -1.58, '2024': 0.4, '2025': 2.59, '2026': -0.32}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H033_ts_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.83, "ann_ret": 0.0719, "bars": 2038}, "bear": {"sharpe": -1.12, "ann_ret": -0.057, "bars": 1212}, "calm": {"sharpe": 0.8, "ann_ret": 0.0462, "bars": 1712}, "stressed": {"sharpe": -0.01, "ann_ret": -0.001, "bars": 1538}, "vix_lt_20": {"sharpe": 0.67, "ann_ret": 0.0461, "bars": 2353}, "vix_20_30": {"sharpe": -0.03, "ann_ret": -0.0026, "bars": 738}, "vix_ge_30": {"sharpe": -1.28, "ann_ret": -0.1823, "bars": 159}, "curve_inverted": {"sharpe": -0.19, "ann_ret": -0.0141, "bars": 614}, "curve_normal": {"sharpe": 0.43, "ann_ret": 0.0327, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00027, "1": 0.00019, "2": 0.00029, "3": -0.0002, "4": -7e-05}, "month": {"1": 0.00032, "2": -3e-05, "3": -7e-05, "4": 0.00014, "5": -1e-05, "6": -0.00021, "7": 0.00051, "8": 0.00039, "9": -0.00036, "10": -6e-05, "11": 6e-05, "12": 0.00043}}`

## Robustness
- **delay**: `{"sharpe": 0.332, "sharpe_delayed_1bar": 0.29, "retained": 0.875}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.321, "neighbour_median": 0.321, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.333, "sharpe_median": 0.345}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.316, "cagr": 0.0212, "max_dd": -0.1906}, "vol_target_0.1": {"sharpe": 0.364, "cagr": 0.0299, "max_dd": -0.2919}, "vol_target_0.15": {"sharpe": 0.344, "cagr": 0.0348, "max_dd": -0.327}, "vol_target_0.2": {"sharpe": 0.302, "cagr": 0.0326, "max_dd": -0.3466}, "dd_brake_0.1": {"sharpe": 0.258, "cagr": 0.0158, "max_dd": -0.1534}, "dd_brake_0.2": {"sharpe": 0.316, "cagr": 0.0212, "max_dd": -0.1906}, "equity_ma_41": {"sharpe": 0.381, "cagr": 0.0209, "max_dd": -0.0992}, "equity_ma_125": {"sharpe": 0.424, "cagr": 0.0254, "max_dd": -0.0901}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.4%, Sharpe 0.332, maks. düşüş -21.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -8.5% | -11.6% |
| gold_crash_2013 | -1.2% | -2.4% |
| covid_2020 | -5.8% | -12.9% |
| rates_2022 | -4.7% | -5.9% |
| tariff_apr_2025 | -2.8% | -5.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/5 · 0.112 · -23% / (0.1, 0.2): 3/5 · 0.187 · -21% / (0.12, 0.25): 2/5 · 0.272 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/5 · 0.296 · -20% / 0.15: 3/5 · 0.312 · -21% / 0.25: 0/5 · 0.331 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.031 · -25% / 60: 5/5 · 0.11 · -19% / 90: 5/5 · 0.162 · -19% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/5 · 0.364 · -19% / 0.05: 0/5 · 0.332 · -21% / 0.07: 0/5 · 0.332 · -21% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/5 · 0.298 · -21% / 0.06: 0/5 · 0.325 · -21% / 0.08: 0/5 · 0.331 · -21% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.639 / OOS 0.539 — `ts_momentum|lookback=126,vol_target=0.1`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 0.821 / OOS -1.394 — `ts_momentum|lookback=126,vol_target=0.1`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.653 / OOS -1.214 — `ts_momentum|lookback=126,vol_target=0.15`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.505 / OOS -2.245 — `ts_momentum|lookback=252,vol_target=0.1`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.268 / OOS -2.475 — `ts_momentum|lookback=252,vol_target=0.1`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.294 / OOS -1.546 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS -0.234 / OOS 1.29 — `ts_momentum|lookback=252,vol_target=0.15`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS -0.066 / OOS 0.022 — `ts_momentum|lookback=63,vol_target=0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.158 / OOS 1.839 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.671 / OOS 3.033 — `ts_momentum|lookback=126,vol_target=0.1`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.27 / OOS 0.725 — `ts_momentum|lookback=126,vol_target=0.15`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.249 / OOS -1.257 — `ts_momentum|lookback=252,vol_target=0.15`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.469
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.469
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.321
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.321
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.236
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.236

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).