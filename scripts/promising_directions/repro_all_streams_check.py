"""Re-run named streams of the b3_plus all_streams experiment and compare with results.json (loop item 0.5).

Usage: python scripts/promising_directions/repro_all_streams_check.py spam metro ...
"""
import sys,json,time
sys.path.insert(0,'scripts/promising_directions')
import b3_plus_all_streams as m
ref=json.load(open(m.OUT/'results.json'))
for name in sys.argv[1:]:
    t=time.time()
    n,new=m.run_stream((name,m.DATASETS[name]))
    new=json.loads(json.dumps(new))
    print(name,'identical' if new==ref[name] else 'DIFFERS',round(time.time()-t,1),'s')
    if new!=ref[name]:
        for i,(a,b) in enumerate(zip(new['episodes'],ref[name]['episodes'])):
            for v in ('P0','P3b','P6','P7s'):
                if a[v]!=b[v]: print(' ep',i,v,{k:(a[v][k],b[v][k]) for k in a[v] if a[v][k]!=b[v][k]}); break
            else: continue
            break
