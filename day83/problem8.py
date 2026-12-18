# 4111. Count Consistent Subarrays I
# leetcode



def countConsistent(nums):
    n=len(nums)
    ans=0
    for i in range(n):
        andd=nums[i]
        mn=nums[i]
        ans+=1
        for j in range(i+1,n):
            andd=andd&nums[j]
            mn=min(mn,nums[j])
            if andd==mn:
                ans+=1
    return ans