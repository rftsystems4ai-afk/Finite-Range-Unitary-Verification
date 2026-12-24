from fractions import Fraction as F
def coefficients(n):
    p=[F(1)]
    d=[F(0)]
    for j in range(n):
        q=[F(0)]*(len(p)+1)
        for k,v in enumerate(p):
            q[k]+=4*j*j*v/F((2*j+2)*(2*j+1))
            q[k+1]-=4*v/F((2*j+2)*(2*j+1))
        p=q
        d.append(-2*sum(v/F((2*k+1)*(2*k+2)) for k,v in enumerate(p)))
    return d
def boundary(n):
    if n<1: raise ValueError("positive degree required")
    d=coefficients(n)
    a=[F(1),-1-d[1]]+[d[j-1]-d[j] for j in range(2,n+1)]
    value=sum(a)
    assert value==-d[n] and value<0
    return value
if __name__=="__main__":
    for n in range(1,17):
        print(n,boundary(n))
