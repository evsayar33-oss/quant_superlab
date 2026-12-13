"""Research-only model-risk comparison of already realized net return paths.

The models are scenario generators, not forecasts, trade rules, or additional
ACCEPT evidence. Fit to observed log returns; stochastic variance parameters
are explicitly hypothetical. One step equals one input bar.
"""
import hashlib
import math
import numpy as np

SCHEMA="QS.stochastic_risk.v1"
MIN_BARS=60
PATHS=1024
HORIZON=63
MAX_INPUT=20000

def summarize(log_paths):
    if not np.isfinite(log_paths).all():
        raise ValueError("nonfinite simulated path")
    equity=np.concatenate((np.zeros((len(log_paths),1)),np.cumsum(log_paths,axis=1)),axis=1)
    terminal=equity[:,-1]
    worst=(equity-np.maximum.accumulate(equity,axis=1)).min(axis=1)
    # Summaries are in fractional return/loss units, not price predictions.
    q=float(np.quantile(terminal,.05))
    tail=terminal[terminal<=q]
    if np.max(terminal)>700:
        raise ValueError("simulated terminal overflow")
    return {"terminal_p05":float(np.expm1(q)),
            "terminal_median":float(np.expm1(np.median(terminal))),
            "expected_shortfall_95_loss":float(-np.mean(np.expm1(tail))),
            "loss_probability":float(np.mean(terminal<0)),
            "drawdown_p95_loss":float(-np.expm1(np.quantile(worst,.05)))}

def diagnose(returns, *, bars_per_year, paths=PATHS,horizon=HORIZON,seed=1729):
    base={"schema":SCHEMA,"research_only":True,"trade_authorized":False,
          "calibration":"retrospective realized strategy net returns; not an untouched test",
          "gate_effect":False}
    if (type(paths) is not int or not 1<=paths<=4096 or type(horizon) is not int
            or not 1<=horizon<=252 or not math.isfinite(bars_per_year) or bars_per_year<=0):
        raise ValueError("simulation budget")
    raw=np.asarray(returns,dtype=np.float64)
    if raw.ndim!=1:raise ValueError("expected one return path")
    if len(raw)<MIN_BARS:return {**base,"status":"INSUFFICIENT_OBSERVATIONS","bars":len(raw)}
    if not np.isfinite(raw).all() or np.any(raw<=-1):
        return {**base,"status":"INVALID_OR_TOTAL_LOSS_PATH","bars":len(raw)}
    x=np.log1p(raw[-MAX_INPUT:])
    mu=float(x.mean());sigma=float(x.std(ddof=1))
    common={**base,"bars":len(x),"original_bars":len(raw),"input_sha256":hashlib.sha256(raw.astype("<f8").tobytes()).hexdigest(),
            "paths":paths,"horizon_bars":horizon,"bars_per_year":float(bars_per_year),"seed":seed,
            "log_mean_per_bar":mu,"log_sigma_per_bar":sigma,"models":{}}
    if sigma<=1e-12:return {**common,"status":"DEGENERATE_VARIANCE"}
    rng=np.random.default_rng(seed)
    models=common["models"]
    normals=rng.standard_normal((paths,horizon))
    models["gbm_log_equity"]={"parameters":{"log_drift":mu,"sigma":sigma},
        **summarize(mu+sigma*normals)}
    # Fixed zero log-drift sensitivity, distinct from a positive fitted trend.
    models["zero_log_drift"]={"parameters":{"log_drift":0.0,"sigma":sigma},
        **summarize(sigma*normals)}
    # Moving blocks retain short dependence; no independent-data claim.
    block=min(horizon, max(2,round(len(x)**(1/3))),len(x))
    starts=rng.integers(0,len(x)-block+1,size=(paths,math.ceil(horizon/block)))
    blocks=x[starts[:,:,None]+np.arange(block)].reshape(paths,-1)[:,:horizon]
    models["moving_block_bootstrap"]={"parameters":{"block_bars":block},**summarize(blocks)}
    # Robust threshold isolates candidate jumps; this is a moment-fit
    # Merton-style proxy, not maximum-likelihood structural identification.
    median=float(np.median(x));robust=float(1.4826*np.median(np.abs(x-median)))
    mask=np.abs(x-median)>3*max(robust,1e-12)
    if int(mask.sum())>=5 and int((~mask).sum())>=30:
        center=x[~mask];central_mu=float(center.mean());central_sigma=float(center.std(ddof=1))
        marks=x[mask]-central_mu
        intensity=float(mask.mean());jump_mu=float(marks.mean());jump_sigma=float(marks.std(ddof=1))
        counts=rng.poisson(intensity,size=(paths,horizon))
        shocks=counts*jump_mu+np.sqrt(counts)*jump_sigma*rng.standard_normal(counts.shape)
        models["merton_style_jump_proxy"]={"parameters":{"central_log_drift":central_mu,"central_sigma":central_sigma,
            "jump_count_per_bar":intensity,"jump_log_mean":jump_mu,"jump_log_sigma":jump_sigma,"observed_tail_bars":int(mask.sum())},
            **summarize(central_mu+central_sigma*normals+shocks)}
    else:
        models["merton_style_jump_proxy"]={"status":"INSUFFICIENT_TAIL_OBSERVATIONS","observed_tail_bars":int(mask.sum())}
    # Hypothetical Heston-style variance stress: full-truncation Euler,
    # explicit mean-reversion and leverage effect, not options calibration.
    theta=sigma*sigma;kappa=.1;xi=.4*sigma;rho=-.5
    variance=np.full(paths,theta);out=np.empty((paths,horizon))
    for t in range(horizon):
        z=normals[:,t];v=np.maximum(variance,0.)
        out[:,t]=mu+.5*(theta-v)+np.sqrt(v)*z
        zv=rho*z+math.sqrt(1-rho*rho)*rng.standard_normal(paths)
        variance=variance+kappa*(theta-v)+xi*np.sqrt(v)*zv
    models["heston_style_variance_stress"]={"parameters":{"theta":theta,"kappa_per_bar":kappa,"xi_per_sqrt_bar":xi,"rho":rho,
          "calibration":"hypothetical variance dynamics; scale fitted to path"},**summarize(out)}
    return {**common,"status":"DIAGNOSTIC_ONLY"}

def fit_ou(levels):
    """Fit a stationary AR(1) sampled OU candidate, not an automatic signal.
    Caller must supply equally spaced stationary spread/level observations.
    """
    x=np.asarray(levels,dtype=float)
    if x.ndim!=1 or len(x)<MIN_BARS or not np.isfinite(x).all():
        return {"status":"INSUFFICIENT_OR_INVALID"}
    a=x[:-1];b=x[1:]
    denom=float(np.sum((a-a.mean())**2))
    if denom<=1e-20:return {"status":"DEGENERATE_VARIANCE"}
    phi=float(np.sum((a-a.mean())*(b-b.mean()))/denom)
    if not 0<phi<1:return {"status":"NO_MEAN_REVERTING_OU_FIT","phi":phi}
    intercept=float(b.mean()-phi*a.mean());k=-math.log(phi)
    err=b-intercept-phi*a
    return {"status":"DESCRIPTIVE_FIT_ONLY","phi":phi,"kappa_per_bar":k,"theta":intercept/(1-phi),
            "sigma_per_sqrt_bar":float(np.std(err,ddof=1)*math.sqrt(2*k/(1-phi**2))),
            "half_life_bars":math.log(2)/k,"stationarity_not_proven":True,"trade_authorized":False}
