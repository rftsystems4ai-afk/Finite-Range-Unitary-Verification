from fractions import Fraction as F

def certify(j,theta):
    if not j: raise ValueError("empty quotient")
    lo=j[0]+sum(min(F(0),v) for v in j[1:])
    hi=j[0]+sum(max(F(0),v) for v in j[1:])
    return lo>=0 and theta**2*hi<=1,lo,hi

if __name__=="__main__":
    j=[F(1),-F(1,3),-F(1,15),-F(31,945)]
    ok,lo,hi=certify(j,F(1,100))
    assert ok and lo==F(536,945) and hi==1
    assert not certify([F(1),-F(2)],F(1,100))[0]
    assert not certify(j,F(2))[0]
    print("quotient bounds",lo,hi)
    print("three assertions passed")
