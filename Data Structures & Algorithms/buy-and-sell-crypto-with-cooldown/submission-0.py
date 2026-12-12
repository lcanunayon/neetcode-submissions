"""
UNDERSTAND: Bitcoin like problem, find maximum profit
I: Prices array
O: Int rep. profit
E: All 0 -> output 0

MATCH: 2d dynamic programming

PLAN: Have a variable canBuy if buying is allowed at each recursive step
At each step, we can buy only if we dont have a coin, or sell if we own one. These are 2 different decisions
If we buy a coin, we increment index by 2 so we take care of the cooldown


"""

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # State: Buying or selling?
        # If buy -> i + 1
        # If sell -> i + 2

        dp = {} #key=(i, buying) val = max_profit

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            cooldown = dfs(i + 1, buying)
            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                dp[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs(i+2, not buying) + prices[i]
                dp[(i, buying)] = max(sell, cooldown)
            return dp[(i, buying)]
        return dfs(0, True)
        