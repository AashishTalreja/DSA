class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        if target in nums:
            return 1
        
        arr=[0]*len(nums)
        s=0

        for i in range(len(nums)):
            s+=nums[i]
            arr[i]=s

        res=sys.maxsize

        for i in range(len(nums)):
            if i==0:
                index=bisect.bisect_left(arr,target)
            else:
                index=bisect.bisect_left(arr,target+arr[i-1])
            if index<len(nums):
                res=min(res,index-i+1)
            
        if res==sys.maxsize:
            return 0
        else:
            return res