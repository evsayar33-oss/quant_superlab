# Scan — bist30

- Variants tried: **1591** · global PBO: **0.08** · equal-weight benchmark Sharpe: 1.237 · Reality Check p (best vs benchmark): 0.05 · timeframe 1w · runtime 122s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | value_sp | 6 | 1.91 | 0.7437 | -0.3469 | 1.902 | 0.625 | 1.658 | 0.974 |
| 2 | small_size | 6 | 1.827 | 0.8217 | -0.3824 | 1.822 | 0.134 | 1.621 | 0.988 |
| 3 | value_momentum | 6 | 1.724 | 0.5892 | -0.3602 | 1.708 | 0.145 | 1.463 | 0.935 |
| 4 | value_ep | 6 | 1.706 | 0.6891 | -0.3689 | 1.697 | 0.29 | 1.594 | 0.962 |
| 5 | value_bp | 6 | 1.661 | 0.6596 | -0.3338 | 1.654 | 0.605 | 1.525 | 0.924 |
| 6 | trend_quality | 4 | 1.615 | 0.5608 | -0.311 | 1.602 | 0.121 | 1.414 | 0.895 |
| 7 | qvm_composite | 18 | 1.59 | 0.5229 | -0.3271 | 1.58 | 0.397 | 1.422 | 0.91 |
| 8 | betting_against_beta | 4 | 1.586 | 0.4483 | -0.2433 | 1.578 | 0.363 | 1.438 | 0.916 |
| 9 | low_leverage | 6 | 1.555 | 0.4785 | -0.2793 | 1.55 | 0.114 | 1.445 | 0.858 |
| 10 | high_52w | 3 | 1.546 | 0.5061 | -0.2442 | 1.487 | 0.825 | 1.335 | 0.829 |
| 11 | post_report_drift | 6 | 1.539 | 0.4692 | -0.323 | 1.516 | 0.6 | 1.408 | 0.838 |
| 12 | core_tsmom_vt | 1 | 1.507 | 0.2545 | -0.1591 | 1.418 | nan | 1.3 | 0.698 |
| 13 | residual_momentum | 4 | 1.481 | 0.4657 | -0.3433 | 1.468 | 0.585 | 1.213 | 0.687 |
| 14 | ma_timing | 4 | 1.477 | 0.3764 | -0.2502 | 1.473 | 0.185 | 1.243 | 0.728 |
| 15 | rsi_rotation | 24 | 1.459 | 0.5591 | -0.4087 | 1.335 | 0.011 | 1.497 | 0.922 |
| 16 | high_52w_break+elder_impulse | 3 | 1.454 | 0.2869 | -0.1979 | 1.449 | 0.617 | 1.197 | 0.673 |
| 17 | max_effect | 4 | 1.449 | 0.4387 | -0.2996 | 1.418 | 0.499 | 1.293 | 0.757 |
| 18 | vol_managed_momentum | 4 | 1.433 | 0.1222 | -0.0981 | 1.418 | 0.465 | 1.318 | 0.825 |
| 19 | chaikin_osc | 4 | 1.432 | 0.26 | -0.1869 | 1.385 | 0.936 | 1.227 | 0.635 |
| 20 | strategy:turn_of_month | 9 | 1.424 | 0.4187 | -0.3033 | 1.376 | 0.629 | 1.325 | 0.684 |
| 21 | dual_momentum | 6 | 1.417 | 0.6088 | -0.4156 | 1.407 | 0.654 | 1.277 | 0.769 |
| 22 | piotroski_f | 6 | 1.41 | 0.4251 | -0.2631 | 1.395 | 0.003 | 1.255 | 0.619 |
| 23 | elder_impulse | 4 | 1.397 | 0.2636 | -0.2119 | 1.337 | 0.949 | 1.143 | 0.531 |
| 24 | high_52w_break+chaikin_osc | 3 | 1.391 | 0.1646 | -0.1339 | 1.387 | 0.942 | 1.134 | 0.577 |
| 25 | quality_lowvol | 2 | 1.386 | 0.4075 | -0.277 | 1.372 | 0.73 | 1.153 | 0.603 |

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
- halloween: no trades / flat returns in every variant
- ml_ridge_rank: no trades / flat returns in every variant
- turn_of_month: no trades / flat returns in every variant
- weekday_long: no trades / flat returns in every variant

> ⚠️ **Zaman makinesi kontrolü önerilir.** Bir tarama sonucu karar değil, adaydır; birçok varyant arasından seçilen sonuçlar ileride çökebilir. Önce `run.py --hypothesis` kapısı, seçim süreci için `Time machine test`. Kural: CLAUDE.md / AGENTS.md.


```yaml
# Suggested hypotheses from the scan (copy into hypotheses/registry.yaml, give real ids)
- id: S900
  strategy: value_sp
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.91, family PBO 0.625"
- id: S901
  strategy: small_size
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.827, family PBO 0.134"
- id: S902
  strategy: value_momentum
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.724, family PBO 0.145"
- id: S903
  strategy: value_ep
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.706, family PBO 0.29"
- id: S904
  strategy: value_bp
  universe: bist30
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.661, family PBO 0.605"
```
