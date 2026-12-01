class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        high = nums[0]
        total = nums[0]
        
        for num in nums[1:]: 
            if total < 0: 
                total = 0
            
            total += num
            high = max(high, total)
        return high
        