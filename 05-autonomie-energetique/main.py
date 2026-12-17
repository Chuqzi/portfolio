from dataclasses import dataclass
import argparse,math
@dataclass(frozen=True)
class Phase:
    name:str
    seconds:float
    watts:float
def estimate(phases,voltage,capacity_ah,efficiency=.85,reserve=.2):
    if not all(math.isfinite(v) for v in (voltage,capacity_ah,efficiency,reserve)) or voltage<=0 or capacity_ah<=0 or not 0<efficiency<=1 or not 0<=reserve<1:
        raise ValueError('Paramètres énergétiques invalides')
    if not phases or any(not math.isfinite(p.seconds) or not math.isfinite(p.watts) or p.seconds<=0 or p.watts<0 for p in phases): raise ValueError('Phases invalides')
    duration=sum(p.seconds for p in phases)
    energy=sum(p.seconds*p.watts/3600 for p in phases)/efficiency
    available=voltage*capacity_ah*(1-reserve)
    if energy<=0: raise ValueError('Consommation moyenne nulle')
    average=energy/(duration/3600)
    return {'energie_cycle_Wh':energy,'energie_disponible_Wh':available,'puissance_moyenne_W':average,'autonomie_h':available/average,'cycles_complets':math.floor(available/energy)}
def main():
    p=argparse.ArgumentParser();p.add_argument('--capacity',type=float,default=2.);a=p.parse_args()
    phases=[Phase('attente',20,2),Phase('déplacement',30,12),Phase('calcul',10,5)]
    for k,v in estimate(phases,12,a.capacity).items(): print(f'{k}: {v:.3f}')
if __name__=='__main__': main()
