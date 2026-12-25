# 4150. Count Good Arrays



def countGoodArrays(nums):
    n=len(nums)
    mod=1000000007
    mx=max(nums)
    dp=[0]*(mx+2)
    for x in range(1,nums[0]+1):
        dp[x]=1
    for i in range(1,n):
        new=[0]*(mx+2)
        for j in range(1,nums[i]+1):
            new[j]=(dp[j-1]+dp[j]+dp[j+1])%mod
        dp=new
    return sum(dp)%mod