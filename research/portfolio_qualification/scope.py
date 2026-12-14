"""Small honest scope receipts. Source files are not completed research trials.

Each repository retains its native researchers and evidence. Only path presence
and content hashes are recorded here. No raw data leaves the source checkout.
Missing research dimensions remain explicit debt, not pass or failed alpha.
"""
from pathlib import Path
import hashlib

AXES = ("technical", "fundamental_event", "calculation", "direction",
        "trade_rules", "combinations", "independent_validation", "capacity")
# Evidence of implementation only, deliberately separate from performance.
PROFILES = {
 "bist_scanner": (None,"fsi_sources.py","fsi_discovery.py","fsi_engine.py","fsi_exit.py","fsi_synthesis.py","fsi_validation.py"),
 "US_SCANNER": (None,"sec_source.py","fsi_discovery.py","fsi_engine.py","fsi_exit.py","fsi_synthesis.py","fsi_validation.py"),
 "temel_islem": ("research_context.py","fundamental.py","research_matrix.py","prospective.py","exit_policy_research.py","research_matrix.py","evidence_audit.py"),
 "quant_superlab": ("lab/indicators.py","lab/fundamentals.py","lab/factor_expansion.py","lab/full_grid.py","lab/trade_engine.py","lab/synthesis.py","lab/strict_oos.py"),
 "eaverse": ("eaverse/indicator_bank.py","eaverse/extended_flow.py","eaverse/parameter_grid.py","eaverse/coverage_forward.py","eaverse/research.py","eaverse/joint_grid.py","eaverse/coverage_forward.py"),
 "early_accumulation_radar": ("research_v4/v18_adaptive.py","research_v4/v18_flow_synthesis.py","research_v4/v18_adaptive.py","research_v4/v18_strategy_coverage.py","research_v4/v18_adaptive.py","research_v4/v18_strategy_coverage.py","research_v4/v18_strategy_forward.py"),
 "bist_orderflow_quant": ("short_history_research.py","fundamentals_hist.py","factors.py","short_history_research.py","research/price_breakout_paper.py","strategy_lab.py","research/pit_evidence.py"),
 "h054_spot_bot": ("research/regime_band30/costed_factors.py",None,"research/regime_band30/costed_factors.py","research/regime_band30/independent_marks.py","research/regime_band30/paper.py","research/regime_band30/costed_factors.py","research/regime_band30/independent_marks.py"),
 "tier1_quant_terminal": ("component_research.py","macro_regime_engine.py","challenger_higher_order.py","direction_research.py","trade_plan.py","challenger_synthesis.py","independent_audit.py"),
 "global_capital_radar": ("price_context.py","macro_sources.py","adaptive_flow.py","adaptive_flow.py","independent_forward.py","adaptive_flow.py","independent_forward.py"),
 "temel_eaverse": ("fusion_cross.py","fusion.py","fusion.py","fusion_cross.py","fusion_forward.py","fusion_cross.py","fusion_coverage.py"),
 "federal-incentive-radar": ("src/radar/alpha_discovery.py","src/radar/event_feed.py","src/radar/alpha_discovery.py",None,"src/radar/alpha_discovery.py","src/radar/alpha_discovery.py","src/radar/alpha_discovery.py"),
 "islem_onerisi_alarmi": ("ictlab/prospective_rules.py",None,"ictlab/prospective_rules.py","ictlab/prospective_rules.py","ictlab/research.py","ictlab/prospective_rules.py","ictlab/prospective_collector.py"),
 "us_f1_bot": ("signals.py",None,"signals.py",None,"engine.py","research_next/concentration_sweep.py","research_next/concentration_sweep.py"),
}

def inspect(repo, root):
    root = Path(root)
    if repo not in PROFILES:
        raise ValueError("unregistered native research profile")
    axes={}
    for axis, path in zip(AXES, (*PROFILES[repo], "scripts/repo_guardian.py")):
        present=bool(path and (root/path).is_file() and not (root/path).is_symlink())
        record={"paths":[path] if path else [],
                "status":"IMPLEMENTATION_PRESENT_NOT_TEST_PROOF" if present else "UNKNOWN_OR_UNREGISTERED_NATIVE_AXIS",
                "completed_trials":None}
        if repo in ("bist_scanner","US_SCANNER") and axis == "technical":
            record["status"]="OUT_OF_SCOPE_FUNDAMENTAL_ONLY"
        if present:
            f=root/path
            if f.stat().st_size <= 2*1024*1024:
                record["implementation_sha256"]=hashlib.sha256(f.read_bytes()).hexdigest()
        axes[axis]=record
    return {"schema":"QS.native_scope.v1","repo":repo,"axes":axes,
            "policy":{"no_automatic_promotion":True,"no_duplicate_raw_inputs":True,
                      "missing_source_is_debt":True,"bounded_native_batches":True},
            "complete_coverage_claim":False}
