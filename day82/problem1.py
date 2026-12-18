# 4102. Count Valid Substrings I




def countValidSubstrings(s):
    x=0
    n=len(s)
    if n<=2:
        return 3**(n-1)
    ans=0
    for i in range(n):
        if i<=1:
            x+=1
            ans+=1
            continue
        if s[i]=="c" and s[i-1]=="b" and s[i-2]=="a":
            x=2
            ans+=x
        else:
            x+=1
            ans+=x
    return ans