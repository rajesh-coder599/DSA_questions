# 3789. Minimum Cost to Acquire Required Items


def minimumCost(cost1,cost2,costBoth,need1,need2):
    if need1<need2:
        x=(need2-need1)*cost2
    else:
        x=(need1-need2)*cost1
    return min(cost1*need1+cost2*need2,max(need1,need2)*costBoth,min(need2,need1)*costBoth+x)