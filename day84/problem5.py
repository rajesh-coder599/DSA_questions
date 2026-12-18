# 4120. Count Dominant Elements




def countDominantElements(nums):
    n=len(nums)
    if n<=1:
        return 1
    ans=0
    if nums[0]>=nums[1]:
        ans+=1
    if nums[n-1]>=nums[n-2]:
        ans+=1
    for i in range(1,n-1):
        if nums[i]>=(nums[i-1]+nums[i+1])/2:
            ans+=1
    return ans