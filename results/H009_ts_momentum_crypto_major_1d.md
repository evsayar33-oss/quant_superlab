# H009 — ts_momentum on crypto_major [1d]  ❌ REJECT

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `karma_perp_bot`
- Data: 2020-01-01 00:00:00 → 2026-12-04 00:00:00 · 10 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=126,vol_target=0.1`

## Verdict reasons
- OOS too short (2.9y < 3.0y)
- DSR 0.216 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) -1.007 < 0.5
- bootstrap P(SR>0) 0.221 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H009_ts_momentum_crypto_major_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.9 | 2.9 |
| cagr | -0.0362 | -0.2468 |
| vol | 0.0751 | 0.6541 |
| sharpe | -0.453 | -0.105 |
| sharpe_excess_rf | -1.007 | None |
| sortino | -1.316 | -0.147 |
| max_dd | -0.1742 | -0.8078 |
| max_dd_bars | 996 | 726 |
| calmar | -0.208 | -0.306 |
| ulcer | 0.0664 | 0.4593 |
| var95 | -0.006 | -0.0529 |
| cvar95 | -0.0105 | -0.0798 |
| omega | 0.922 | 0.985 |
| tail_ratio | 0.934 | 1.006 |
| skew | -0.545 | -0.039 |
| kurtosis | 7.41 | 3.908 |
| hit_rate | 0.373 | 0.496 |
| turnover_ann | 0.87 | None |

- **Gate Sharpe (excess of T-bill): -1.007**
- Deflated Sharpe: **0.216** · PBO: **0.772** · Reality Check p: **0.92**
- PSR 0.219 · Info ratio 0.058 · Beta 0.091 · Up/Down capture 0.088/0.094
- Sharpe with 2× costs: -0.466 · Walk-forward efficiency: -0.556
- Bootstrap: {'p_sharpe_pos': 0.221, 'cagr_p05': -0.1059, 'maxdd_p05': -0.3179, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 0.68, '2025': -0.31, '2026': -2.41}

![monthly](charts/H009_ts_momentum_crypto_major_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.2, "ann_ret": 0.0168, "bars": 738}, "bear": {"sharpe": -2.78, "ann_ret": -0.1513, "bars": 320}, "calm": {"sharpe": -0.43, "ann_ret": -0.027, "bars": 521}, "stressed": {"sharpe": -0.48, "ann_ret": -0.0408, "bars": 537}, "vix_lt_20": {"sharpe": 0.4, "ann_ret": 0.0292, "bars": 845}, "vix_20_30": {"sharpe": -3.38, "ann_ret": -0.2815, "bars": 189}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 9e-05, "1": -0.00095, "2": 0.00046, "3": -0.00044, "4": -0.00027, "5": 2e-05, "6": 0.00042}, "month": {"1": -6e-05, "2": 3e-05, "3": 0.00055, "4": -0.00048, "5": 7e-05, "6": -0.00081, "7": 0.00017, "8": -9e-05, "9": 0.00037, "10": -0.0004, "11": -0.00031, "12": -0.00017}}`

## Robustness
- **delay**: `{"sharpe": 0.755, "sharpe_delayed_1bar": 0.732, "retained": 0.97}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.732, "neighbour_median": 0.724, "share_positive": 1.0, "stability": 0.99}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.754, "sharpe_median": 0.778}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.453, "cagr": -0.0362, "max_dd": -0.1742}, "vol_target_0.1": {"sharpe": -0.419, "cagr": -0.0484, "max_dd": -0.2482}, "vol_target_0.15": {"sharpe": -0.453, "cagr": -0.0678, "max_dd": -0.2941}, "vol_target_0.2": {"sharpe": -0.493, "cagr": -0.0795, "max_dd": -0.3265}, "dd_brake_0.1": {"sharpe": -0.364, "cagr": -0.028, "max_dd": -0.1538}, "dd_brake_0.2": {"sharpe": -0.453, "cagr": -0.0362, "max_dd": -0.1742}, "equity_ma_60": {"sharpe": 0.124, "cagr": 0.0051, "max_dd": -0.0807}, "equity_ma_182": {"sharpe": -0.599, "cagr": -0.0288, "max_dd": -0.0754}, "best_by_calmar": "equity_ma_60"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.4%, Sharpe 0.755, maks. düşüş -14.8%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -3.9% | -5.4% |
| luna_2022 | +0.0% | 0.0% |
| ftx_2022 | -2.3% | -2.8% |
| aug_2024 | -0.8% | -1.2% |
| oct_2025 | -3.0% | -3.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 0/5 · 0.823 · -12% / (0.1, 0.2): 0/5 · 0.754 · -13% / (0.12, 0.25): 0/5 · 0.769 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 0/5 · 0.755 · -15% / 0.35: 0/5 · 0.755 · -15% / 0.5: 0/5 · 0.755 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · 0.594 · -15% / 60: 1/5 · 0.73 · -12% / 90: 2/5 · 0.847 · -11% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · 0.755 · -15% / 0.05: 0/5 · 0.755 · -15% / 0.07: 0/5 · 0.755 · -15% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 0/5 · 0.581 · -15% / 0.1: 0/5 · 0.627 · -15% / 0.15: 0/5 · 0.75 · -15% |

## Walk-forward windows
- 2024-01-12 00:00:00 → 2024-07-11 00:00:00: IS 1.07 / OOS 0.527 — `ts_momentum|lookback=126,vol_target=0.1`
- 2024-07-12 00:00:00 → 2025-01-09 00:00:00: IS 0.629 / OOS 0.847 — `ts_momentum|lookback=252,vol_target=0.1`
- 2025-01-10 00:00:00 → 2025-07-10 00:00:00: IS 0.84 / OOS -0.865 — `ts_momentum|lookback=126,vol_target=0.1`
- 2025-07-11 00:00:00 → 2026-01-08 00:00:00: IS 0.767 / OOS 0.16 — `ts_momentum|lookback=63,vol_target=0.1`
- 2026-01-09 00:00:00 → 2026-07-09 00:00:00: IS 0.908 / OOS -2.314 — `ts_momentum|lookback=63,vol_target=0.1`
- 2026-07-10 00:00:00 → 2026-12-04 00:00:00: IS 0.673 / OOS -2.584 — `ts_momentum|lookback=126,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.732
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.732
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.724
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.724
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.72
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.72

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).