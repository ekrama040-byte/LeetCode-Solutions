from collections import defaultdict
class Solution:
    def containsDuplicate(self, nums: list[int])-> bool:
        d = defaultdict(int)
        for i in nums:
            d[i]+=1
        for j in d.values():
            if j > 1:
                return True
        
        return False
       
        
     

        