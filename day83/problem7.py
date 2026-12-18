# 239. Sliding Window Maximum
# leetcode



def maxSlidingWindow(nums,k):
    if k==1:
        return nums
    from collections import deque
    n=len(nums)
    q=deque()
    ans=[]
    for i in range(n):
        while q and q[0]<=i-k:
            q.popleft()
        while q and nums[q[-1]]<=nums[i]:
            q.pop()
        q.append(i)
        if i>=k-1:
            ans.append(nums[q[0]])
    return ans