import sys, json, gzip, collections, numpy as np
from pathlib import Path
ROOT=Path("/Users/nigelli/Desktop/Research/ICML/repos/shiftlab-label-cost"); SOTA=ROOT/"scripts/promising_directions/sota"
sys.path.insert(0,str(SOTA)); sys.path.insert(0,str(SOTA/"competitors")); sys.path.insert(0,str(ROOT/"scripts/promising_directions")); sys.path.insert(0,str(ROOT/"scripts/promising_directions/confirmation"))
import run_vs_sota as rv
from simulator import policy_rng, run_episode
import d3_usp_run as D
R=ROOT/"docs/promising_directions/results/d2/"
runs=[]
for f in ("usp_runs.jsonl.gz",):
    for l in gzip.open(R/f,"rt"):
        r=json.loads(l)
        if r["arm"]=="VE5b" and r["rb_early"]>0: runs.append((r["stream"],r["episode"],r["seed"]))
print("early-rollback VE5b runs on USP:",len(runs),"episodes:",len({(s,e) for s,e,_ in runs}))
cache={}; res_rows=[]
for s,e,seed in runs:
    if s not in cache: cache[s]=np.load(R/f"{s}.npz")
    z=cache[s]; L=np.stack([z["l0"][e],z["l1"][e]],1).astype(float); d=L[:,0]-L[:,1]
    preds,labels=rv.build_stream(L,"zeros",np.random.default_rng(0))
    pol=D.ARMS["VE5b"](L.shape[0],200,0.05,5.0,24,policy_rng(7919,seed,"VE5b"))
    out=run_episode(pol,model_predictions=preds,labels=labels,delay=24,budget=200,label_price=0.05,switch_cost=5.0,trace=True)
    dep=np.array([r["deployed_model"] for r in out.records]); prom=np.flatnonzero(dep==1); rb=np.flatnonzero((dep[1:]==0)&(dep[:-1]==1))+1
    if not len(prom) or not len(rb): continue
    p,t=int(prom[0]),int(rb[0]); w=(d[p:t]>0).sum(); l=(d[p:t]<0).sum()
    # outcome after rollback: challenger's offline balance over the next 500 events
    a2=(d[t:t+500]>0).sum(); b2=(d[t:t+500]<0).sum()
    res_rows.append((s,e,p,t,int(w),int(l),int(a2),int(b2)))
arr=np.array([(r[4],r[5],r[6],r[7]) for r in res_rows])
losing=(arr[:,1]>arr[:,0]); recovers=(arr[:,2]>arr[:,3])
print("runs analysed",len(arr))
print("challenger loses on disagreements between promotion and rollback: %.2f"%losing.mean())
print("challenger wins the next 500 events after rollback (recovers): %.2f"%recovers.mean())
print("losing before AND recovering after:",float((losing&recovers).mean()))
by=collections.defaultdict(list)
for r,lo,rc in zip(res_rows,losing,recovers): by[r[0]].append((lo,rc))
for s,v in by.items(): print(s,len(v),"losing %.2f"%np.mean([a for a,_ in v]),"recovers %.2f"%np.mean([b for _,b in v]))
