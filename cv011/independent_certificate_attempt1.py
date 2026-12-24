"""Separate rational certificate: fixed rational inner/outer observation intervals.
No imports from the original implementation. Python standard library only.
"""
from fractions import Fraction as F
from math import factorial

def conv(a,b,n):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n+1)]

def coefficients(theta,n):
    w=[theta**2]+[F(2**(j+1)*factorial(j-1)**2,factorial(2*j)) for j in range(1,n+1)]
    p=[F(1)]+[F(0)]*n; a=[F(0)]*(n+1)
    for j in range(25):
        s=F((-1)**j*2**(2*j+1),factorial(2*j+2))
        a=[x+s*y for x,y in zip(a,p)]
        p=conv(p,w,n)
    # On |y|=1, |w| <= pi^2/4+0.01 < 3. First omitted term j=25;
    # successive majorant ratios <= 12/(53*54) < 1/2.
    delta=2*F(2**51*3**25,factorial(52))
    return a,delta

def cheb(n,L):
    p=[F(1)]+[F(0)]*n; q=[F(-1),2/L]+[F(0)]*(n-1)
    for k in range(2,n+1):
        p,q=q,[2*(-q[j]+(2/L*q[j-1] if j else 0))-p[j] for j in range(n+1)]
    return q

def certify(R,t,c=F(1),K=F(1),mu=F(1)):
    n=2*R; theta=mu*t; q=c*K*t
    assert 1<=R<=4 and 0<q<=F(1,10) and 0<abs(theta)<=F(1,10)
    l=sum((-1)**(j+1)*q**(2*j)/factorial(2*j) for j in range(1,9)); h=l+q**18/factorial(18)
    m=n+3; a,d=coefficients(theta,m)
    # Approximate Taylor polynomial A, exact rational. Uniform error on [0,h].
    # On |y|=1, |S(w)| <= sum 2^(2j+1)*3^j/(2j+2)! < 4.
    # Bound first three terms plus geometric tail (ratio <= 12/(7*8)).
    M=sum(F(2**(2*j+1)*3**j,factorial(2*j+2)) for j in range(3))+F(2**7*3**3,factorial(8))/(1-F(12,90))
    assert M<4
    D=d*sum(h**j for j in range(n+1))+sum((abs(a[j])+d)*h**j for j in range(n+1,m+1))+4*h**(m+1)/(1-h)
    b=-sum(a[j]*2**j for j in range(n+1)); assert b>0
    C=cheb(n,h); Z=sum(C[j]*2**j for j in range(n+1)); G=[a[j]+b*C[j]/Z for j in range(n+1)]
    assert sum(G[j]*2**j for j in range(n+1))==0
    J=[sum(G[j]*2**j for j in range(k+1)) for k in range(n)]
    # Direct coefficient sign bound on quotient, no limiting polynomial needed.
    jlo=J[0]+sum(min(F(0),x) for x in J[1:]); jhi=J[0]+sum(max(F(0),x) for x in J[1:])
    assert jlo>=0 and theta**2*jhi<=1
    C0=cheb(n,l); Z0=sum(C0[j]*2**j for j in range(n+1))
    lo=theta**2*max(F(0),b/Z0-D); hi=theta**2*(b/Z+D)
    assert 0<lo<=hi
    return lo,hi,jlo,jhi

if __name__=='__main__':
    for c,K,mu in [(F(1),F(1),F(1)),(F(2),F(7,10),F(-2,5)),(F(1,2),F(3),F(2))]:
        for R in range(1,5):
            lo,hi,jlo,jhi=certify(R,F(1,1000),c,K,mu)
            print(c,K,mu,R, 'display only:',float(lo),float(hi),'quotient:',float(jlo),float(jhi),flush=True)
