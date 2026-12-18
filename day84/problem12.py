# 3934. Smallest Unique Subarray



def smallestUniqueSubarray(nums):
    from collections import defaultdict
    n=len(nums)
    base=max(nums)+1
    mod=1000000007
    def check(m):
        freq=defaultdict(int)
        has=0
        x=pow(base,m-1,mod)
        for j in range(n):
            has=(has*base+nums[j])%mod
            if j>=(m-1):
                freq[has]+=1
                has=(has-x*(nums[j-m+1]))%mod
        for v in freq.values():
            if v==1:
                return True
        return False
    ans=n
    l=1
    r=n
    while l<=r:
        mid=(l+r)//2
        if check(mid):
            ans=mid
            r=mid-1
        else:
            l=mid+1
    return ans