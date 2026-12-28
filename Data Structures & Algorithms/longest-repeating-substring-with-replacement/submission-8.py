class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        low = 0
        high = 0
        seen = dict() # key: letter, val: frequency
        max_freq = 0
        max_len = 0
        while high < len(s):
            if s[high] not in seen:
                seen[s[high]] = 1
            else:
                seen[s[high]] += 1
            max_freq = max(max_freq, seen[s[high]])
            if high - low + 1 - max_freq <= k:
                max_len = max(max_len, high - low + 1)
                high += 1
            else:
                while low <= high:
                    seen[s[low]] -= 1
                    if seen[s[low]] == 0:
                        del seen[s[low]]
                    low += 1
                    max_freq = 0
                    for val in seen.values():
                        max_freq = max(max_freq, val)
                    if high - low + 1 - max_freq <= k:
                        break
                high += 1
        return max_len
                    




        