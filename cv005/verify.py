from fractions import Fraction as F
def cheb(m):
    if m<0: raise ValueError("negative degree")
    a,b=[F(1)],[F(-1),F(2)]
    if m==0:return a
    for _ in range(1,m):
        c=[F(0)]*(len(b)+1)
        for j,v in enumerate(b):c[j]-=2*v;c[j+1]+=4*v
        for j,v in enumerate(a):c[j]-=v
        a,b=b,c
    return b
def monic(m):
    if m<1:raise ValueError("positive degree required")
    return [v/F(2**(2*m-1)) for v in cheb(m)]
if __name__=="__main__":
    for m in range(1,10):
        p=monic(m)
        assert p[-1]==1
        assert sum(p)==F(1,2**(2*m-1))
        assert p[0]==F((-1)**m,2**(2*m-1))
        print(m,F(1,2**(2*m-1)))
