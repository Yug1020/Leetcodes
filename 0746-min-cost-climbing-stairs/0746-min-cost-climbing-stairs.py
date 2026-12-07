class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        # cost.append(0)
        n = len(cost)

        if n == 1:
            return cost[0]
        
        if n == 2:
            return min(cost)
        
        dp = [cost[0], cost[1]]
    
        for i in range(2, n):
            oneStep = dp[i - 1] + cost[i]
            twoStep = float("inf")
            if i - 2 >= 0:
                twoStep = dp[i - 2] + cost[i]
            
            dp.append(min(oneStep, twoStep))
        
        return min(dp[-1], dp[-2])
