# 4107. Count Valid Suffix Sorts I



def countSuffix(nums,target):
    n=len(nums)
    first_mismatch=n-1
    for i in range(n):
        if nums[i]!=target[i]:
            first_mismatch=i
            break
    a=sorted(nums[first_mismatch:],reverse=True)
    if a!=target[first_mismatch:]:
        return 0
    ans=1
    for i in range(first_mismatch,0,-1):
        if target[i]>target[i-1]:
            break
        ans+=1
    return ans