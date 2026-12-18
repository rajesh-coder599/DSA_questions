# 1385. Find the Distance Value Between Two Arrays



def findTheDistanceValue(arr1,arr2,d):
    arr2.sort()
    n=len(arr2)
    def lb(target):
        l=0
        r=n-1
        while l<r:
            mid=(l+r)//2
            if arr2[mid]<target:
                l=mid+1
            else:
                r=mid
        return l
    ans=0
    for i in arr1:
        idx=lb(i)
        if abs(i-arr2[idx])>d and abs(i-arr2[idx-1])>d:
            ans+=1
    return ans