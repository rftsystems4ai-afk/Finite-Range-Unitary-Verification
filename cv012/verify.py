from fractions import Fraction as F
from math import prod

def witness(nodes, target):
    if len(nodes)!=len(target) or len(nodes)<2 or len(set(nodes))!=len(nodes): raise ValueError("invalid nodes")
    if not all(0<=x<2 for x in nodes) or not all(0<=p<=1 for p in target): raise ValueError("invalid domain")
    w=[prod((2-z)/(x-z) for j,z in enumerate(nodes) if j!=i) for i,x in enumerate(nodes)]
    norm=sum(map(abs,w))
    b=[v/norm for v in w]
    return b,-sum(v*p for v,p in zip(b,target))

if __name__=="__main__":
    x=[F(0),F(1,2),F(1)]
    p=[(2-t)/4 for t in x]
    g=[v-F(1,100)*(-1)**i for i,v in enumerate(p)]
    b,S=witness(x,g)
    assert sum(map(abs,b))==1
    assert sum(v*q for v,q in zip(b,p))==0
    assert S==F(1,100)
    assert witness(x,p)[1]==0
    print("four exact synthetic witness checks passed")
