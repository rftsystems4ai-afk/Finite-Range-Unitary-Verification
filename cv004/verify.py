from fractions import Fraction as F
def construct(q,theta,n):
    if n<2 or len(q)!=n or q[0]<F(3,4): raise ValueError("invalid Taylor input")
    B=max([F(1)]+[abs(v) for v in q])
    delta=min(F(1),1/(4*B*(n-1)))
    M=B*(2**n-1)
    C=M/delta**n
    if theta**2*(M+C*2**n)>1: raise ValueError("theta outside sufficient admissibility bound")
    return [theta**2*v for v in q]+[theta**2*C]
if __name__=="__main__":
    p=construct([F(1),-F(2,3)],F(1,100),2)
    assert p==[F(1,10000),-F(1,15000),F(3,625)]
    for j in range(201):
        y=F(j,100)
        assert 0<=sum(v*y**k for k,v in enumerate(p))<=1
    print("201 rational grid checks passed; analytic bound checked")
    try: construct([F(1),-F(2,3)],F(1),2)
    except ValueError: print("large theta correctly rejected")
    else: raise AssertionError("negative control failed")
