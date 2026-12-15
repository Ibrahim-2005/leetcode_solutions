class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded=""
        for i in strs:
            encoded=encoded+str(len(i))+"#"+i
        return encoded 
    def decode(self, s: str) -> List[str]:
        result=[]
        i=0
        while i<len(s):
            start=i
            while s[i]!="#":
                i+=1
            length=int(s[start:i])
            i+=1
            word=s[i:length+i]
            result.append(word)
            i+=length
        return result
