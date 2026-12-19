# H009 — ts_momentum on crypto_major [1d]  ❌ REJECT

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `karma_perp_bot`
- Data: 2020-01-01 00:00:00 → 2026-12-18 00:00:00 · 10 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=126,vol_target=0.1`

## Verdict reasons
- OOS too short (2.93y < 3.0y)
- DSR 0.21456668579372218 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) -0.8849076608843865 < 0.5
- bootstrap P(SR>0) 0.242 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H009_ts_momentum_crypto_major_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.93 | 2.93 |
| cagr | -0.0345 | -0.2306 |
| vol | 0.0828 | 0.6531 |
| sharpe | -0.382 | -0.07352597812650116 |
| sharpe_excess_rf | -0.885 | None |
| sortino | -1.161 | -0.103 |
| max_dd | -0.1849 | -0.8124 |
| max_dd_bars | 547 | 740 |
| calmar | -0.186 | -0.284 |
| ulcer | 0.0738 | 0.4655 |
| var95 | -0.0067 | -0.0523 |
| cvar95 | -0.0115 | -0.0793 |
| omega | 0.933 | 0.989 |
| tail_ratio | 0.965 | 1.017 |
| skew | -0.702 | -0.038 |
| kurtosis | 10.482 | 3.88 |
| hit_rate | 0.375 | 0.496 |
| turnover_ann | 0.95 | None |

- **Gate Sharpe (excess of T-bill): -0.8849076608843865**
- Deflated Sharpe: **0.21456668579372218** · PBO: **0.7797716150081566** · Reality Check p: **0.9141716566866267**
- PSR 0.255 · Info ratio 0.028 · Beta 0.099 · Up/Down capture 0.096/0.102
- Sharpe with 2× costs: -0.39463669251926176 · Walk-forward efficiency: -0.469
- Bootstrap: {'p_sharpe_pos': 0.242, 'cagr_p05': -0.1074, 'maxdd_p05': -0.3237, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 0.68, '2025': -0.21, '2026': -2.31}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H009_ts_momentum_crypto_major_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.22, "ann_ret": 0.0209, "bars": 738}, "bear": {"sharpe": -2.74, "ann_ret": -0.1477, "bars": 334}, "calm": {"sharpe": -0.17, "ann_ret": -0.0126, "bars": 521}, "stressed": {"sharpe": -0.55, "ann_ret": -0.0496, "bars": 551}, "vix_lt_20": {"sharpe": 0.49, "ann_ret": 0.0393, "bars": 846}, "vix_20_30": {"sharpe": -3.13, "ann_ret": -0.2952, "bars": 202}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 4e-05, "1": -0.00098, "2": 0.00057, "3": -0.0005, "4": -0.00031, "5": 2e-05, "6": 0.00056}, "month": {"1": -6e-05, "2": 3e-05, "3": 0.00055, "4": -0.00048, "5": 7e-05, "6": -0.00081, "7": 0.00022, "8": -1e-05, "9": 0.00043, "10": -0.0005, "11": -0.00037, "12": -0.00011}}`

## Robustness
- **delay**: `{"sharpe": 0.758, "sharpe_delayed_1bar": 0.735, "retained": 0.971}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.735, "neighbour_median": 0.722, "share_positive": 1.0, "stability": 0.983}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.746, "sharpe_median": 0.77}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.382, "cagr": -0.0345, "max_dd": -0.1849}, "vol_target_0.1": {"sharpe": -0.312, "cagr": -0.0388, "max_dd": -0.2495}, "vol_target_0.15": {"sharpe": -0.346, "cagr": -0.0567, "max_dd": -0.2956}, "vol_target_0.2": {"sharpe": -0.384, "cagr": -0.0692, "max_dd": -0.3157}, "dd_brake_0.1": {"sharpe": -0.217, "cagr": -0.0198, "max_dd": -0.1464}, "dd_brake_0.2": {"sharpe": -0.382, "cagr": -0.0345, "max_dd": -0.1849}, "equity_ma_60": {"sharpe": 0.112, "cagr": 0.005, "max_dd": -0.0807}, "equity_ma_182": {"sharpe": -0.446, "cagr": -0.0274, "max_dd": -0.0884}, "best_by_calmar": "equity_ma_60"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.4%, Sharpe 0.758, maks. düşüş -14.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -3.9% | -5.4% |
| luna_2022 | +0.0% | 0.0% |
| ftx_2022 | -2.3% | -2.9% |
| aug_2024 | -0.8% | -1.3% |
| oct_2025 | -3.0% | -3.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 0/5 · 0.824 · -12% / (0.1, 0.2): 0/5 · 0.754 · -13% / (0.12, 0.25): 0/5 · 0.769 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 0/5 · 0.758 · -15% / 0.35: 0/5 · 0.758 · -15% / 0.5: 0/5 · 0.758 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · 0.592 · -15% / 60: 1/5 · 0.728 · -12% / 90: 2/5 · 0.844 · -11% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · 0.758 · -15% / 0.05: 0/5 · 0.758 · -15% / 0.07: 0/5 · 0.758 · -15% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 0/5 · 0.584 · -15% / 0.1: 0/5 · 0.631 · -15% / 0.15: 0/5 · 0.753 · -15% |

## Walk-forward windows
- 2024-01-12 00:00:00 → 2024-07-11 00:00:00: IS 1.07 / OOS 0.527 — `ts_momentum|lookback=126,vol_target=0.1`
- 2024-07-12 00:00:00 → 2025-01-09 00:00:00: IS 0.629 / OOS 0.847 — `ts_momentum|lookback=252,vol_target=0.1`
- 2025-01-10 00:00:00 → 2025-07-10 00:00:00: IS 0.84 / OOS -0.865 — `ts_momentum|lookback=126,vol_target=0.1`
- 2025-07-11 00:00:00 → 2026-01-08 00:00:00: IS 0.767 / OOS 0.16 — `ts_momentum|lookback=63,vol_target=0.15`
- 2026-01-09 00:00:00 → 2026-07-09 00:00:00: IS 0.908 / OOS -2.314 — `ts_momentum|lookback=63,vol_target=0.1`
- 2026-07-10 00:00:00 → 2026-12-18 00:00:00: IS 0.673 / OOS -2.366 — `ts_momentum|lookback=126,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.735
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.735
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.722
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.722
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.72
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.72

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).