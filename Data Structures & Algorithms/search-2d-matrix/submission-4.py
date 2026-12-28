class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # search rows
        low = 0
        high = len(matrix) - 1
        potential = -1
        while low <= high:
            mid = (low + high) // 2
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] < target:
                potential = mid
                low = mid + 1
            elif matrix[mid][0] > target:
                high = mid - 1
        
        # search columns
        low = 0
        high = len(matrix[0]) - 1
        while low <= high:
            mid = (low + high) // 2
            if matrix[potential][mid] == target:
                return True
            elif matrix[potential][mid] < target:
                low = mid + 1
            elif matrix[potential][mid] > target:
                high = mid - 1
        return False

        