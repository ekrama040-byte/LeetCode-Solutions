class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # for i in range (len(s)-1):
        #     for j in range (len(t)-1):
        #         if s[i]!=t[j]:
        #             return False
        #     return True
        
        i=0
        j=0
        while(i<len(s) and j<len(t)):
            if s[i]==t[j]:
                i+=1
            j+=1
        return i==len(s)
           



        