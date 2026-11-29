class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)

        dp = [[0] * 2 for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):

            # Can buy
            pick = -prices[i] + dp[i + 1][0]
            not_pick = dp[i + 1][1]

            dp[i][1] = max(pick, not_pick)

            # Can sell
            sell = prices[i] + dp[i + 1][1]
            hold = dp[i + 1][0]

            dp[i][0] = max(sell, hold)

        return dp[0][1]