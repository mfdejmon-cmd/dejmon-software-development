#!/usr/bin/env python3
"""Aggregate only; historical counts are retained on temporary errors."""
import datetime as dt
import json, os, re, time, urllib.parse, urllib.request
from pathlib import Path
START="2026-12-24T00:00:00Z"
GOAT="https://dejmon-software-development.goatcounter.com/api/v0"
CONFIG=Path(__file__).with_name("projekty.json")
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
OPENER=urllib.request.build_opener(NoRedirect())
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def count(n):
    if type(n) is not int or not 0<=n<=10**12: raise ValueError("count")
    return n
def read(url,token=None):
    origin=urllib.parse.urlsplit(url)
    if origin.scheme!="https" or origin.hostname not in ("dejmon-software-development.goatcounter.com","dejmon-control-center.goatcounter.com","api.github.com"): raise ValueError("origin")
    headers={"Accept":"application/json","User-Agent":"Dejmon-public-statistics/1.2.1"}
    if token:
        if not (url.startswith(GOAT+"/") or url.startswith("https://api.github.com/")): raise ValueError("token origin")
        headers["Authorization"]="Bearer "+token
    for attempt in range(3):
        try:
            with OPENER.open(urllib.request.Request(url,headers=headers),timeout=20) as response:
                raw=response.read(12_000_001)
                if len(raw)>12_000_000: raise ValueError("size")
                return json.loads(raw)
        except Exception:
            if attempt==2: raise
            time.sleep(2**attempt)
def gc_hits():
    seen=set(); result=[]
    for page in range(100):
        q=urllib.parse.urlencode([("start",START),("limit",100),*(("exclude_paths",n) for n in sorted(seen))])
        time.sleep(.36)
        data=read(GOAT+"/stats/hits?"+q,os.environ["GOATCOUNTER_TOKEN"])
        hits=data["hits"] or []
        if not isinstance(hits,list): raise ValueError("hits")
        for hit in hits:
            ident=count(hit["path_id"])
            if ident in seen or not isinstance(hit["path"],str): raise ValueError("duplicate or path")
            seen.add(ident)
            result.append((hit["path"],bool(hit.get("event")),count(hit["count"])))
        if not data.get("more"): return result
        if not hits: raise ValueError("pagination")
    raise ValueError("pagination limit")
def releases(cfg,old):
    base="https://api.github.com/repos/"+cfg["repo"]+"/releases"
    token=os.environ.get("GH_TOKEN")
    tags=set(old.get("tags",[])); assets={k:dict(v) for k,v in old.get("assets",{}).items()}
    active=set()
    for page in range(1,21):
        data=read(base+"?per_page=100&page="+str(page),token)
        if not isinstance(data,list): raise ValueError("releases")
        for r in data:
            if r.get("draft"): continue
            tag=r["tag_name"]
            if not isinstance(tag,str) or not tag: raise ValueError("tag")
            if cfg.get("tagPrefix") and not tag.lower().startswith(cfg["tagPrefix"].lower()): continue
            tags.add(tag)
            aa=r["assets"]
            if len(aa)>=100:
                aa=[]
                for p in range(1,21):
                    part=read(base+"/"+str(count(r["id"]))+"/assets?per_page=100&page="+str(p),token)
                    aa+=part
                    if len(part)<100: break
                else: raise ValueError("pagination assets")
            for a in aa:
                kind=a["name"].lower().rsplit(".",1)[-1]
                if kind not in ("deb","zip"): continue
                aid=str(count(a["id"]))
                if aid in active: raise ValueError("duplicate")
                active.add(aid); prev=assets.get(aid,{})
                if prev and (prev["version"],prev["kind"])!=(tag,kind): raise ValueError("asset identity")
                assets[aid]={"version":tag,"kind":kind,"count":max(count(a["download_count"]),count(prev.get("count",0)))}
        if len(data)<100: break
    else: raise ValueError("pagination releases")
    return {"fetchedAt":now(),"tags":sorted(tags),"assets":assets}
def generate(previous,config):
    old=previous.get("projects",{})
    paths=[p for cfg in config.values() for p in cfg.get("paths",[])]
    if len(paths)!=len(set(paths)): raise ValueError("overlapping paths")
    try:
        hits=gc_hits()
        time.sleep(.36)
        shared=count(read(GOAT+"/stats/total?"+urllib.parse.urlencode({"start":START}),os.environ["GOATCOUNTER_TOKEN"])["total"])
    except Exception: hits=None; shared=count(previous["total"])
    result={}
    for key,cfg in config.items():
        prev=old.get(key,{})
        p={"name":cfg["name"],"visits":None}
        if "publicCounter" in cfg:
            try:
                raw=read(cfg["publicCounter"])["count_unique"]
                if not isinstance(raw,str) or not re.fullmatch(r"[0-9][0-9, .\u00a0\u202f]*",raw): raise ValueError("counter")
                p["visits"]=count(int(re.sub(r"\D","",raw)))
                p["scope"]="Vlastní veřejné počítadlo DCC; detail zůstává soukromý"
            except Exception:
                p["visits"]=prev.get("visits");p["trafficError"]="Poslední údaj; zdroj nedostupný"
        elif hits is not None:
            rows=[n for path,event,n in hits if not event and path in cfg.get("paths",[])]
            p["visits"]=cfg.get("baselineVisits",0)+sum(rows)
            p["observed"]=bool(rows)
            if not rows: p["trafficError"]="Zatím žádný ověřený záznam této cesty"
            p["scope"]="Samostatné cesty GoatCounter; od 24.12.2026 UTC"
            if "events" in cfg:
                p["clicks"]=cfg.get("baselineClicks",0)+sum(n for path,event,n in hits if event and path in cfg["events"])
                p["scope"]+="; historický základ FAUNA 15 návštěv a 2 kliknutí"
        else:
            p["visits"]=prev.get("siteVisits" if key=="dsd" else "visits")
            if "events" in cfg: p["clicks"]=prev.get("clicks",cfg.get("baselineClicks"))
            p["trafficError"]="Poslední údaj; GoatCounter nedostupný"
        if "repo" in cfg:
            try: p["downloads"]=releases(cfg,prev.get("downloads",{}))
            except Exception:
                if "downloads" in prev:p["downloads"]=prev["downloads"]
                p["downloadError"]="Poslední údaj; GitHub Releases nedostupné"
        if "archivedDeb" in cfg:p["archivedDeb"]=cfg["archivedDeb"]
        result[key]=p
    # Compatibility: old DSD 1.2.0 expects top-level total and DSD visits equal.
    # The independent main-site counter is explicitly siteVisits.
    result["dsd"]["siteVisits"]=result["dsd"]["visits"]
    result["dsd"]["visits"]=shared
    dock=result["dd"]["visits"]
    if dock is None: dock=count(previous["dock"]);result["dd"]["visits"]=dock
    if dock>shared: raise ValueError("inconsistent source snapshot")
    return {"schemaVersion":2,"generatedAt":now(),"total":shared,"dock":dock,"projects":result}
if __name__=="__main__":
    target=Path("statistiky.json")
    previous=json.loads(target.read_text()) if target.exists() else {"total":0,"dock":0,"projects":{}}
    output=generate(previous,json.loads(CONFIG.read_text()))
    tmp=target.with_suffix(".tmp")
    tmp.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    tmp.replace(target)
