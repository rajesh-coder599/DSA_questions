# 4149. Sum of Subarray Extremum Ratios III


def extremumRatioSum(nums):
    n=len(nums)
    if n==1:
        return 1
    ans=1
    cnt=1
    for i in range(1,n):
        if nums[i]==nums[i-1]:
            cnt+=1
        else:
            cnt=1
        ans+=cnt
    return ans