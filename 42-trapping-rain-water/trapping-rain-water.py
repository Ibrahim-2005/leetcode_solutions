class Solution(object):
    def trap(self, height):
        left=0
        right=len(height)-1
        leftmax=0
        rightmax=0
        total=0
        while left<right:
            if height[left]<height[right]:
                leftmax=max(leftmax,height[left])
                total+=leftmax-height[left]
                left+=1
            else:
                rightmax=max(rightmax,height[right])
                total+=rightmax-height[right]
                right-=1
        return total
        