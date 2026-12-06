class Solution:
    

    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount==0:
            return amount
        
        dp=[[float("inf") for _ in range(amount+1)] for _ in range(len(coins)+1)]
        for i in range(len(coins) + 1):
            dp[i][0] = 0
        for i in range(len(coins)-1,-1,-1):
            for j in range(amount+1):
                pick = float("inf")
                if coins[i]<=j:
                    pick=dp[i][j-coins[i]]+1
                not_pick=dp[i+1][j]
                dp[i][j] = min(pick, not_pick) 
        res = dp[0][amount]

        if res == float("inf"):
            return -1
        return res
        