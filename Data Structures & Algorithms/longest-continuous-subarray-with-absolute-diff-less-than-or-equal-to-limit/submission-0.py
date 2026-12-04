import heapq
class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        min_heap=list()
        max_heap=list()
        max_len=0
        low=0
        high=0
        while high<len(nums):
            heapq.heappush(min_heap, nums[high])
            heapq.heappush(max_heap, -nums[high])
            if abs(min_heap[0]+max_heap[0])<=limit:
                max_len=max(max_len, high-low+1)
                high+=1
            else:
                while low<=high and abs(min_heap[0]+max_heap[0])>limit:
                    min_heap.remove(nums[low])
                    max_heap.remove(-nums[low])
                    heapq.heapify(min_heap)
                    heapq.heapify(max_heap)
                    low+=1
                high+=1
        return max_len
        