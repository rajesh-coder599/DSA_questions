# https://codeforces.com/problemset/problem/2267/C



t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    prime=set()
    d=2
    while d*d<=x:
        while x%d==0:
            prime.add(d)
            x//=d
        d+=1
    if x>1:
        prime.add(x)
    best=0
    for p in prime:
        s=0
        for v in a:
            if v%p==0:
                s+=v
        best=max(best,s)
    print(best)