class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        dp = [0] * (high + 1)

        for length in range(high, -1, -1):
            if length >= low:
                dp[length] += 1

            if length + zero <= high:
                dp[length] += dp[length + zero]

            if length + one <= high:
                dp[length] += dp[length + one]

            dp[length] %= 10**9 + 7

        return dp[0]