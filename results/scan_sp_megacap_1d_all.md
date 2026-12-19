# Scan — sp_megacap

- Variants tried: **1469** · global PBO: **0.525** · equal-weight benchmark Sharpe: 1.263 · Reality Check p (best vs benchmark): 0.0033333333333333335 · timeframe 1d · runtime 429s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | macro_risk_switch | 12 | 1.297 | 0.1235 | -0.161 | 1.24 | 0.438 | 1.433 | 0.953 |
| 2 | trend_quality | 4 | 1.264 | 0.2675 | -0.2761 | 1.237 | 0.136 | 1.313 | 0.899 |
| 3 | mom_acceleration | 2 | 1.263 | 0.2468 | -0.2549 | 1.236 | 0.796 | 1.192 | 0.796 |
| 4 | usdtry_hedge_switch | 4 | 1.241 | 0.2116 | -0.279 | 1.241 | 1.0 | 1.307 | 0.837 |
| 5 | inside_bar | 4 | 1.24 | 0.1089 | -0.1237 | 1.222 | 0.0 | 1.209 | 0.804 |
| 6 | core_tsmom_vt | 1 | 1.235 | 0.1035 | -0.122 | 1.148 | nan | 1.224 | 0.796 |
| 7 | frog_in_pan | 4 | 1.228 | 0.2609 | -0.2808 | 1.21 | 0.694 | 1.198 | 0.768 |
| 8 | core_dual_trend_vt | 1 | 1.22 | 0.11 | -0.1513 | 1.165 | nan | 1.196 | 0.763 |
| 9 | macd_zero | 6 | 1.214 | 0.0935 | -0.1018 | 1.154 | 0.27 | 1.145 | 0.7 |
| 10 | core_dual_trend_vt_band | 1 | 1.213 | 0.1087 | -0.1522 | 1.158 | nan | 1.19 | 0.757 |
| 11 | triple_ma+ichimoku_cloud | 3 | 1.202 | 0.0498 | -0.0566 | 1.182 | 0.052 | 1.159 | 0.702 |
| 12 | residual_momentum | 4 | 1.2 | 0.2534 | -0.314 | 1.183 | 0.984 | 1.091 | 0.665 |
| 13 | ibs_reversion+smc_bos | 3 | 1.18 | 0.0315 | -0.0493 | 0.897 | 0.859 | 1.224 | 0.675 |
| 14 | inside_bar+ibs_reversion | 3 | 1.176 | 0.0883 | -0.121 | 1.162 | 0.086 | 1.168 | 0.76 |
| 15 | triple_ma | 12 | 1.175 | 0.0854 | -0.1125 | 1.129 | 0.301 | 1.136 | 0.67 |
| 16 | ichimoku_cloud | 6 | 1.174 | 0.0631 | -0.0659 | 1.107 | 0.838 | 1.025 | 0.559 |
| 17 | ml_ridge_rank | 8 | 1.167 | 0.2669 | -0.2659 | 1.148 | 0.098 | 1.095 | 0.681 |
| 18 | xs_momentum | 18 | 1.156 | 0.3028 | -0.2632 | 1.144 | 0.761 | 1.194 | 0.763 |
| 19 | ibs_reversion | 12 | 1.139 | 0.1045 | -0.1756 | 0.893 | 0.491 | 1.247 | 0.783 |
| 20 | breadth_timing | 6 | 1.125 | 0.1251 | -0.1992 | 1.067 | 0.816 | 1.228 | 0.788 |
| 21 | macd_zero+smc_bos | 3 | 1.124 | 0.0431 | -0.0549 | 1.08 | 0.815 | 1.223 | 0.789 |
| 22 | smc_bos | 8 | 1.104 | 0.0854 | -0.1201 | 1.059 | 0.618 | 1.141 | 0.634 |
| 23 | high_52w | 3 | 1.102 | 0.1932 | -0.2325 | 1.065 | 0.464 | 1.057 | 0.566 |
| 24 | vol_managed_momentum | 4 | 1.089 | 0.1568 | -0.1918 | 1.075 | 0.923 | 1.104 | 0.692 |
| 25 | ichimoku_cloud+smc_bos | 3 | 1.087 | 0.0335 | -0.0553 | 1.018 | 0.894 | 0.98 | 0.504 |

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
  strategy: macro_risk_switch
  universe: sp_megacap
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.297, family PBO 0.438"
- id: S901
  strategy: trend_quality
  universe: sp_megacap
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.264, family PBO 0.136"
```
