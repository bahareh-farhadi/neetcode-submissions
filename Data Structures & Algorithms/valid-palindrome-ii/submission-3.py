class Solution:
    def check(self, s, start_index, end_index):
        low = start_index
        high = end_index
        while low < high:
            if s[low] != s[high]:
                return False
            low += 1
            high -= 1
        return True
    def validPalindrome(self, s: str) -> bool:
        low = 0
        high = len(s) - 1
        while low < high:
            if s[low] != s[high]:
                return self.check(s, low, high - 1) or self.check(s, low + 1, high)
            else:
                low += 1
                high -=1
        return True
        