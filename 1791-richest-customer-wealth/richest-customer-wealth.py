class Solution(object):
    def maximumWealth(self, accounts):
        rich=0
        for i in accounts:
            if sum(i)>rich:
                rich=sum(i)
        return rich
        