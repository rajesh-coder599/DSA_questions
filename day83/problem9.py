# 4112. Maximize Score After Zeroing Subtrees
# leetcode



def maxScore(parent,op,score):
    n=len(parent)
    chilldren=[[] for _ in range(n)]
    for i in range(1,n):
        chilldren[parent[i]].append(i)
    def solve(node):
        if not chilldren[node]:
            return
        for ch in chilldren[node]:
            solve(ch)
        mn=float("inf")
        sm=0
        for child in chilldren[node]:
            mn=min(score[child],mn)
            sm+=score[child]
        if op[node]==1 or mn<0:
            sm-=mn
        score[node]+=sm
    solve(0)
    return score[0]
p=[-1,2,0,1]
o=[0,0,0,0]
s=[0,5,0,7]
print(maxScore(p,o,s))