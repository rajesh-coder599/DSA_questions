# 2243. Calculate Digit Sum of a String
# leetcode



def digitSum(s,k):
    while len(s)>k:
        new_s=""
        block_sum=0
        block_size=0
        for i in s:
            block_size+=1
            block_sum+=int(i)
            if block_size==k:
                new_s+=str(block_sum)
                block_sum=0
                block_size=0
        if block_size>0:
            new_s+=str(block_sum)
        s=new_s
    return s