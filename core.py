# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=2**64-1):
    if isinstance(x,str) and re.fullmatch(r"[0-9]{1,20}",x):x=int(x)
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def run(d):
    out=[];seen=set()
    for x in rows(d["interfaces"],256):
        i=ident(x["id"]);c=x["carrier"];s=x["speed_mbps"];du=x["duplex"]
        if i in seen or c not in (0,1,None) or type(c) is bool or du not in ("full","half",None):raise ValueError("invalid interface")
        seen.add(i);s=None if s is None else num(s,1,1000000)
        counts={k:None if x[k] is None else num(x[k]) for k in ("rx_errors","tx_errors","rx_dropped","tx_dropped")}
        flags=[]
        if c==0:flags.append("carrier_down")
        if c is None or s is None or du is None:flags.append("link_information_unavailable")
        if du=="half":flags.append("half_duplex")
        if any(v for v in counts.values()):flags.append("historical_errors_or_drops")
        if any(v is None for v in counts.values()):flags.append("counters_unavailable")
        out.append(dict(counts,id=i,carrier=c,speed_mbps=s,duplex=du,flags=flags))
    return {"interfaces":out}
def collect(root=Path("/sys/class/net")):
    def read(p):
        try:
            with p.open("rb") as f:b=f.read(128)
            return b.decode("ascii").strip()
        except (OSError,UnicodeError):return None
    def integer(p):
        v=read(p)
        return int(v) if v and re.fullmatch(r"[0-9]{1,20}",v) else None
    out=[]
    for p in sorted(root.iterdir())[:256] if root.is_dir() else []:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",p.name):continue
        speed=integer(p/"speed");du=read(p/"duplex");c=integer(p/"carrier")
        out.append(dict(id=p.name,carrier=c if c in (0,1) else None,speed_mbps=speed if speed and speed<=1000000 else None,duplex=du if du in ("full","half") else None,**{k:integer(p/"statistics"/k) for k in ("rx_errors","tx_errors","rx_dropped","tx_dropped")}))
    return run({"interfaces":out})
