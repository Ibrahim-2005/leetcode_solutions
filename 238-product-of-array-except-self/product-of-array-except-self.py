class Solution(object):
    def productExceptSelf(self, nums):
        result=[1]*len(nums)
        for i in range(len(nums)-1):
            result[i+1]=result[i]*nums[i]
        right=1
        for i in range(len(nums)-1,-1,-1):
            result[i]=result[i]*right
            right=right*nums[i]
        return result       