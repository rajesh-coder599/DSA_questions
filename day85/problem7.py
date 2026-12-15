# https://codeforces.com/contest/2297/problem/B


from collections import defaultdict
def factor(n):
    f=defaultdict(int)
    d=2
    while d*d<=n:
        while n%d==0:
            f[d]+=1
            n//=d
        d+=1
    if n>1:
        f[n]+=1
    return f
t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    if a==b:
        print(-1)
        continue
    fac_a=factor(a)
    fac_b=factor(b)
    best=a*b
    for k,v in fac_a.items():
        if (k not in fac_b) :
            best=min(best,k)
        elif fac_b[k]!=v :
            best=min(best,k**(min(fac_b[k],v)+1))
    for k,v in fac_b.items():
        if (k not in fac_a) :
            best=min(best,k)
        elif fac_a[k]!=v :
            best=min(best,k**(min(fac_a[k],v)+1))
    print(best)