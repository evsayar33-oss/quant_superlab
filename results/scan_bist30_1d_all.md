# Scan — bist30

- Variants tried: **1591** · global PBO: **0.013** · equal-weight benchmark Sharpe: 1.273 · Reality Check p (best vs benchmark): 0.0 · timeframe 1d · runtime 542s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | qvm_composite | 18 | 1.913 | 0.73 | -0.4461 | 1.891 | 0.216 | 1.702 | 0.865 |
| 2 | value_sp | 6 | 1.902 | 0.678 | -0.3833 | 1.89 | 0.649 | 1.734 | 0.838 |
| 3 | vol_managed_momentum | 4 | 1.875 | 0.3162 | -0.1602 | 1.836 | 0.218 | 1.644 | 0.806 |
| 4 | small_size | 6 | 1.792 | 0.7161 | -0.4094 | 1.787 | 0.185 | 1.678 | 0.865 |
| 5 | value_momentum | 6 | 1.783 | 0.6407 | -0.3894 | 1.755 | 0.243 | 1.541 | 0.689 |
| 6 | value_ep | 6 | 1.745 | 0.6603 | -0.3942 | 1.736 | 0.566 | 1.599 | 0.712 |
| 7 | frog_in_pan | 4 | 1.74 | 0.5776 | -0.3121 | 1.697 | 0.829 | 1.542 | 0.611 |
| 8 | xs_momentum | 18 | 1.71 | 0.682 | -0.4394 | 1.669 | 0.53 | 1.643 | 0.772 |
| 9 | value_bp | 6 | 1.667 | 0.6076 | -0.3574 | 1.659 | 0.592 | 1.567 | 0.628 |
| 10 | betting_against_beta | 4 | 1.643 | 0.4574 | -0.3269 | 1.622 | 0.839 | 1.514 | 0.553 |
| 11 | low_leverage | 6 | 1.584 | 0.4852 | -0.2939 | 1.579 | 0.14 | 1.449 | 0.445 |
| 12 | residual_momentum | 4 | 1.579 | 0.5229 | -0.3289 | 1.538 | 0.935 | 1.516 | 0.6 |
| 13 | trend_quality | 4 | 1.576 | 0.5461 | -0.3583 | 1.528 | 0.045 | 1.535 | 0.601 |
| 14 | dual_momentum | 6 | 1.56 | 0.7034 | -0.4526 | 1.522 | 0.527 | 1.555 | 0.707 |
| 15 | core_tsmom_vt | 1 | 1.539 | 0.246 | -0.1836 | 1.341 | nan | 1.291 | 0.224 |
| 16 | high_52w | 3 | 1.528 | 0.4724 | -0.3271 | 1.445 | 0.342 | 1.447 | 0.455 |
| 17 | aroon_cross+smc_choch | 3 | 1.525 | 0.1362 | -0.1482 | 1.452 | 0.334 | 1.324 | 0.333 |
| 18 | piotroski_f | 6 | 1.52 | 0.4613 | -0.3738 | 1.5 | 0.152 | 1.401 | 0.383 |
| 19 | ml_ridge_rank | 8 | 1.507 | 0.5085 | -0.379 | 1.436 | 0.256 | 1.375 | 0.443 |
| 20 | smc_choch | 6 | 1.502 | 0.1932 | -0.1828 | 1.434 | 0.728 | 1.187 | 0.176 |
| 21 | rsi_midline+obv_trend | 3 | 1.491 | 0.1248 | -0.1363 | 1.306 | 0.452 | 1.258 | 0.277 |
| 22 | donchian_breakout+smc_bos | 3 | 1.466 | 0.2211 | -0.2122 | 1.406 | 0.779 | 1.234 | 0.234 |
| 23 | core_dual_trend_vt_band | 1 | 1.46 | 0.2495 | -0.2086 | 1.332 | nan | 1.246 | 0.188 |
| 24 | obv_trend | 8 | 1.458 | 0.2368 | -0.1937 | 1.332 | 0.21 | 1.228 | 0.19 |
| 25 | aroon_cross+smc_bos | 3 | 1.455 | 0.1629 | -0.1683 | 1.374 | 0.093 | 1.278 | 0.268 |

## Skipped / failed families
- value_cfp: fundamental field 'cfp' unavailable or coverage too low
- low_accruals: fundamental field 'accruals' unavailable or coverage too low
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
  strategy: qvm_composite
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.913, family PBO 0.216"
- id: S901
  strategy: value_sp
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.902, family PBO 0.649"
- id: S902
  strategy: vol_managed_momentum
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.875, family PBO 0.218"
- id: S903
  strategy: small_size
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.792, family PBO 0.185"
- id: S904
  strategy: value_momentum
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.783, family PBO 0.243"
```
