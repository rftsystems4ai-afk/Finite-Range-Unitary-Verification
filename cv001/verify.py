"""CV-001: exact rational Laurent-unitary example, no dependencies."""
from fractions import Fraction as F

def corr(a,b,k):
    return sum((v*b.get(j-k,F(0)) for j,v in a.items()),F(0))

def verify(a,b,R):
    if any(abs(j)>R for j in set(a)|set(b)):
        return False
    return all(corr(a,a,k)+corr(b,b,k)==int(k==0)
               for k in range(-2*R,2*R+1))

if __name__=="__main__":
    a={-1:F(1,2),1:F(-1,2)}
    b={-1:F(1,2),1:F(1,2)}
    assert verify(a,b,1)
    assert not verify(a,{1:F(1)},1)
    assert not verify(a,b,0)
    print("Exact Laurent coefficient checks: 3 passed")
    print("A coefficients:",a,"B coefficients:",b)
