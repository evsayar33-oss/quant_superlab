# Scan — global_assets

- Variants tried: **1469** · global PBO: **0.557** · equal-weight benchmark Sharpe: 0.717 · Reality Check p (best vs benchmark): 0.6766666666666666 · timeframe 1d · runtime 263s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | inside_bar+awesome_zero | 3 | 0.952 | 0.0325 | -0.0578 | 0.94 | 0.784 | 0.848 | 0.552 |
| 2 | betting_against_beta | 4 | 0.944 | 0.0927 | -0.1889 | 0.943 | 0.579 | 0.724 | 0.324 |
| 3 | breadth_timing | 6 | 0.941 | 0.0763 | -0.1066 | 0.896 | 0.092 | 0.761 | 0.434 |
| 4 | awesome_zero+engulfing | 3 | 0.929 | 0.0221 | -0.0362 | 0.902 | 0.257 | 0.921 | 0.623 |
| 5 | idio_vol | 4 | 0.907 | 0.1111 | -0.2308 | 0.899 | 0.476 | 0.781 | 0.428 |
| 6 | inside_bar+macd_zero | 3 | 0.9 | 0.0353 | -0.0578 | 0.887 | 0.101 | 0.828 | 0.535 |
| 7 | macro_risk_switch | 12 | 0.866 | 0.061 | -0.1212 | 0.812 | 0.242 | 0.618 | 0.224 |
| 8 | low_vol | 6 | 0.863 | 0.084 | -0.2223 | 0.855 | 0.711 | 0.724 | 0.324 |
| 9 | usdtry_hedge_switch | 4 | 0.851 | 0.0988 | -0.2308 | 0.851 | 1.0 | 0.751 | 0.324 |
| 10 | frog_in_pan | 4 | 0.846 | 0.1108 | -0.2308 | 0.834 | 0.37 | 0.824 | 0.49 |
| 11 | macd_zero | 6 | 0.845 | 0.0485 | -0.0876 | 0.781 | 0.526 | 0.789 | 0.427 |
| 12 | core_tsmom_vt | 1 | 0.839 | 0.052 | -0.0923 | 0.723 | nan | 0.702 | 0.329 |
| 13 | mom_acceleration | 2 | 0.835 | 0.0984 | -0.2566 | 0.825 | 0.552 | 0.69 | 0.319 |
| 14 | dual_momentum | 6 | 0.83 | 0.1186 | -0.2768 | 0.814 | 0.103 | 0.946 | 0.662 |
| 15 | max_effect | 4 | 0.823 | 0.083 | -0.2215 | 0.802 | 0.94 | 0.727 | 0.324 |
| 16 | ts_momentum | 6 | 0.822 | 0.051 | -0.131 | 0.802 | 0.825 | 0.717 | 0.336 |
| 17 | inside_bar+high_52w_break | 3 | 0.819 | 0.0381 | -0.0617 | 0.81 | 0.87 | 0.768 | 0.432 |
| 18 | trend_quality | 4 | 0.804 | 0.105 | -0.2443 | 0.787 | 0.542 | 0.804 | 0.479 |
| 19 | seasonality_same_month | 4 | 0.794 | 0.0934 | -0.2308 | 0.78 | 0.193 | 0.642 | 0.257 |
| 20 | inside_bar | 4 | 0.78 | 0.0443 | -0.066 | 0.747 | 0.055 | 0.801 | 0.474 |
| 21 | ml_ridge_rank | 8 | 0.78 | 0.0952 | -0.2308 | 0.774 | 0.071 | 0.722 | 0.364 |
| 22 | core_dual_trend_vt | 1 | 0.772 | 0.0522 | -0.1075 | 0.698 | nan | 0.72 | 0.36 |
| 23 | core_dual_trend_vt_band | 1 | 0.772 | 0.052 | -0.1069 | 0.697 | nan | 0.719 | 0.359 |
| 24 | high_52w | 3 | 0.767 | 0.0889 | -0.2308 | 0.746 | 0.089 | 0.905 | 0.625 |
| 25 | inside_bar+engulfing | 3 | 0.751 | 0.0232 | -0.0642 | 0.738 | 0.918 | 0.745 | 0.395 |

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

> ⚠️ **Zaman makinesi kontrolü önerilir.** Bir tarama sonucu karar değil, adaydır; birçok varyant arasından seçilen sonuçlar ileride çökebilir. Önce `run.py --hypothesis` kapısı, seçim süreci için `Time machine test`. Kural: CLAUDE.md / AGENTS.md.


```yaml
# Suggested hypotheses from the scan (copy into hypotheses/registry.yaml, give real ids)
- id: S900
  rule: inside_bar
  confirm: awesome_zero
  confirm_within: [0, 3, 5]
  universe: global_assets
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.952, family PBO 0.784"
- id: S901
  strategy: betting_against_beta
  universe: global_assets
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 0.944, family PBO 0.579"
- id: S902
  strategy: breadth_timing
  universe: global_assets
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 0.941, family PBO 0.092"
- id: S903
  rule: awesome_zero
  confirm: engulfing
  confirm_within: [0, 3, 5]
  universe: global_assets
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.929, family PBO 0.257"
- id: S904
  strategy: idio_vol
  universe: global_assets
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 0.907, family PBO 0.476"
```
