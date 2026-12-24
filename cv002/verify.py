from fractions import Fraction as F
def coefficients(n):
    p=[F(1)]
    out=[]
    for j in range(n):
        q=[F(0)]*(len(p)+1)
        for k,v in enumerate(p):
            q[k]+=4*j*j*v/F((2*j+2)*(2*j+1))
            q[k+1]-=4*v/F((2*j+2)*(2*j+1))
        p=q
        out.append(-2*sum(v/F((2*k+1)*(2*k+2)) for k,v in enumerate(p)))
    return out
if __name__=="__main__":
    d=coefficients(8)
    assert d[:4]==[F(1,3),F(1,15),F(31,945),F(289,14175)]
    assert all(a>b>0 for a,b in zip(d,d[1:]))
    for j,v in enumerate(d,1):
        print(j,v)
