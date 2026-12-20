
class Solution:
    def containsDuplicate(self, nums: list[int])-> bool:
        prevHash={}
        for x in nums:
            prevHash[x]=prevHash.get(x,0)+1
           
        
        for v in prevHash.values():
            if v > 1:
                return True
        return False

        