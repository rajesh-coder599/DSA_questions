# https://codeforces.com/contest/2297/problem/D1


def gcd(a,b):
    while b>0:
        a,b=b,a%b
    return a
t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    a=list(map(int,input().split()))
    g=gcd(n-1,m)
    best=n*(m-1)
    s=sum(a)
    ans=best-(best-s)%g
    print(ans)