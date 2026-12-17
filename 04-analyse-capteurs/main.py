import argparse,csv,random,statistics,math
from collections import deque
def detect(values,window=20,threshold=3.5,noise_floor=.1):
    if window<2 or threshold<=0 or noise_floor<=0: raise ValueError('Paramètres invalides')
    history=deque(maxlen=window); flags=[]
    for i,value in enumerate(values):
        if not math.isfinite(value): raise ValueError('Mesure non finie')
        score=None; anomaly=False
        if len(history)==window:
            score=(value-statistics.mean(history))/max(noise_floor,statistics.pstdev(history))
            anomaly=abs(score)>threshold
        flags.append((i,value,score,anomaly))
        if not anomaly: history.append(value)
    return flags
def demo_values(seed=42):
    rng=random.Random(seed); known={40,75,105};values=[20+rng.gauss(0,.35)+(4 if i in known else 0) for i in range(120)]
    return values,known
def main():
    p=argparse.ArgumentParser();p.add_argument('--threshold',type=float,default=3.5);p.add_argument('--output',default='capteurs.csv');a=p.parse_args()
    values,known=demo_values();rows=detect(values,threshold=a.threshold)
    found={r[0] for r in rows if r[3]}
    with open(a.output,'w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(['index','mesure','score','anomalie_detectee','anomalie_injectee']);w.writerows((*r,r[0] in known) for r in rows)
    print(f'Détectées : {sorted(found)} ; vrais positifs : {len(found&known)} ; faux positifs : {len(found-known)} ; faux négatifs : {len(known-found)}')
if __name__=='__main__': main()
