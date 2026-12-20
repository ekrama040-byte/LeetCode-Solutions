
class Solution:
    def containsDuplicate(self, nums: list[int])-> bool:
        x =set(nums)
        if len(x)!=len(nums):
            return True
        return False
           
        
     

        