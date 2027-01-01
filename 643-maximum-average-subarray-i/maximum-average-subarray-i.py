class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if len(nums)<k:
            return 0
        window_average=sum(nums[:k])/k
        max_average=window_average
        for i in range(k,len(nums)):
            window_average=(window_average*k +nums[i]-nums[i-k])/k
            max_average=max(window_average,max_average)
        return max_average
