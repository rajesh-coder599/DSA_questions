# 2104. Sum of Subarray Ranges


def subArrayRanges(nums):
    n=len(nums)
    if n==1:
        return 0
    mx=0
    st=[]
    freq=[]
    x=0
    for num in nums:
        cnt=1
        while st and st[-1]<=num:
            x-=(st[-1])*freq[-1]
            cnt+=freq[-1]
            freq.pop()
            st.pop()
        x+=num*cnt
        mx+=x
        st.append(num)
        freq.append(cnt)
    mn=0
    st.clear()
    freq.clear()
    x=0
    for num in nums:
        cnt=1
        while st and st[-1]>=num:
            x-=(st[-1])*freq[-1]
            cnt+=freq[-1]
            freq.pop()
            st.pop()
        x+=num*cnt
        mn+=x
        st.append(num)
        freq.append(cnt)
    return mx-mn
arr=[4,-2,-3,4,1]
print(subArrayRanges(arr))