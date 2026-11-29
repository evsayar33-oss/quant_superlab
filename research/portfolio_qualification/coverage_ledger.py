"""Independently verify the source rank debt representation, not profitability."""
from collections import defaultdict
import re

CHUNK=1024
VISITS={"technical_visit","event_visit","focus_core_visit","focus_extension_visit"}

def _number(value,padded=False):
    if padded and isinstance(value,str) and value.startswith("~"):
        match=re.fullmatch(r"~([0-9]{6}):([1-9][0-9]*)",value)
        if not match or len(match[2])<=40 or int(match[1])!=len(match[2]):
            raise ValueError("CHUNK_ENCODING")
        return int(match[2])
    if not isinstance(value,str) or not re.fullmatch(r"[0-9]+",value):
        raise ValueError("RANK_ENCODING")
    if padded:
        if len(value)!=40:raise ValueError("CHUNK_ENCODING")
    elif str(int(value))!=value:
        raise ValueError("RANK_ENCODING")
    return int(value)

def inspect(db):
    tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if "combination_cursor" not in tables:
        return {"status":"not_in_checkpoint","lanes":[]}
    frontier={}
    for a,f,l,v,r in db.execute("SELECT asset,frame,lane,version,next_rank FROM combination_cursor"):
        n=_number(r)
        if l not in VISITS:frontier[a,f,l,v]=n
    debt=defaultdict(int)
    def check(key,rank):
        if key not in frontier or rank>=frontier[key]:
            raise ValueError("DEBT_BEYOND_FRONTIER")
    masks={}
    if "combination_debt_bits" in tables:
        for a,f,l,v,chunk,reason,blob,n in db.execute("SELECT asset,frame,lane,version,chunk,reason,bits,count FROM combination_debt_bits"):
            key=(a,f,l,v);i=_number(chunk,True)
            if not isinstance(blob,bytes) or not 0<len(blob)<=128:
                raise ValueError("BITMAP_ENCODING")
            mask=int.from_bytes(blob,"little")
            if not mask or mask.bit_count()!=n or not reason.startswith("blocked_"):
                raise ValueError("BITMAP_COUNT_OR_REASON")
            check(key,i*CHUNK+mask.bit_length()-1)
            mk=(key,i)
            if masks.get(mk,0)&mask:raise ValueError("DUPLICATE_BLOCKED_RANK")
            masks[mk]=masks.get(mk,0)|mask
            debt[key]+=n
    if "combination_pending" in tables:
        for a,f,l,v,r in db.execute("SELECT asset,frame,lane,version,rank FROM combination_pending"):
            key=(a,f,l,v);rank=_number(r);check(key,rank)
            i,offset=divmod(rank,CHUNK)
            if masks.get((key,i),0)&(1<<offset):raise ValueError("DUPLICATE_BLOCKED_RANK")
            debt[key]+=1
    if "combination_debt_sweep" in tables:
        for a,f,l,v,start,stop in db.execute("SELECT asset,frame,lane,version,next_rank,stop_rank FROM combination_debt_sweep"):
            key=(a,f,l,v)
            if not 0<=_number(start)<=_number(stop)<=frontier.get(key,0):
                raise ValueError("RETRY_SWEEP_OUT_OF_RANGE")
    lanes=defaultdict(lambda:{"asset_frames":0,"visited":0,"blocked":0})
    for (a,f,l,v),n in frontier.items():
        s=lanes[v,l];s["asset_frames"]+=1;s["visited"]+=n;s["blocked"]+=debt[a,f,l,v]
    return {"status":"rank_arithmetic_verified","asset_frame_lanes":len(frontier),
            "lanes":[{"version":v,"lane":l,"asset_frames":s["asset_frames"],"visited":str(s["visited"]),
                      "blocked":str(s["blocked"]),"covered_or_preexisting":str(s["visited"]-s["blocked"])}
                     for (v,l),s in sorted(lanes.items())]}
