"""Run a bounded offline media audit on a JSON fixture or trusted local media."""
import argparse,json,sys,subprocess
from pathlib import Path
from core import audit
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",nargs="?",type=Path)
    a=p.parse_args()
    try:
        if a.input is None: raise ValueError("JSON input required")
        if True:
            with a.input.open("rb") as f: raw=f.read(2*1024*1024+1)
            if len(raw)>2*1024*1024: raise ValueError("input too large")
            d=json.loads(raw)
            if not isinstance(d,dict): raise ValueError("expected object")
        print(json.dumps(audit(d),indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,AttributeError,OverflowError,StopIteration,subprocess.TimeoutExpired) as e:
        print("Invalid input or analysis unavailable: "+type(e).__name__,file=sys.stderr)
        return 2
    return 0
if __name__=="__main__":
    raise SystemExit(main())
