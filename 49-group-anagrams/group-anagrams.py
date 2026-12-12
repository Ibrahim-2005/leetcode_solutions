class Solution(object):
    def groupAnagrams(self, strs):
        h={}
        for i in strs:
            s="".join(sorted(i))
            if s in h:
                h[s].append(i)
            else:
                h[s]=[i]
        result=[]
        for val in h.values():
            result+=[val]
        return result