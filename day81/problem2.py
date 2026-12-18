# 462. Minimum Moves to Equal Array Elements II



def minMoves2(nums):
    n=len(nums)
    nums.sort()
    target=nums[n//2]
    ans=0
    for i in nums:
        ans+=abs(i-target)
    return ans