# Scan — crypto_major

- Variants tried: **1469** · global PBO: **0.336** · equal-weight benchmark Sharpe: 0.807 · Reality Check p (best vs benchmark): 0.45 · timeframe 1w · runtime 91s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | heikin_ashi+elder_impulse | 3 | 0.811 | 0.1743 | -0.2435 | 0.792 | 0.976 | 1.121 | 0.434 |
| 2 | elder_impulse+hammer_star | 3 | 0.77 | 0.0313 | -0.0484 | 0.763 | 0.135 | 0.536 | 0.022 |
| 3 | hammer_star | 4 | 0.692 | 0.0496 | -0.0517 | 0.676 | 0.559 | 0.555 | 0.001 |
| 4 | supertrend_flip+psar_flip | 3 | 0.66 | 0.1008 | -0.233 | 0.655 | 0.813 | 0.924 | 0.092 |
| 5 | heikin_ashi | 6 | 0.658 | 0.2062 | -0.4587 | 0.627 | 0.008 | 1.265 | 0.547 |
| 6 | cci_breakout+heikin_ashi | 3 | 0.591 | 0.1536 | -0.3786 | 0.582 | 0.556 | 1.041 | 0.282 |
| 7 | psar_flip+heikin_ashi | 3 | 0.572 | 0.1466 | -0.3961 | 0.566 | 0.771 | 1.003 | 0.23 |
| 8 | supertrend_flip+heikin_ashi | 3 | 0.569 | 0.1461 | -0.3797 | 0.564 | 0.523 | 0.996 | 0.201 |
| 9 | psar_flip+cci_breakout | 3 | 0.556 | 0.1119 | -0.3299 | 0.55 | 0.643 | 0.901 | 0.155 |
| 10 | cci_breakout+elder_impulse | 3 | 0.526 | 0.129 | -0.4082 | 0.516 | 0.617 | 0.881 | 0.137 |
| 11 | psar_flip | 6 | 0.517 | 0.1273 | -0.4628 | 0.508 | 0.074 | 1.071 | 0.264 |
| 12 | psar_flip+elder_impulse | 3 | 0.505 | 0.1228 | -0.462 | 0.499 | 0.59 | 0.853 | 0.124 |
| 13 | supertrend_flip+elder_impulse | 3 | 0.502 | 0.1243 | -0.4178 | 0.496 | 0.842 | 0.87 | 0.137 |
| 14 | supertrend_flip | 10 | 0.499 | 0.1249 | -0.435 | 0.493 | 0.041 | 1.014 | 0.231 |
| 15 | hammer_star+heikin_ashi | 3 | 0.499 | 0.0062 | -0.0125 | 0.486 | 0.923 | 0.563 | 0.002 |
| 16 | cci_breakout | 12 | 0.492 | 0.1145 | -0.4769 | 0.483 | 0.066 | 1.0 | 0.241 |
| 17 | macro_risk_switch | 12 | 0.489 | 0.1303 | -0.6118 | 0.485 | 0.054 | 0.96 | 0.232 |
| 18 | elder_impulse+heikin_ashi | 3 | 0.459 | 0.1011 | -0.4881 | 0.446 | 0.877 | 0.984 | 0.215 |
| 19 | elder_impulse | 4 | 0.453 | 0.1105 | -0.5746 | 0.438 | 0.011 | 1.005 | 0.285 |
| 20 | supertrend_flip+cci_breakout | 3 | 0.441 | 0.0864 | -0.3699 | 0.435 | 0.365 | 0.894 | 0.136 |
| 21 | roc_breakout | 30 | 0.437 | 0.0959 | -0.4703 | 0.426 | 0.139 | 0.96 | 0.215 |
| 22 | vwap_cross | 6 | 0.434 | 0.101 | -0.5743 | 0.417 | 0.027 | 1.044 | 0.294 |
| 23 | chaikin_osc | 4 | 0.392 | 0.0812 | -0.5353 | 0.378 | 0.075 | 1.069 | 0.308 |
| 24 | hammer_star+elder_impulse | 3 | 0.381 | 0.0046 | -0.0125 | 0.371 | 0.741 | 0.423 | 0.0 |
| 25 | heikin_ashi+psar_flip | 3 | 0.379 | 0.0155 | -0.0626 | 0.369 | 0.704 | 0.733 | 0.006 |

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
- gap_fade: no trades / flat returns in every variant
- halloween: no trades / flat returns in every variant
- hammer_star+cci_breakout: no trades / flat returns in every variant
- hammer_star+supertrend_flip: no trades / flat returns in every variant
- ml_ridge_rank: no trades / flat returns in every variant
- weekday_long: no trades / flat returns in every variant

> ⚠️ **Zaman makinesi kontrolü önerilir.** Bir tarama sonucu karar değil, adaydır; birçok varyant arasından seçilen sonuçlar ileride çökebilir. Önce `run.py --hypothesis` kapısı, seçim süreci için `Time machine test`. Kural: CLAUDE.md / AGENTS.md.


```yaml
# Suggested hypotheses from the scan (copy into hypotheses/registry.yaml, give real ids)
- id: S900
  rule: heikin_ashi
  confirm: elder_impulse
  confirm_within: [0, 3, 5]
  universe: crypto_major
  for_system: TODO
  status: active
  filters: [none, trend_sma200, regime_bench200]
  side: long
  note: "scan lead: WF OOS Sharpe 0.811, family PBO 0.976"
```
