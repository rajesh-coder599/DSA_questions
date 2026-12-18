# 4116. Assign Umbrella on Rainy Days



def assignUmbrella(rain):
    a=0
    b=0
    n=len(rain)
    ans=[]
    for i in range(n-1):
        if rain[i]==1:
            if rain[i+1]==1:
                if a<=b:
                    ans.append("Alice")
                    a+=1
                else:
                    ans.append("Bob")
                    b+=1
            else:
                ans.append("Bob")
                b+=1
        else:
            ans.append("None")
    if rain[n-1]==1:
            ans.append("Bob")
            b+=1
    else:
        ans.append("None")
    return ans