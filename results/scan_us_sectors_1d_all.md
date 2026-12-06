# Scan — us_sectors

- Variants tried: **1469** · global PBO: **0.4** · equal-weight benchmark Sharpe: 0.822 · Reality Check p (best vs benchmark): 0.9933333333333333 · timeframe 1d · runtime 351s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | stoch_reversal+ibs_reversion | 3 | 1.087 | 0.0281 | -0.0226 | 1.034 | 0.475 | 1.086 | 0.849 |
| 2 | wavetrend_reversal | 54 | 1.081 | 0.0211 | -0.0257 | 1.054 | 0.153 | 1.152 | 0.906 |
| 3 | macd_divergence | 4 | 1.042 | 0.0215 | -0.0188 | 0.994 | 0.443 | 1.085 | 0.888 |
| 4 | price_ma+ibs_reversion | 3 | 0.978 | 0.0339 | -0.0399 | 0.951 | 0.911 | 0.736 | 0.356 |
| 5 | macd_divergence+ibs_reversion | 3 | 0.937 | 0.0109 | -0.0224 | 0.906 | 0.967 | 0.96 | 0.751 |
| 6 | frog_in_pan | 4 | 0.914 | 0.1511 | -0.3575 | 0.905 | 0.649 | 0.877 | 0.6 |
| 7 | wavetrend_reversal+ibs_reversion | 3 | 0.913 | 0.0128 | -0.0253 | 0.887 | 0.659 | 1.012 | 0.779 |
| 8 | wavetrend_reversal+stoch_reversal | 3 | 0.889 | 0.019 | -0.0272 | 0.865 | 0.587 | 1.035 | 0.803 |
| 9 | low_vol | 6 | 0.885 | 0.1295 | -0.3198 | 0.881 | 0.651 | 0.873 | 0.57 |
| 10 | breadth_timing | 6 | 0.854 | 0.0857 | -0.1663 | 0.806 | 0.91 | 0.642 | 0.279 |
| 11 | stoch_reversal | 96 | 0.85 | 0.0308 | -0.0362 | 0.79 | 0.314 | 1.052 | 0.831 |
| 12 | inside_bar+ibs_reversion | 3 | 0.849 | 0.0533 | -0.0997 | 0.835 | 0.003 | 0.784 | 0.442 |
| 13 | volume_shock | 4 | 0.841 | 0.1344 | -0.3725 | 0.827 | 0.003 | 0.834 | 0.491 |
| 14 | dual_momentum | 6 | 0.834 | 0.1631 | -0.3152 | 0.823 | 0.482 | 0.798 | 0.483 |
| 15 | usdtry_hedge_switch | 4 | 0.828 | 0.1313 | -0.3634 | 0.828 | 1.0 | 0.854 | 0.492 |
| 16 | max_effect | 4 | 0.814 | 0.1189 | -0.3238 | 0.803 | 0.278 | 0.869 | 0.542 |
| 17 | ml_ridge_rank | 8 | 0.806 | 0.1301 | -0.3621 | 0.795 | 0.167 | 0.789 | 0.469 |
| 18 | xs_momentum | 18 | 0.804 | 0.1291 | -0.3412 | 0.793 | 0.56 | 0.878 | 0.587 |
| 19 | trend_quality | 4 | 0.804 | 0.1294 | -0.346 | 0.796 | 0.228 | 0.84 | 0.521 |
| 20 | vol_managed_momentum | 4 | 0.8 | 0.1032 | -0.2842 | 0.795 | 0.513 | 0.818 | 0.513 |
| 21 | inside_bar+price_ma | 3 | 0.789 | 0.0208 | -0.0512 | 0.772 | 0.385 | 0.817 | 0.491 |
| 22 | macd_divergence+stoch_reversal | 3 | 0.779 | 0.0074 | -0.0178 | 0.752 | 0.57 | 0.718 | 0.421 |
| 23 | ibs_reversion+macd_divergence | 3 | 0.77 | 0.0074 | -0.0226 | 0.702 | 0.601 | 0.585 | 0.139 |
| 24 | betting_against_beta | 4 | 0.766 | 0.11 | -0.3198 | 0.763 | 0.65 | 0.842 | 0.528 |
| 25 | macro_risk_switch | 12 | 0.749 | 0.0582 | -0.1572 | 0.696 | 0.552 | 0.821 | 0.533 |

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
  rule: stoch_reversal
  confirm: ibs_reversion
  confirm_within: [0, 3, 5]
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.087, family PBO 0.475"
- id: S901
  rule: wavetrend_reversal
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.081, family PBO 0.153"
- id: S902
  rule: macd_divergence
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.042, family PBO 0.443"
- id: S903
  rule: price_ma
  confirm: ibs_reversion
  confirm_within: [0, 3, 5]
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.978, family PBO 0.911"
- id: S904
  rule: macd_divergence
  confirm: ibs_reversion
  confirm_within: [0, 3, 5]
  universe: us_sectors
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.937, family PBO 0.967"
```
