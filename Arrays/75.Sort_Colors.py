class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        low, mid, high = 0, 0, len(nums) -1
        # we have 3 pointers: low for 0, mid for 1 and high for 2

        while mid <= high:
            if nums[mid] == 0: # if mid's elem is 0 we swap it with low's elem
                nums[mid], nums[low] = nums[low], nums[mid]
                low +=1 # then both of them go ahead
                mid +=1
            elif nums[mid] == 1: # if it's 1 we do nothing
                mid +=1
            else:
                nums[mid], nums[high] = nums[high], nums[mid] # last option to swap woth the high
                high -=1 # move it ahead one position
            
