import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = 0
        for pile in piles:
            high = max(high, pile)
        potential = -1
        while low <= high:
            mid = (low + high) // 2 # rate at which we can eat
            hours = 0
            i = 0
            while i < len(piles):
                #print(f"piles[{i}] is {piles[i]}, hours = {hours}")
                hours += math.ceil(piles[i] / mid)
                i += 1
            #print(f"at rate {mid} it took {hours}")
            if hours <= h:
                potential = mid
                high = mid - 1
            elif hours > h:
                low = mid + 1
        return potential


        