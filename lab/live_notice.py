"""Presentation only: distinguish paper performance, sample size and receipt age.

Does not change registry decisions, decay thresholds or trade permissions.
"""
from datetime import datetime
import math


def format_notice(status, started):
    lines = ["📡 quant_lab PAPER tracking — not broker execution"]
    for hid, row in status.items():
        try:
            checked = datetime.fromisoformat(row["checked_at"])
            current = checked.tzinfo is not None and checked >= started
        except (KeyError, TypeError, ValueError):
            current = False
        if not current:
            lines.append(f"⚠️ {hid} — not verified this run; previous observation retained")
            continue
        n = row.get("live_bars")
        ret = row.get("live_return")
        sr = row.get("live_sharpe")
        if type(n) is not int or n < 0 or type(ret) not in (int, float) or not math.isfinite(ret):
            lines.append(f"⚠️ {hid} — incomplete observation")
            continue
        if row.get("degraded") is True:
            label = "🔻 decay gate triggered"
        elif n < 20:
            label = "⚪ insufficient observations"
        elif ret < 0 or (type(sr) in (int, float) and math.isfinite(sr) and sr < 0):
            label = "🟠 negative performance; decay gate not triggered"
        elif row.get("degraded") is False:
            label = "🔵 decay gate not triggered"
        else:
            label = "⚠️ decay status unverified"
        sharpe = f"{sr:.3f}" if type(sr) in (int, float) and math.isfinite(sr) else "N/A"
        lines.append(f"{hid} PAPER {ret:+.1%} SR {sharpe} | {n} bars — {label}")
    return "\n".join(lines)
