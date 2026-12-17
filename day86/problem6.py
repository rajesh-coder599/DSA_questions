# https://codeforces.com/problemset/problem/2244/D



t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    prefix=[a[0]]
    for i in range(1,n):
        prefix.append(prefix[i-1]+a[i])
    b.sort()
    ans=0
    prev=0
    for i in b:
        ans+=abs(prefix[i-1]- (0 if prev==0 else prefix[prev-1]))
        prev=i
    ans+=prefix[-1]-(0 if prev==0 else prefix[prev-1])
    print(ans)