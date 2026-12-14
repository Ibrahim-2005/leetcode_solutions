class Solution(object):
    def longestConsecutive(self, nums):
        nums=set(nums)
        max_length=0
        for i in nums:
            if not i-1 in nums:
                start=i
                length=1
                while start+1 in nums:
                    length+=1
                    start+=1
                max_length=max(max_length,length)
        return max_length
