# Scan — us_sectors

- Variants tried: **1469** · global PBO: **0.491** · equal-weight benchmark Sharpe: 0.841 · Reality Check p (best vs benchmark): 1.0 · timeframe 1w · runtime 127s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | pivot_bounce | 6 | 0.992 | 0.0355 | -0.0352 | 0.918 | 0.343 | 0.859 | 0.784 |
| 2 | mfi_reversal | 18 | 0.988 | 0.0269 | -0.0555 | 0.97 | 0.129 | 0.932 | 0.857 |
| 3 | pivot_bounce+stochrsi_reversal | 3 | 0.986 | 0.0138 | -0.0131 | 0.97 | 0.0 | 0.921 | 0.933 |
| 4 | smc_liquidity_sweep+mfi_reversal | 3 | 0.961 | 0.0149 | -0.0523 | 0.946 | 0.895 | 0.822 | 0.714 |
| 5 | stochrsi_reversal | 18 | 0.94 | 0.0613 | -0.1026 | 0.925 | 0.449 | 0.956 | 0.865 |
| 6 | smc_liquidity_sweep+stochrsi_reversal | 3 | 0.923 | 0.0203 | -0.0361 | 0.903 | 0.831 | 0.974 | 0.91 |
| 7 | coppock_turn | 4 | 0.917 | 0.0333 | -0.0721 | 0.913 | 0.536 | 0.702 | 0.537 |
| 8 | mfi_reversal+stochrsi_reversal | 3 | 0.913 | 0.0139 | -0.0329 | 0.896 | 0.577 | 0.821 | 0.749 |
| 9 | strategy:turn_of_month | 9 | 0.881 | 0.1294 | -0.3391 | 0.847 | 0.863 | 0.875 | 0.723 |
| 10 | max_effect | 4 | 0.846 | 0.1243 | -0.3252 | 0.838 | 0.555 | 0.882 | 0.762 |
| 11 | rsi_reversion | 12 | 0.827 | 0.0355 | -0.0783 | 0.794 | 0.656 | 0.701 | 0.536 |
| 12 | vol_managed_momentum | 4 | 0.825 | 0.0532 | -0.129 | 0.822 | 0.363 | 0.724 | 0.566 |
| 13 | stochrsi_reversal+mfi_reversal | 3 | 0.814 | 0.0214 | -0.0831 | 0.798 | 0.61 | 0.883 | 0.821 |
| 14 | usdtry_hedge_switch | 4 | 0.81 | 0.1254 | -0.3391 | 0.81 | 1.0 | 0.875 | 0.723 |
| 15 | betting_against_beta | 4 | 0.809 | 0.118 | -0.2937 | 0.809 | 0.598 | 0.8 | 0.674 |
| 16 | supertrend_flip | 10 | 0.794 | 0.0678 | -0.1261 | 0.788 | 0.071 | 0.894 | 0.759 |
| 17 | low_vol | 6 | 0.789 | 0.1151 | -0.2937 | 0.787 | 0.466 | 0.899 | 0.793 |
| 18 | smc_liquidity_sweep | 6 | 0.783 | 0.0357 | -0.1111 | 0.758 | 0.0 | 0.904 | 0.808 |
| 19 | idio_vol | 4 | 0.768 | 0.1205 | -0.3222 | 0.767 | 0.562 | 0.867 | 0.763 |
| 20 | trend_quality | 4 | 0.755 | 0.1188 | -0.3436 | 0.752 | 0.132 | 0.807 | 0.683 |
| 21 | ts_momentum | 6 | 0.752 | 0.0273 | -0.0716 | 0.749 | 0.768 | 0.608 | 0.401 |
| 22 | coppock_turn+smc_liquidity_sweep | 3 | 0.749 | 0.013 | -0.0327 | 0.747 | 0.386 | 0.638 | 0.438 |
| 23 | coppock_turn+mfi_reversal | 3 | 0.745 | 0.0128 | -0.0271 | 0.743 | 0.233 | 0.723 | 0.571 |
| 24 | st_reversal | 6 | 0.741 | 0.128 | -0.4449 | 0.69 | 0.545 | 0.824 | 0.647 |
| 25 | volume_shock | 4 | 0.734 | 0.1166 | -0.3461 | 0.72 | 0.532 | 0.839 | 0.693 |

## Skipped / failed families
- dxy_metal_switch: macro series DX-Y.NYB unavailable
- real_yield_switch: macro series TIP unavailable
- gold_silver_ratio: macro series GC=F unavailable
- copper_gold_rotation: macro series HG=F unavailable
- cot_contrarian: COT positioning unavailable for this universe
- cot_commercial_follow: COT positioning unavailable for this universe
- cot_commercial: no trades / flat returns in every variant
- cot_extreme: no trades / flat returns in every variant
- funding_extreme: no trades / flat returns in every variant
- halloween: no trades / flat returns in every variant
- mfi_reversal+supertrend_flip: no trades / flat returns in every variant
- ml_ridge_rank: no trades / flat returns in every variant
- turn_of_month: no trades / flat returns in every variant
- weekday_long: no trades / flat returns in every variant

> ⚠️ **Zaman makinesi kontrolü önerilir.** Bir tarama sonucu karar değil, adaydır; birçok varyant arasından seçilen sonuçlar ileride çökebilir. Önce `run.py --hypothesis` kapısı, seçim süreci için `Time machine test`. Kural: CLAUDE.md / AGENTS.md.


```yaml
# Suggested hypotheses from the scan (copy into hypotheses/registry.yaml, give real ids)
- id: S900
  rule: pivot_bounce
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.992, family PBO 0.343"
- id: S901
  rule: mfi_reversal
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.988, family PBO 0.129"
- id: S902
  rule: pivot_bounce
  confirm: stochrsi_reversal
  confirm_within: [0, 3, 5]
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.986, family PBO 0.0"
- id: S903
  rule: smc_liquidity_sweep
  confirm: mfi_reversal
  confirm_within: [0, 3, 5]
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.961, family PBO 0.895"
- id: S904
  rule: stochrsi_reversal
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.94, family PBO 0.449"
```
