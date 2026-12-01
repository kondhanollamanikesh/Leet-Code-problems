class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)

        dp = [[[0] * (k+1) for _ in range(2)] for _ in range(n + 1)]
        
        for i in range(n-1,-1,-1):
            for buy in range(2):
                for cap in range(1, k+1):

                    if buy == 1:
                        pick = -prices[i] + dp[i + 1][0][cap]
                        not_pick = dp[i + 1][1][cap]

                        dp[i][buy][cap] = max(pick, not_pick)

                    else:
                        sell = prices[i] + dp[i + 1][1][cap - 1]
                        hold = dp[i + 1][0][cap]

                        dp[i][buy][cap] = max(sell, hold)

        return dp[0][1][k]