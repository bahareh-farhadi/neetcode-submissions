class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            prev_index = (mid - 1 + len(nums)) % len(nums)   
            next_index = (mid + 1) % len(nums)
            if nums[prev_index] > nums[mid] < nums[next_index]:
                return nums[mid]
            else:
                if nums[mid] < nums[-1]:
                    high = mid - 1
                else:
                    low = mid + 1
        
                 