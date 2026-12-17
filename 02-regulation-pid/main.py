import argparse,csv,math
from dataclasses import dataclass

@dataclass
class PID:
    kp:float=1.5
    ki:float=2.0
    kd:float=0.05
    integral:float=0.0
    previous:float|None=None
    def step(self,error,dt):
        if dt<=0: raise ValueError('dt doit être positif')
        derivative=0 if self.previous is None else (error-self.previous)/dt
        trial=self.integral+error*dt
        raw=self.kp*error+self.ki*trial+self.kd*derivative
        if 0<=raw<=2 or (raw>2 and error<0) or (raw<0 and error>0):
            self.integral=trial
        self.previous=error
        return max(0,min(2,self.kp*error+self.ki*self.integral+self.kd*derivative))

def simulate(kp=1.5,ki=2.,kd=.05,dt=.01,duration=8.,tau=.8,target=1.):
    if not all(math.isfinite(v) for v in (kp,ki,kd,dt,duration,tau,target)) or not (0<dt<tau and duration>0 and 0<target<2) or min(kp,ki,kd)<0:
        raise ValueError('Paramètres de simulation invalides')
    pid=PID(kp,ki,kd); y=0.; rows=[]
    for i in range(round(duration/dt)+1):
        error=target-y; u=pid.step(error,dt)
        rows.append((i*dt,target,y,u,error))
        y+=dt*(u-y)/tau
    return rows

def metrics(rows):
    target=rows[0][1]
    outside=[i for i,r in enumerate(rows) if abs(r[4])>.02*target]
    last=outside[-1] if outside else -1
    return {'erreur_finale':abs(rows[-1][4]),'depassement_pct':max(0,(max(r[2] for r in rows)-target)/target*100),
            'temps_stabilisation_2pct_s':rows[last+1][0] if last+1<len(rows) else None}

def main():
    p=argparse.ArgumentParser(); p.add_argument('--kp',type=float,default=1.5);p.add_argument('--ki',type=float,default=2.);p.add_argument('--kd',type=float,default=.05);p.add_argument('--output',default='simulation.csv');a=p.parse_args()
    rows=simulate(a.kp,a.ki,a.kd)
    with open(a.output,'w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(['t_s','consigne','vitesse_normalisee','commande','erreur']);w.writerows(rows)
    print(metrics(rows))
if __name__=='__main__': main()
