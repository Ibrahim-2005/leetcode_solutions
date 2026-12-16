class Solution(object):
    def maxArea(self, height):
        left=0
        right=len(height)-1
        area=0
        while left < right:
            h=min(height[left],height[right])
            a=(right-left)*h
            area=max(area,a)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return area
        