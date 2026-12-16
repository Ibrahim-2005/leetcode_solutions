class Solution(object):
    def threeSum(self, nums):
        nums=sorted(nums)
        result=[]
        for i in range(len(nums)):
            fixed=i
            if i>0 and nums[i]==nums[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while left<right:
                total=nums[fixed]+nums[left]+nums[right]
                if total==0:
                    result.append([nums[fixed],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total>0:
                    right-=1
                else:
                    left+=1
        return result