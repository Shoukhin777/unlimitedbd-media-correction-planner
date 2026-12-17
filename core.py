"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math,statistics

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)


def frame_rows(rows, size=None, limit=1800):
    rows=sequence(rows,limit)
    if not rows: raise ValueError("empty frames")
    if not isinstance(rows[0],list): raise ValueError("invalid frame")
    n=len(rows[0]) if size is None else size
    if not 1<=n<=65536: raise ValueError("invalid frame size")
    if n*len(rows)>2000000: raise ValueError("too many pixels")
    for f in rows:
        if not isinstance(f,list) or len(f)!=n or any(type(x) is not int or not 0<=x<=255 for x in f):
            raise ValueError("invalid pixels")
    return rows

def pcm(s):
    if not isinstance(s,list) or not 1<=len(s)<=1440000 or any(type(x) is not int or not -32768<=x<=32767 for x in s):
        raise ValueError("invalid PCM")
    return s
def audit(d):
    duration=integer(d["duration_ms"],1,3600000); pad=integer(d.get("padding_ms",0),0,2000)
    actions={"flicker":"review lighting and exposure continuity","motion":"inspect camera keyframes and frame cadence",
             "audio":"review narration edit and levels","sync":"check source timing","reuse":"replace or justify reused shot",
             "caption":"revise caption timing and text","rights":"resolve documented usage rights"}
    windows=[]
    for f in sequence(d["findings"],1000):
        k=label(f["kind"])
        if k not in actions: raise ValueError("unknown finding")
        a=integer(f["start_ms"],0,duration-1); b=integer(f["end_ms"],a+1,duration)
        windows.append((max(0,a-pad),min(duration,b+pad),k))
    merged=[]
    for a,b,k in sorted(windows):
        if merged and a<=merged[-1]["end_ms"]:
            q=merged[-1];q["end_ms"]=max(q["end_ms"],b);q["kinds"].add(k)
        else: merged.append({"start_ms":a,"end_ms":b,"kinds":{k}})
    for q in merged:
        q["kinds"]=sorted(q["kinds"]);q["actions"]=[actions[k] for k in q["kinds"]]
    return {"windows":merged,"review_required":bool(merged),"auto_publish":False}
