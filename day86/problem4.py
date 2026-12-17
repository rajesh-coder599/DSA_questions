# 3872. Longest Arithmetic Sequence After Changing At Most One Element



def longestArithmetic(nums):    
    n=len(nums)
    t=nums[0]-nums[1]
    ans=3
    curr_block=1
    prev_block=0
    flag=0
    for i in range(1,n):
        if t==nums[i-1]-nums[i] or flag==1:
            curr_block+=1
            flag=0
        else:
            ans=max(ans,prev_block+curr_block,curr_block+1)
            if (i<n-1 and nums[i-1]-nums[i+1]==2*t) or (nums[i-2]-nums[i]==2*t):
                prev_block=curr_block+1
                curr_block=0
                flag=1
            elif i<n-1 and (nums[i-2]-nums[i])==(nums[i]-nums[i+1])*2:
                prev_block=2
                curr_block=1
                t=nums[i]-nums[i+1]
            else:
                prev_block=1
                curr_block=2
                t=nums[i-1]-nums[i]
    print(curr_block,prev_block)
    ans=max(ans,curr_block+prev_block)
    return ans

a=[1,1,2,3]
print(longestArithmetic(a))