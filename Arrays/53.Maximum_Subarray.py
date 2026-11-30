class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        curr_sum = max_sum = nums[0] # put them at 0th elem

        for i in nums[1:]: # start from 1 elem
            if curr_sum < 0: # if curr_sum becomes negative we make it 0
                curr_sum = 0
            curr_sum = curr_sum + i
            max_sum = max(curr_sum, max_sum) # we check which is better, current or max
        return max_sum
        
