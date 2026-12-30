class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0
        left = 0
        right = 1
        lowest_buy = prices[left]
        best_profit = max(0,prices[right]-prices[left])

        while right < len(prices):
            lowest_buy = min(lowest_buy, prices[left])
            best_profit = max(prices[right] - lowest_buy, best_profit)
            left+=1 
            right+=1
        return best_profit