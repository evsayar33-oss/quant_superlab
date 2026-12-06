# Scan — sp_megacap

- Variants tried: **1469** · global PBO: **0.445** · equal-weight benchmark Sharpe: 1.329 · Reality Check p (best vs benchmark): 0.18333333333333332 · timeframe 1w · runtime 108s
- Single ideas and two-signal combinations (`A+B` = A confirmed by B): 30 combo families. Every variant's own result is in the matching `_variants.csv`.
- Ranked by walk-forward OOS Sharpe per family. Full-sample DSR is deflated by ALL trials.
- A scan result is a LEAD, not a decision. Register a hypothesis and run the gate.

| # | family | variants | WF OOS Sharpe | OOS CAGR | OOS MaxDD | 2x-cost Sharpe | family PBO | best full Sharpe | DSR(all trials) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | vol_managed_momentum | 4 | 1.504 | 0.1222 | -0.106 | 1.499 | 0.9 | 1.187 | 0.851 |
| 2 | frog_in_pan | 4 | 1.369 | 0.3101 | -0.3152 | 1.365 | 0.96 | 1.13 | 0.787 |
| 3 | strategy:turn_of_month | 9 | 1.322 | 0.1978 | -0.2613 | 1.28 | 0.603 | 1.376 | 0.919 |
| 4 | residual_momentum | 4 | 1.301 | 0.2924 | -0.2807 | 1.294 | 0.915 | 0.994 | 0.611 |
| 5 | usdtry_hedge_switch | 4 | 1.274 | 0.2047 | -0.2613 | 1.274 | 1.0 | 1.376 | 0.919 |
| 6 | xs_momentum | 18 | 1.274 | 0.3445 | -0.4247 | 1.27 | 0.893 | 1.084 | 0.73 |
| 7 | elder_impulse+stochrsi_reversal | 3 | 1.254 | 0.0545 | -0.0452 | 1.233 | 0.79 | 1.179 | 0.83 |
| 8 | idio_vol | 4 | 1.213 | 0.1982 | -0.2742 | 1.206 | 0.047 | 1.225 | 0.862 |
| 9 | ma_timing | 4 | 1.204 | 0.1715 | -0.246 | 1.203 | 0.328 | 1.146 | 0.792 |
| 10 | awesome_zero+elder_impulse | 3 | 1.19 | 0.1088 | -0.1758 | 1.184 | 0.909 | 1.149 | 0.785 |
| 11 | breadth_timing | 6 | 1.18 | 0.1696 | -0.2613 | 1.175 | 0.483 | 1.378 | 0.929 |
| 12 | low_vol | 6 | 1.177 | 0.1686 | -0.2034 | 1.172 | 0.14 | 1.098 | 0.744 |
| 13 | awesome_zero | 4 | 1.173 | 0.1298 | -0.2169 | 1.166 | 0.099 | 1.153 | 0.788 |
| 14 | macd_zero | 6 | 1.171 | 0.1236 | -0.1998 | 1.163 | 0.031 | 1.194 | 0.816 |
| 15 | core_dual_trend_vt_band | 1 | 1.167 | 0.1071 | -0.1414 | 1.14 | nan | 1.212 | 0.83 |
| 16 | core_dual_trend_vt | 1 | 1.166 | 0.1073 | -0.1413 | 1.139 | nan | 1.211 | 0.829 |
| 17 | smc_bos | 8 | 1.164 | 0.1293 | -0.2014 | 1.16 | 0.055 | 1.225 | 0.855 |
| 18 | elder_impulse | 4 | 1.163 | 0.1048 | -0.1059 | 1.129 | 0.161 | 1.169 | 0.798 |
| 19 | core_tsmom_vt | 1 | 1.163 | 0.0995 | -0.1227 | 1.123 | nan | 1.224 | 0.83 |
| 20 | triple_ma | 12 | 1.162 | 0.1203 | -0.1706 | 1.154 | 0.397 | 1.142 | 0.786 |
| 21 | stochrsi_reversal | 18 | 1.161 | 0.0786 | -0.1136 | 1.142 | 0.333 | 1.222 | 0.883 |
| 22 | smc_choch | 6 | 1.156 | 0.107 | -0.1681 | 1.152 | 0.177 | 1.156 | 0.786 |
| 23 | chaikin_osc | 4 | 1.129 | 0.1169 | -0.1829 | 1.112 | 0.252 | 1.167 | 0.798 |
| 24 | smc_bos+elder_impulse | 3 | 1.121 | 0.1198 | -0.1929 | 1.118 | 0.655 | 1.179 | 0.818 |
| 25 | dual_momentum | 6 | 1.12 | 0.333 | -0.5425 | 1.117 | 0.327 | 1.061 | 0.705 |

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
- ml_ridge_rank: no trades / flat returns in every variant
- turn_of_month: no trades / flat returns in every variant
- weekday_long: no trades / flat returns in every variant

> ⚠️ **Zaman makinesi kontrolü önerilir.** Bir tarama sonucu karar değil, adaydır; birçok varyant arasından seçilen sonuçlar ileride çökebilir. Önce `run.py --hypothesis` kapısı, seçim süreci için `Time machine test`. Kural: CLAUDE.md / AGENTS.md.


```yaml
# Suggested hypotheses from the scan (copy into hypotheses/registry.yaml, give real ids)
- id: S900
  strategy: vol_managed_momentum
  universe: sp_megacap
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.504, family PBO 0.9"
- id: S901
  strategy: frog_in_pan
  universe: sp_megacap
  for_system: TODO
  status: active
  note: "scan lead: WF OOS Sharpe 1.369, family PBO 0.96"
```
