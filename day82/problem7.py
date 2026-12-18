# 3693. Climbing Stairs II



def climbStairs(n,costs):
    sec_prev=costs[0]+1
    if n>1:
        prev=min(sec_prev+costs[1]+1,costs[1]+4)
    else:
        return sec_prev
    if n>2:
        curr=min(
            prev+costs[2]+1,
            sec_prev+costs[2]+4,
            costs[2]+9
        )
    else:
        return prev
    for i in range(3,n):
        temp=min(
            curr+costs[i]+1,
            prev+costs[i]+4,
            sec_prev+costs[i]+9
        )
        sec_prev=prev
        prev=curr
        curr=temp
    return curr