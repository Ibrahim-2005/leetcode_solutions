class Solution(object):
    def twoSum(self, nums, target):
        h={}
        for i in range(len(nums)):
            if target-nums[i] in h:
                return(i,h[target-nums[i]])
            else:
                h[nums[i]]=i
