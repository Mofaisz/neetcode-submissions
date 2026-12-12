class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d = {}
        for c in s:
            if c not in d:
                d[c]=1
            else:
                d[c]+=1
        for a in t:
            if a not in d:
                return False
            else:
                d[a]-=1
        for k,v in d.items():
            if v!=0:
                return False
        return True
        
        
        
        

        
        