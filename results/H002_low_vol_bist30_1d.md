# H002 — low_vol on bist30 [1d]  🟡 WATCH

- Kind: strategy · Source: Ang, Hodrick, Xing & Zhang (2006); Baker, Bradley & Wurgler (2011)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `low_vol|lookback=126,top_n=10`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) 0.147 < 0.5
- OOS MaxDD -0.5503 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H002_low_vol_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.3248 | 0.4302 |
| vol | 0.2608 | 0.2648 |
| sharpe | 1.209 | 1.484 |
| sharpe_excess_rf | 1.124 | None |
| sortino | 1.676 | 2.19 |
| max_dd | -0.3636 | -0.3222 |
| max_dd_bars | 427 | 371 |
| calmar | 0.893 | 1.335 |
| ulcer | 0.1079 | 0.0877 |
| var95 | -0.023 | -0.0241 |
| cvar95 | -0.0362 | -0.0377 |
| omega | 1.24 | 1.302 |
| tail_ratio | 1.172 | 1.086 |
| skew | 0.079 | -0.045 |
| kurtosis | 7.257 | 8.863 |
| hit_rate | 0.524 | 0.537 |
| turnover_ann | 5.05 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.147**
- Deflated Sharpe: **1.0** · PBO: **0.697** · Reality Check p: **0.946**
- PSR 1.0 · Info ratio -0.654 · Beta 0.884 · Up/Down capture 0.857/0.874
- Sharpe with 2× costs: 1.171 · Walk-forward efficiency: 0.783
- Bootstrap: {'p_sharpe_pos': 0.999, 'cagr_p05': 0.1536, 'maxdd_p05': -0.5132, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.14, '2017': 3.61, '2018': -0.9, '2019': 1.84, '2020': 0.7, '2021': 1.1, '2022': 3.6, '2023': 1.22, '2024': 1.4, '2025': 0.71, '2026': -0.35}
- In USD: CAGR 0.0203 · Sharpe 0.22 · excess-rf Sharpe 0.147 · MaxDD -0.5503

![monthly](charts/H002_low_vol_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.0, "ann_ret": 0.5359, "bars": 2075}, "bear": {"sharpe": -1.38, "ann_ret": -0.327, "bars": 712}, "calm": {"sharpe": 1.91, "ann_ret": 0.3854, "bars": 1450}, "stressed": {"sharpe": 0.77, "ann_ret": 0.2395, "bars": 1337}, "vix_lt_20": {"sharpe": 1.58, "ann_ret": 0.3839, "bars": 1948}, "vix_20_30": {"sharpe": 0.68, "ann_ret": 0.1975, "bars": 685}, "vix_ge_30": {"sharpe": -0.08, "ann_ret": -0.026, "bars": 154}, "curve_inverted": {"sharpe": 1.28, "ann_ret": 0.4197, "bars": 613}, "curve_normal": {"sharpe": 1.2, "ann_ret": 0.286, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00242, "1": 0.00026, "2": -4e-05, "3": 0.0028, "4": 0.00072}, "month": {"1": 0.00237, "2": -4e-05, "3": -0.00018, "4": 0.00135, "5": 0.00016, "6": 0.0022, "7": 0.00172, "8": 0.00188, "9": 0.00028, "10": -0.00022, "11": 0.00342, "12": 0.00177}}`

## Robustness
- **delay**: `{"sharpe": 1.259, "sharpe_delayed_1bar": 1.266, "retained": 1.005}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.249, "neighbour_median": 1.282, "share_positive": 1.0, "stability": 1.027}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.255, "sharpe_median": 1.271}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.209, "cagr": 0.3248, "max_dd": -0.3636}, "vol_target_0.1": {"sharpe": 1.144, "cagr": 0.1246, "max_dd": -0.1718}, "vol_target_0.15": {"sharpe": 1.15, "cagr": 0.1876, "max_dd": -0.2478}, "vol_target_0.2": {"sharpe": 1.152, "cagr": 0.2506, "max_dd": -0.3177}, "dd_brake_0.1": {"sharpe": 1.195, "cagr": 0.2653, "max_dd": -0.2482}, "dd_brake_0.2": {"sharpe": 1.146, "cagr": 0.2892, "max_dd": -0.3646}, "equity_ma_42": {"sharpe": 1.044, "cagr": 0.2028, "max_dd": -0.3179}, "equity_ma_128": {"sharpe": 1.043, "cagr": 0.2328, "max_dd": -0.335}, "best_by_calmar": "dd_brake_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +31.0%, Sharpe 1.259, maks. düşüş -32.2%, MC P(≤−%50) 0.2%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -11.3% | -17.1% |
| lira_aug_2018 | +4.2% | -7.5% |
| covid_2020 | -16.9% | -27.1% |
| agbal_mar_2021 | -7.2% | -9.5% |
| lira_dec_2021 | +12.6% | -18.7% |
| earthquake_2023 | +11.2% | -14.4% |
| imamoglu_mar_2025 | -8.4% | -13.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 7/7 · 0.953 · -31% / (0.1, 0.2): 6/7 · 1.145 · -25% / (0.12, 0.25): 5/7 · 1.136 · -26% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.11 · -21% / 0.15: 7/7 · 1.178 · -26% / 0.25: 6/7 · 1.216 · -31% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 1.232 · -31% / 60: 5/7 · 0.961 · -36% / 90: 5/7 · 1.034 · -31% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/7 · 1.107 · -32% / 0.05: 3/7 · 1.143 · -38% / 0.07: 3/7 · 1.244 · -32% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.107 · -38% / 0.06: 3/7 · 1.209 · -35% / 0.08: 2/7 · 1.255 · -32% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 0.975 / OOS 0.827 — `low_vol|lookback=126,top_n=5`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.124 / OOS 4.079 — `low_vol|lookback=126,top_n=5`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.95 / OOS 1.188 — `low_vol|lookback=252,top_n=5`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 1.921 / OOS 4.067 — `low_vol|lookback=252,top_n=5`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.324 / OOS 1.396 — `low_vol|lookback=126,top_n=5`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.365 / OOS 2.076 — `low_vol|lookback=252,top_n=5`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.367 / OOS 3.183 — `low_vol|lookback=126,top_n=10`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.681 / OOS -0.363 — `low_vol|lookback=126,top_n=10`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.215 / OOS -0.12 — `low_vol|lookback=126,top_n=5`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.96 / OOS 2.011 — `low_vol|lookback=126,top_n=5`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.435 / OOS -0.127 — `low_vol|lookback=126,top_n=5`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.248 / OOS -1.297 — `low_vol|lookback=126,top_n=10`

## Best variants (full sample, reference only)
- low_vol|lookback=63,top_n=10: Sharpe 1.296
- low_vol|lookback=252,top_n=5: Sharpe 1.292
- low_vol|lookback=252,top_n=10: Sharpe 1.282
- low_vol|lookback=126,top_n=10: Sharpe 1.249
- low_vol|lookback=126,top_n=5: Sharpe 1.207
- low_vol|lookback=63,top_n=5: Sharpe 1.131

## Current targets / signals
```json
{
 "ARCLK.IS": 0.1,
 "BIMAS.IS": 0.1,
 "ENKAI.IS": 0.1,
 "FROTO.IS": 0.1,
 "GARAN.IS": 0.1,
 "KCHOL.IS": 0.1,
 "SAHOL.IS": 0.1,
 "TCELL.IS": 0.1,
 "OYAKC.IS": 0.1,
 "PGSUS.IS": 0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).