# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element


def longestSubarray(nums):
    n=len(nums)
    if n<=2:
        return n
    ans=2
    prev_block=0
    curr_block=1
    for i in range(1,n):
        if nums[i]>=nums[i-1]:
            curr_block+=1
        else:
            ans=max(prev_block+curr_block,ans,curr_block+1)
            if (i>=2 and nums[i]>=nums[i-2]) or (i<n-1 and nums[i-1]<=nums[i+1]) or i==n-1 or i==1:
                prev_block=curr_block
                curr_block=1
            else:
                prev_block=1
                curr_block=1
    ans=max(ans,prev_block+curr_block,curr_block+1)
    return ans