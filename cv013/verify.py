from fractions import Fraction as F
from math import ceil, log, isfinite

def budget(alpha,beta,u,S,weights):
    if not all(isfinite(float(x)) for x in (alpha,beta,u,S)): raise ValueError("nonfinite input")
    if not (0<alpha<1 and 0<beta<1 and alpha+beta<1 and 0<u<1/3 and 0<S<=u): raise ValueError("invalid parameters")
    if not weights or sum(map(abs,weights))!=1: raise ValueError("weights must have unit L1 norm")
    eps=min(alpha,beta)/2
    J=len(weights)
    pilot=ceil(6/u*log(J/eps))
    M=ceil(8*(3*u+S/6)/S**2*log(2/eps))
    main=[ceil(M*abs(b)) for b in weights]
    return pilot,M,main,J*pilot+sum(main),eps,2*eps

if __name__=="__main__":
    w=[F(3,17),F(-8,17),F(6,17)]
    p,M,m,N,a,b=budget(F(1,20),F(1,10),F(1,100),F(1,1000),w)
    assert sum(m)<=M+len(w)
    assert a<=F(1,20) and b<=F(1,10)
    assert N==3*p+sum(m)
    print(p,M,m,N,a,b)
