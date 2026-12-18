# 3500. Minimum Cost to Divide Array Into Subarrays



def minimumCost(nums,cost,k):
    n=len(nums)
    if n==1:
        return (nums[0]+k)*cost[0]
    prefix_cost=[0]
    prefix_nums=[0]
    for i in range(n):
        prefix_cost.append(prefix_cost[-1]+cost[i])
        prefix_nums.append(prefix_nums[-1]+nums[i])
    dp=[float("inf")]*(n+1)
    dp[0]=0
    for j in range(1,n+1):
        for i in range(j):
            c=dp[i]+prefix_nums[j]*(prefix_cost[j]-prefix_cost[i])
            c+=k*(prefix_cost[n]-prefix_cost[i])
            dp[j]=min(dp[j],c)
    return dp[n]