class Solution:
    def mySqrt(self, x: int) -> int:
        low = 0
        high = x // 2 + 1
        potential = -1
        while low <= high:
            mid = (low + high) // 2
            curr = mid ** 2
            if curr == x:
                return mid
            elif curr < x:
                potential = mid
                low = mid + 1
            elif curr > x:
                high = mid - 1
        return potential

        