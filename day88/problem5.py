# 4146. Maximum Score With Switching and Decay Penalties I



def maxScore(events,transitionCost,decay):
    n=len(events)
    memo=[[[-1 for _ in range(n)] for _ in range(3)] for _ in range(n)]
    def solve(i,prev,k):
        if i==n:
            return 0
        if memo[i][prev][k]!=-1:
            return memo[i][prev][k]

        score=-float("inf")
        for curr in range(3):

            if i==0:
                score=max(score,events[i][curr]+solve(i+1,curr,1))
            else:
                if prev==curr:
                    score=max(score,events[i][curr]-decay[curr]*k+solve(i+1,curr,k+1))
                else:
                    score=max(score,events[i][curr]-transitionCost[prev][curr]+solve(i+1,curr,1))
        memo[i][prev][k]=score
        return score
    
    return solve(0,-1,0)


e=[[6,4,-5],[-2,5,0],[-4,-4,-4]]
t=[[0,553,970],[965,0,674],[273,434,0]]
d=[988,7,295]
print(maxScore(e,t,d))

