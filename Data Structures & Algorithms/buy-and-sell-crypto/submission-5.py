class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0
        left = 0
        lowest_buy = prices[left]
        best_profit = 0

        while left < len(prices):
            lowest_buy = min(lowest_buy, prices[left])
            best_profit = max(prices[left] - lowest_buy, best_profit)
            left+=1 
        return best_profit