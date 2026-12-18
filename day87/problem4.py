# https://codeforces.com/problemset/problem/2021/B

from collections import defaultdict
t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    cnt=[0]*(n+1)
    for v in a:
        if v<=n:
            cnt[v]+=1
    mex=0
    for i in range(n):
        if cnt[i]==0:
            break
        mex+=1
        if i+x<=n:
            cnt[i+x]+=cnt[i]-1
    print(mex)