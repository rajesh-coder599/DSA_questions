# 3411. Maximum Subarray With Equal Products



def maxLength(nums):
    n=len(nums)
    def hcf(a,b):
        while b>0:
            a,b=b,a%b
        return a
    ans=2
    curr_prod=1
    i=0
    for j in range(n):
        while hcf(curr_prod,nums[j])>1:
            curr_prod/=nums[i]
            i+=1
        curr_prod*=nums[j]
        ans=max(ans,j-i+1)
    return ans