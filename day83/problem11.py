# 1524. Number of Sub-arrays With Odd Sum
# leetcode



def numOfSubarrays(arr):
    mod=1000000007
    ans=0
    even=0
    odd=0
    prefix_sum=0
    for i in arr:
        prefix_sum+=i
        if prefix_sum%2==0:
            even+=1
            ans+=odd
        else:
            odd+=1
            ans+=even+1
        ans=ans%mod
    return ans