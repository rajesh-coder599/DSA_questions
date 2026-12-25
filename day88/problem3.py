# 4144. Sum of Subarray Extremum Ratios I



def extremumRatioSum(nums):
    n=len(nums)
    ans=0
    for i in range(n):
        mx=0
        mn=float("inf")
        for j in range(i,n):
            mx=max(mx,nums[j])
            mn=min(mn,nums[j])
            ans+=mx/mn
    return ans