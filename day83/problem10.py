# 4113. Game of Divisible Sums
# leetcode



def maxDifference(nums):
    n=len(nums)
    memo={}
    def solve(i,s):
        if i>=n:
            return 0
        if (i,s) in memo:
            return memo[(i,s)]
        one=nums[i]*s
        two=0
        if i<n-1:
            two+=(nums[i]+nums[i+1])*s
            if two%3==0:
                two+=solve(i+2,s*-1)
            else:
                two+=solve(i+2,s)
        if one%3==0:
            one+=solve(i+1,s*-1)
        else:
            one+=solve(i+1,s)

        if s==1:
            memo[(i,s)]=max(one,two)
        else:
            memo[(i,s)]=min(one,two)
        return memo[(i,s)]
    return solve(0,1)