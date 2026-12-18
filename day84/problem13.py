# 3946. Maximum Number of Items From Sale I



def maximumSaleItems(items,budget):
    from collections import defaultdict
    free_intem=defaultdict(int)
    n=len(items)
    items.sort(key=lambda x:x[1])
    for i in range(n):
        fi=items[i][0]
        temp=0
        for j in range(n):
            fj=items[j][0]
            if fj%fi==0:
                temp+=1
        free_intem[i]=temp
    mx_items=0
    mn=items[0][1]
    for i in range(n):
        if items[i][1]<mn*free_intem[i]:
            if budget>=items[i][1]:
                mx_items+=free_intem[i]
                budget-=items[i][1]
    mx_items+=budget//mn
    return mx_items