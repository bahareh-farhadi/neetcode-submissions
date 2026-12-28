class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        low = 0
        high = 0
        curr_sum = 0
        min_len = float('inf')
        while high < len(nums):
            curr_sum += nums[high]
            if curr_sum < target:
                high += 1
            else:
                while curr_sum >= target and low <= high:
                    min_len = min(min_len, high - low + 1)
                    curr_sum -= nums[low]
                    low += 1
                high += 1
        if min_len == float('inf'):
            return 0
        else:
            return min_len

        