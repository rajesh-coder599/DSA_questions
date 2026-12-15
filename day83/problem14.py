# https://codeforces.com/contest/2285/problem/C



t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    if n==1:
        print(arr[0])
        continue
    arr.sort(reverse=True)
    mod=1000000007
    ans=1
    flag=0
    for i in range(n):
        if (i<n-1 and arr[i]==arr[i+1]) or (i>0 and arr[i]==arr[i-1]) or flag==1:
            flag=0
            continue
        if i==n-1:
            ans+=arr[i]-1
        else:
            ans+=abs(arr[i]-arr[i+1])
        ans=ans%mod
    print(ans)
