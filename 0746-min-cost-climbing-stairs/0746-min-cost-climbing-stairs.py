class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        prev=cost[0]
        curr=cost[1]
        for i in range(2,len(cost)):
            next_step=cost[i]+min(curr,prev)
            prev=curr
            curr=next_step
        return min(prev,curr)        
        