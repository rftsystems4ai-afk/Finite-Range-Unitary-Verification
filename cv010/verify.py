from math import cos, pi, isclose
def extrema(n):
    if not isinstance(n,int) or n<2: raise ValueError("degree must be at least two")
    return [(1-cos(j*pi/n))/2 for j in range(n+1)]
def cheb(n,x):
    a,b=1.0,x
    if n==0:return a
    for _ in range(1,n):a,b=b,2*x*b-a
    return b
def derivative(n,t):
    x=2*t-1
    a,b=1.0,2*x
    for _ in range(1,n-1):a,b=b,2*x*b-a
    return 2*n*b
if __name__=="__main__":
    for n in (2,4,6,8):
        nodes=extrema(n)
        assert all(a<b for a,b in zip(nodes,nodes[1:]))
        assert all(isclose(cheb(n,2*t-1),(-1)**(n-j),abs_tol=1e-12) for j,t in enumerate(nodes))
        assert all(abs(derivative(n,t))<1e-10 for t in nodes[1:-1])
        print(n,len(nodes)-2,"interior stationary nodes")
