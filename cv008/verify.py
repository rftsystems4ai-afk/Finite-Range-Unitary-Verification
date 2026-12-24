from fractions import Fraction as F
from math import prod

def witness(nodes, values, boundary=F(2)):
    if len(nodes)!=len(values) or len(nodes)<2 or len(set(nodes))!=len(nodes):
        raise ValueError("distinct nodes and matching values required")
    if not all(0<=x<boundary for x in nodes):
        raise ValueError("nodes outside domain")
    w=[prod((boundary-z)/(x-z) for j,z in enumerate(nodes) if i!=j) for i,x in enumerate(nodes)]
    return w,max(F(0),-sum(a*b for a,b in zip(w,values))/sum(map(abs,w)))

if __name__=="__main__":
    nodes=[F(0),F(1,2),F(1)]
    p=lambda x:(2-x)/4
    E=F(1,100)
    values=[p(x)-E*(-1)**i for i,x in enumerate(nodes)]
    w,bound=witness(nodes,values)
    assert w==[F(3),F(-8),F(6)]
    assert bound==E
    assert sum(a*p(x) for a,x in zip(w,nodes))==0
    print("weights",w,"exact lower bound",bound)
    print("Synthetic alternating witness: 3 assertions passed")
