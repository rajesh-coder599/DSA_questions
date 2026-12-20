# https://codeforces.com/problemset/problem/2268/A



t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    if k==1:
        print(sum(a))
        continue
    elif n==k:
        print(max(a[0],a[-1]))
        continue
    ans=0
    if k-1<=n-k:
        ans+=sum(a[k-1:n-k+1])
        l=n-k+1
        r=k-2
    else:
        l=k-1
        r=n-k
    while l<n and r>=0:
        ans+=max(a[r],a[l])
        l+=1
        r-=1
    print(ans)