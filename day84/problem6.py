# 4121. Minimum Cost to Make All Array Elements Equal




def minCost(nums):
    n=len(nums)
    ans=float("inf")
    left_cost=0
    prev=nums[1]
    if nums[1]!=nums[0]:
        left_cost=nums[1]
    for i in range(1,n-1):
        if nums[i+1]!=prev:
            right_cost=nums[i]*(n-i-1)
            ans=min(ans,left_cost+right_cost)
            left_cost=nums[i+1]*(i+1)
            prev=nums[i+1]
    if nums[n-1]==nums[n-2]:
        ans=min(ans,left_cost)
    return ans