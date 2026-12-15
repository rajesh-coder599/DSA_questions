# https://codeforces.com/problemset/problem/2276/C


t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    prefix=[0]*(n+1)
    for i in range(1,n+1):
        prefix[i]=(prefix[i-1]+a[i-1])%k
    freq=[0]*k
    ans=0
    for i in range(n+1):
        j=i-k-1
        if j>=0:
            freq[prefix[j]]+=1
        ans+=freq[prefix[i]]
    print(ans)