class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        non_zero_count=0
        for num in nums:
            if num!=0:
                non_zero_count+=1
        i=0
        j=0
        while i<=non_zero_count and j<len(nums):
            if nums[i]!=0:
                i+=1
                j+=1
            else:
                if nums[j]!=0:
                    nums[i]=nums[j]
                    nums[j]=0
                    i+=1
                    j+=1
                else:
                    j+=1
        
        
        