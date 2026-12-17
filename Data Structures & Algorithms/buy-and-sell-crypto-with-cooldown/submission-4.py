class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[-1 , -1] for _ in range(len(prices))]

        def dfs(index, buy):
            if index >= len(prices):
                return 0
            if dp[index][buy] != -1:
                return dp[index][buy]
            
            if buy:
                best = -prices[index] + dfs(index + 1, not buy)
            if not buy:
                best = prices[index] + dfs(index + 2 , not buy)

            best = max(best, dfs(index + 1, buy))
            dp[index][buy] = best

            return best
        return dfs(0 , True)

        