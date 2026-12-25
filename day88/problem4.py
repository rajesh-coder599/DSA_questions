# 4145. Count Subarrays With Exactly Two Equal Endpoints




def countSubarrays(nums):
    from collections import defaultdict
    freq=defaultdict(int)
    for num in nums:
        freq[num]+=1
    ans=0
    for v in freq.values():
        ans+=v-1
    return ans