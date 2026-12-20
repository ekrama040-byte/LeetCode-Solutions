class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        #[1,2,2]
       # [1,1,2,10]
        
        for i in range(len(nums)-2):
            j=i+1
            k=i+2
            if nums[k] + nums[j] > nums[i]:
                return  nums[i]+nums[j]+nums[k]
        return 0
        