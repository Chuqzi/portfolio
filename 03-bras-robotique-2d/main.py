import math,argparse
def forward(l1,l2,a,b):
    return l1*math.cos(a)+l2*math.cos(a+b),l1*math.sin(a)+l2*math.sin(a+b)
def inverse(l1,l2,x,y,elbow=1):
    if not all(math.isfinite(v) for v in (l1,l2,x,y)) or min(l1,l2)<=0 or elbow not in (-1,1):
        raise ValueError("Paramètres invalides")
    c=(x*x+y*y-l1*l1-l2*l2)/(2*l1*l2)
    if abs(c)>1+1e-10: raise ValueError("Cible inaccessible")
    b=elbow*math.acos(max(-1,min(1,c)))
    a=math.atan2(y,x)-math.atan2(l2*math.sin(b),l1+l2*math.cos(b))
    return a,b
def main():
    p=argparse.ArgumentParser();p.add_argument('--x',type=float,default=1.);p.add_argument('--y',type=float,default=.8);p.add_argument('--l1',type=float,default=1.);p.add_argument('--l2',type=float,default=.7);a=p.parse_args()
    for elbow in (1,-1):
        angles=inverse(a.l1,a.l2,a.x,a.y,elbow); reconstructed=forward(a.l1,a.l2,*angles)
        print(f'Angles en degrés : {tuple(round(math.degrees(v),3) for v in angles)} ; cible reconstruite : {reconstructed}')
if __name__=='__main__': main()
