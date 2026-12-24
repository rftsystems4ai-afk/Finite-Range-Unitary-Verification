from fractions import Fraction as F

def cheb(n,x):
    a,b=F(1),x
    if n==0:return a
    for _ in range(1,n):a,b=b,2*x*b-a
    return b

def residual_shape(n,L,t):
    if n<2 or not 0<L<2 or not 0<=t<=1:raise ValueError("outside domain")
    # Normalised exterior Chebyshev correction, not the exact minimax residual.
    return -cheb(n,2*t-1)/(L**n*cheb(n,4/L-1))

if __name__=="__main__":
    for n in (2,4,6,8):
        limit=-F(1,2**(3*n-1))
        errors=[abs(residual_shape(n,F(1,10**k),F(1))-limit) for k in (2,3,4)]
        assert errors[0]>errors[1]>errors[2]>0
        print(n,"endpoint errors",*[float(e) for e in errors])
