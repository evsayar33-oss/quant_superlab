# H009 — ts_momentum on crypto_major [1d]  ❌ REJECT

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `karma_perp_bot`
- Data: 2020-01-01 00:00:00 → 2026-12-01 00:00:00 · 10 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=126,vol_target=0.1`

## Verdict reasons
- OOS too short (2.89y < 3.0y)
- DSR 0.339 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) -0.672 < 0.5
- bootstrap P(SR>0) 0.323 < 0.85
- only 33% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H009_ts_momentum_crypto_major_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.89 | 2.89 |
| cagr | -0.0261 | -0.1871 |
| vol | 0.0946 | 0.6486 |
| sharpe | -0.232 | 0.006 |
| sharpe_excess_rf | -0.672 | None |
| sortino | -0.901 | 0.008 |
| max_dd | -0.1883 | -0.7673 |
| max_dd_bars | 993 | 723 |
| calmar | -0.139 | -0.244 |
| ulcer | 0.0822 | 0.458 |
| var95 | -0.0072 | -0.0522 |
| cvar95 | -0.0131 | -0.078 |
| omega | 0.959 | 1.001 |
| tail_ratio | 1.041 | 1.019 |
| skew | -0.362 | 0.025 |
| kurtosis | 7.381 | 3.814 |
| hit_rate | 0.374 | 0.498 |
| turnover_ann | 1.05 | None |

- **Gate Sharpe (excess of T-bill): -0.672**
- Deflated Sharpe: **0.339** · PBO: **0.756** · Reality Check p: **0.926**
- PSR 0.346 · Info ratio -0.044 · Beta 0.114 · Up/Down capture 0.112/0.117
- Sharpe with 2× costs: -0.244 · Walk-forward efficiency: -0.285
- Bootstrap: {'p_sharpe_pos': 0.323, 'cagr_p05': -0.1119, 'maxdd_p05': -0.3338, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 0.68, '2025': -0.3, '2026': -2.32}

![monthly](charts/H009_ts_momentum_crypto_major_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.33, "ann_ret": 0.0349, "bars": 738}, "bear": {"sharpe": -2.68, "ann_ret": -0.1544, "bars": 317}, "calm": {"sharpe": -0.17, "ann_ret": -0.012, "bars": 521}, "stressed": {"sharpe": -0.28, "ann_ret": -0.0317, "bars": 534}, "vix_lt_20": {"sharpe": 0.56, "ann_ret": 0.0526, "bars": 843}, "vix_20_30": {"sharpe": -3.12, "ann_ret": -0.3046, "bars": 188}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00025, "1": -0.00121, "2": 0.00061, "3": -0.00043, "4": -0.0002, "5": 7e-05, "6": 0.00048}, "month": {"1": -0.00016, "2": 0.00033, "3": 0.00081, "4": -0.00073, "5": 0.00013, "6": -0.0009, "7": 0.00018, "8": -0.00022, "9": 0.00041, "10": -0.00037, "11": -0.00011, "12": -0.00013}}`

## Robustness
- **delay**: `{"sharpe": 0.768, "sharpe_delayed_1bar": 0.746, "retained": 0.971}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.744, "neighbour_median": 0.728, "share_positive": 1.0, "stability": 0.978}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.749, "sharpe_median": 0.772}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.232, "cagr": -0.0261, "max_dd": -0.1883}, "vol_target_0.1": {"sharpe": -0.355, "cagr": -0.0416, "max_dd": -0.2482}, "vol_target_0.15": {"sharpe": -0.316, "cagr": -0.0515, "max_dd": -0.2944}, "vol_target_0.2": {"sharpe": -0.283, "cagr": -0.0575, "max_dd": -0.3219}, "dd_brake_0.1": {"sharpe": -0.172, "cagr": -0.0186, "max_dd": -0.1678}, "dd_brake_0.2": {"sharpe": -0.232, "cagr": -0.0261, "max_dd": -0.1883}, "equity_ma_60": {"sharpe": 0.233, "cagr": 0.0138, "max_dd": -0.1209}, "equity_ma_182": {"sharpe": -0.62, "cagr": -0.0369, "max_dd": -0.0925}, "best_by_calmar": "equity_ma_60"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.5%, Sharpe 0.768, maks. düşüş -14.8%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -3.9% | -5.4% |
| luna_2022 | +0.0% | 0.0% |
| ftx_2022 | -2.3% | -2.8% |
| aug_2024 | -0.8% | -1.2% |
| oct_2025 | -3.0% | -3.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 0/5 · 0.83 · -12% / (0.1, 0.2): 0/5 · 0.76 · -13% / (0.12, 0.25): 0/5 · 0.776 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 0/5 · 0.768 · -15% / 0.35: 0/5 · 0.768 · -15% / 0.5: 0/5 · 0.768 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · 0.594 · -15% / 60: 1/5 · 0.731 · -12% / 90: 2/5 · 0.847 · -11% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · 0.768 · -15% / 0.05: 0/5 · 0.768 · -15% / 0.07: 0/5 · 0.768 · -15% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 0/5 · 0.587 · -15% / 0.1: 0/5 · 0.633 · -15% / 0.15: 0/5 · 0.763 · -15% |

## Walk-forward windows
- 2024-01-12 00:00:00 → 2024-07-11 00:00:00: IS 1.07 / OOS 0.527 — `ts_momentum|lookback=126,vol_target=0.15`
- 2024-07-12 00:00:00 → 2025-01-09 00:00:00: IS 0.629 / OOS 0.847 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-01-10 00:00:00 → 2025-07-10 00:00:00: IS 0.84 / OOS -0.867 — `ts_momentum|lookback=126,vol_target=0.1`
- 2025-07-11 00:00:00 → 2026-01-08 00:00:00: IS 0.767 / OOS 0.16 — `ts_momentum|lookback=63,vol_target=0.1`
- 2026-01-09 00:00:00 → 2026-07-09 00:00:00: IS 0.908 / OOS -2.314 — `ts_momentum|lookback=63,vol_target=0.1`
- 2026-07-10 00:00:00 → 2026-12-01 00:00:00: IS 0.673 / OOS -2.407 — `ts_momentum|lookback=126,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.744
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.744
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.728
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.728
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.725
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.725

## Current targets / signals
```json
{
 "LINK/USDT": 0.0196
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).