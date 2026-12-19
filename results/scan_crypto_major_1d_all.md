# Scan — crypto_major

- Variants tried: **1469** · global PBO: **0.131** · equal-weight benchmark Sharpe: 0.803 · Reality Check p (best vs benchmark): 0.9133333333333333 · timeframe 1d · runtime 406s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | atr_breakout+chop_switch | 3 | 1.205 | 0.1451 | -0.1512 | 1.173 | 0.439 | 1.552 | 0.239 |
| 2 | atr_breakout+keltner_breakout | 3 | 1.142 | 0.1524 | -0.1437 | 1.106 | 0.935 | 1.585 | 0.264 |
| 3 | atr_breakout+rsi_midline | 3 | 1.07 | 0.1689 | -0.2232 | 1.01 | 0.377 | 1.752 | 0.443 |
| 4 | atr_breakout+ichimoku_cloud | 3 | 1.06 | 0.0991 | -0.1072 | 1.023 | 0.352 | 1.218 | 0.049 |
| 5 | bollinger_breakout+keltner_breakout | 3 | 0.985 | 0.1408 | -0.1396 | 0.96 | 0.783 | 1.767 | 0.42 |
| 6 | keltner_breakout+bollinger_breakout | 3 | 0.973 | 0.1421 | -0.171 | 0.949 | 0.166 | 1.757 | 0.389 |
| 7 | chop_switch+atr_breakout | 3 | 0.925 | 0.1546 | -0.2139 | 0.901 | 0.892 | 1.606 | 0.285 |
| 8 | chop_switch+keltner_breakout | 3 | 0.907 | 0.1564 | -0.2055 | 0.88 | 0.015 | 1.579 | 0.239 |
| 9 | keltner_breakout+atr_breakout | 3 | 0.89 | 0.1571 | -0.2299 | 0.866 | 0.52 | 1.608 | 0.265 |
| 10 | chop_switch | 2 | 0.86 | 0.16 | -0.2426 | 0.829 | 0.225 | 1.647 | 0.321 |
| 11 | atr_breakout+bollinger_breakout | 3 | 0.859 | 0.1118 | -0.1507 | 0.812 | 0.957 | 1.637 | 0.335 |
| 12 | chop_switch+ichimoku_cloud | 3 | 0.845 | 0.0934 | -0.1325 | 0.818 | 0.941 | 1.333 | 0.092 |
| 13 | bollinger_breakout+chop_switch | 3 | 0.842 | 0.1082 | -0.1611 | 0.819 | 0.781 | 1.593 | 0.318 |
| 14 | chop_switch+bollinger_breakout | 3 | 0.836 | 0.1353 | -0.2073 | 0.81 | 0.944 | 1.617 | 0.329 |
| 15 | keltner_breakout+rsi_midline | 3 | 0.827 | 0.1311 | -0.2211 | 0.801 | 0.233 | 1.471 | 0.117 |
| 16 | chop_switch+rsi_midline | 3 | 0.811 | 0.134 | -0.2332 | 0.784 | 0.395 | 1.473 | 0.193 |
| 17 | keltner_breakout+chop_switch | 3 | 0.804 | 0.1279 | -0.221 | 0.778 | 0.178 | 1.464 | 0.165 |
| 18 | ichimoku_cloud+chop_switch | 3 | 0.798 | 0.0885 | -0.1234 | 0.779 | 0.387 | 1.196 | 0.068 |
| 19 | rsi_midline+atr_breakout | 3 | 0.771 | 0.1224 | -0.2433 | 0.725 | 0.968 | 1.479 | 0.166 |
| 20 | keltner_breakout | 12 | 0.77 | 0.1519 | -0.2226 | 0.74 | 0.319 | 1.619 | 0.237 |
| 21 | ichimoku_cloud+bollinger_breakout | 3 | 0.736 | 0.0879 | -0.1277 | 0.71 | 0.953 | 1.223 | 0.055 |
| 22 | keltner_breakout+ichimoku_cloud | 3 | 0.685 | 0.0639 | -0.1527 | 0.659 | 0.701 | 1.196 | 0.043 |
| 23 | atr_breakout | 12 | 0.657 | 0.0959 | -0.2288 | 0.594 | 0.494 | 1.617 | 0.285 |
| 24 | bollinger_breakout | 12 | 0.656 | 0.1218 | -0.2848 | 0.617 | 0.445 | 1.608 | 0.265 |
| 25 | rsi_midline+ichimoku_cloud | 3 | 0.627 | 0.0747 | -0.1964 | 0.582 | 0.444 | 1.243 | 0.056 |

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
  rule: atr_breakout
  confirm: chop_switch
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.205, family PBO 0.439"
- id: S901
  rule: atr_breakout
  confirm: keltner_breakout
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.142, family PBO 0.935"
- id: S902
  rule: atr_breakout
  confirm: rsi_midline
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.07, family PBO 0.377"
- id: S903
  rule: atr_breakout
  confirm: ichimoku_cloud
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 1.06, family PBO 0.352"
- id: S904
  rule: bollinger_breakout
  confirm: keltner_breakout
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.985, family PBO 0.783"
```
