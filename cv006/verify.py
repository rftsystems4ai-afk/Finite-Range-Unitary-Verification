from fractions import Fraction as F
def coefficients(n):
    p=[F(1)]
    d=[]
    for j in range(n):
        q=[F(0)]*(len(p)+1)
        for k,v in enumerate(p):
            q[k]+=4*j*j*v/F((2*j+2)*(2*j+1))
            q[k+1]-=4*v/F((2*j+2)*(2*j+1))
        p=q
        d.append(-2*sum(v/F((2*k+1)*(2*k+2)) for k,v in enumerate(p)))
    return d
def sharp(R,c=F(1),K=F(1),mu=F(1)):
    if not isinstance(R,int) or R<1 or c<=0 or K<=0 or mu==0: raise ValueError("invalid parameters")
    return coefficients(2*R)[-1]*mu**2*(c*K)**(4*R)/2**(8*R-1)
if __name__=="__main__":
    expected=[F(1,1920),F(289,464486400),F(6803477,5356234211328000),F(73691749,23310331287699456000)]
    for R,v in enumerate(expected,1):
        assert sharp(R)==v
        assert sharp(R,F(2),F(1,2),F(-3))==9*v
        print(R,v,float(v))
