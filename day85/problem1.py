# https://codeforces.com/contest/2292/problem/D



t=int(input())
for _ in range(t):
    n=int(input())
    left=list(map(int,input().split()))
    right=list(map(int,input().split()))
    dp=[[0,0] for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        dp[i][1]=max(left[i]-right[i]+dp[i+1][1],dp[i+1][0])
        dp[i][0]=min(right[i]-left[i]+dp[i+1][0],dp[i+1][1])
    ans=dp[0][1]
    if ans>0:
        print("Sunny")
    elif ans<0:
        print("Aubrey")
    else:
        print("Draw")