class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(s)<len(p):
            return []
        k=len(p)
        q=Counter(p)
        t=Counter(s[:k])
        count=0
        counts=[]
        
        # for i in range(k) :
        #     q[p[i]]=q.get(p[i],0) + 1
        #     t[s[i]]=t.get(s[i],0) + 1
        if t==q:
            counts.append(0)
        for right in range(k,len(s)):
           t[s[right]]=t.get(s[right],0)+1
           old=s[right-k]
           t[old]-=1
           if t[old]==0:
            del t[old]
           if t==q:
            counts.append(right-k+1) 
        return counts

