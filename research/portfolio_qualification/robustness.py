"""Dependent, aligned validation-path experiments; never an execution approval."""
import math
import random

def _path_stats(path):
    wealth=peak=1.;drawdown=0.;last_peak=0;longest=0;ruin=False
    for i,r in enumerate(path,1):
        wealth*=1+r
        if not math.isfinite(wealth):raise ValueError("BOOTSTRAP_PATH_OVERFLOW")
        if wealth<=0:ruin=True
        if wealth>=peak:
            peak=wealth;longest=max(longest,i-last_peak);last_peak=i
        else:drawdown=max(drawdown,1-wealth/peak)
    return wealth-1,drawdown,max(longest,len(path)-last_peak),ruin

def _quantiles(values):
    s=sorted(values)
    return {str(p):s[round((len(s)-1)*p/100)] for p in (5,50,95)}

def review(values,selected,seed,draws=128):
    """Use joint circular blocks, preserving cross-variant dependence.
    Center each variant under the zero-mean null. Max-statistic controls the
    observed cohort only, never the entire research universe.
    """
    n=len(values)
    if n<20:return {"status":"insufficient_validation_windows","windows":n}
    m=len(values[0]);means=[math.fsum(row[j] for row in values)/n for j in range(m)]
    # Prefix sums on two copies give O(variants) statistics per sampled block.
    prefix=[[0.]*m]
    for row in values+values:
        prefix.append([x+y for x,y in zip(prefix[-1],row,strict=True)])
    selected_path=[row[selected] for row in values]
    results=[]
    rng=random.Random(int(seed[:16],16))
    for block in (2,4,8):
        paths=[];exceed=0
        for _ in range(draws):
            totals=[0.]*m;sample=[];left=n
            while left:
                a=rng.randrange(n);length=min(block,left);b=a+length
                totals=[x+(y-z) for x,y,z in zip(totals,prefix[b],prefix[a],strict=True)]
                sample.extend(selected_path[i%n] for i in range(a,b))
                left-=length
            exceed+=max(t/n-mean for t,mean in zip(totals,means,strict=True))>=means[selected]
            paths.append(_path_stats(sample))
        results.append({"block_weeks":block,"draws":draws,"cohort_max_mean_null_p":(exceed+1)/(draws+1),
                        "net_percentiles":_quantiles([p[0] for p in paths]),
                        "drawdown_percentiles":_quantiles([p[1] for p in paths]),
                        "peak_recovery_or_unrecovered_weeks":_quantiles([p[2] for p in paths]),
                        "simulated_ruin_fraction":sum(p[3] for p in paths)/draws})
    return {"status":"resampling_diagnostic","windows":n,"cohort_variants":m,
            "selected_validation_mean":means[selected],"blocks":results,
            "scope":"observed aligned validation cohort; not new market data or proof of future solvency",
            "paper_approved":False,"live_allowed":False}
