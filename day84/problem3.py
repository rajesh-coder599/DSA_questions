# 4117. Minimum Range After Sum Operations




def minRange(a,b,c):
    x=max(a,b,c)
    y=min(a,b,c)
    z=a+b+c-x-y
    if (x-y)>z:
        return z
    return x-y