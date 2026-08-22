from __future__ import annotations
import argparse,csv,json,math,random
from pathlib import Path

def simulate(nodes=8,steps=120,seed=31):
    rng=random.Random(seed); states=[{'id':i,'x':rng.uniform(-5000,5000),'y':rng.uniform(-5000,5000),'vx':rng.uniform(-15,15),'vy':rng.uniform(-15,15)} for i in range(nodes)]; rows=[]
    for k in range(steps):
        ox=2500*math.cos(k/25); oy=2500*math.sin(k/25); available=0; best=float('inf')
        for s in states:
            s['x']+=s['vx']; s['y']+=s['vy']; dist=math.hypot(s['x']-ox,s['y']-oy); online=rng.random()>.04; packet_ok=online and rng.random()>.03
            if packet_ok and dist<4500: available+=1; best=min(best,dist)
            rows.append({'step':k,'node':s['id'],'observer_x':ox,'observer_y':oy,'node_x':s['x'],'node_y':s['y'],'distance_m':dist,'packet_ok':int(packet_ok),'in_coverage':int(packet_ok and dist<4500)})
    return rows
def metrics(rows,nodes):
    steps=max(r['step'] for r in rows)+1; covered=0
    for k in range(steps):
        if any(r['step']==k and r['in_coverage'] for r in rows): covered+=1
    return {'nodes':nodes,'steps':steps,'coverage_fraction':round(covered/steps,4),'packet_success_fraction':round(sum(r['packet_ok'] for r in rows)/len(rows),4)}
def main():
    p=argparse.ArgumentParser(); p.add_argument('--nodes',type=int,default=8); p.add_argument('--steps',type=int,default=120); p.add_argument('--output',type=Path,default=Path('artifacts')); a=p.parse_args(); rows=simulate(a.nodes,a.steps); a.output.mkdir(parents=True,exist_ok=True)
    with (a.output/'network.csv').open('w',newline='',encoding='utf-8') as f: w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    report=metrics(rows,a.nodes); (a.output/'summary.json').write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2))
if __name__=='__main__': main()
