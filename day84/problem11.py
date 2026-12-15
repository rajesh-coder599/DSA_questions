# https://codeforces.com/problemset/problem/2274/B



t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    mn=a[0]
    mx=a[0]
    ans=a[0]
    for i in range(1,n):
        num=a[i]
        ans=max(ans,num,num-mn,num+mx)
        mx=max(num,mx+num,2*mx+num)
        mn=min(num,num+mn,2*mn+num)
    print(ans)