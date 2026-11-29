class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        dp[1] = 1
        perfect_squares = list()
        i = 1
        while True:
            if i * i <= n:
                perfect_squares.append(i * i)
            else:
                break
            i += 1
        for i in range(1, len(dp)):
            for num in perfect_squares:
                if num > i:
                    break
                dp[i] = min(dp[i], dp[i - num] + 1)
        return dp[-1]

            

        