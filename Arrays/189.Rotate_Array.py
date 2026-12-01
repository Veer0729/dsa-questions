class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        n = len(nums)
        k = k % n # we take the k nums of elem out

        nums.reverse() # we reverse the complete list
        # [7,6,5,4,3,2,1]

        nums[k:] = reversed(nums[k:]) # we reverse the elems after k
        # [7,6,5,1,2,3,4]

        # nums[:k] = reversed(nums[:k]) # we reverse the nums before k
        # [5,6,7,1,2,3,4]
        
