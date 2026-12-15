# https://codeforces.com/contest/2285/problem/A


t=int(input())
for _ in range(t):
    n=int(input())
    if n<=3:
        print(-1)
        continue
    ans=list(range(1,n+1))
    ans[0],ans[3]=ans[3],ans[0]
    print(*ans)