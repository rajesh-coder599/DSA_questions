# 4147. Sum of Subarray Extremum Ratios II


## wrong ans but still pushing it ......
def extremumRatioSum(nums):
    n=len(nums)
    if n==1:
        return 1
    mn_sum=[]
    freq=[]
    x=0
    st=[]
    for num in nums:
        cnt=1
        while st and st[-1]>=num:
            x-=(1/st[-1])*freq[-1]
            cnt+=freq[-1]
            freq.pop()
            st.pop()
        st.append(num)
        x+=(1/num)*cnt
        freq.append(cnt)
        mn_sum.append(x)
    mx_sum=[]
    x=0
    st.clear()
    freq.clear()
    for num in nums:
        cnt=1
        while st and st[-1]<=num:
            x-=(st[-1])*freq[-1]
            cnt+=freq[-1]
            freq.pop()
            st.pop()
        st.append(num)
        freq.append(cnt)
        x+=num*cnt
        mx_sum.append(x)
    mx=nums[0]
    mn=nums[0]
    ans=1
    for i in range(1,n):
        new_mx=max(mx,nums[i])
        new_mn=min(mn,nums[i])
        if new_mn==mn and new_mx==mx:
            ans+=ans+1
        elif mx!=new_mx:
            ans+=new_mx*mn_sum[i]
            mx=new_mx
        else:
            ans+=mx_sum[i]/new_mn
            mn=new_mn
    print(mn_sum)
    print(mx_sum)
    return ans

arr=[1,3,2]
print(extremumRatioSum(arr))