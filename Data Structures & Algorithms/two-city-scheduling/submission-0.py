class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        n = len(costs)//2

        dp = [[-1 for _  in range(n + 1)] for _ in range(n + 1)]

        def dfs(i , a_count, b_count):
            if i == len(costs):
                return 0
            if dp[a_count][b_count] != -1:
                return dp[a_count][b_count]
            
            dp[a_count][b_count] = float('inf')

            if a_count < n:
                dp[a_count][b_count] = costs[i][0] + dfs(i + 1, a_count + 1, b_count)

            if b_count < n:
                 dp[a_count][b_count] = min(dp[a_count][b_count], costs[i][1] + dfs(i + 1, a_count, b_count + 1))
            
            return dp[a_count][b_count]

        return dfs(0, 0 , 0)