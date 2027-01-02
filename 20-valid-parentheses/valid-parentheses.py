class Solution(object):
    def isValid(self, s):
        brackets={")":"(","]":"[","}":"{"}
        stack=[]
        for brac in s:
            if brac in brackets:
                if not stack:
                    return False
                if stack[-1]!=brackets[brac]:
                    return False
                stack.pop()
            else:
                stack.append(brac)
        return not stack