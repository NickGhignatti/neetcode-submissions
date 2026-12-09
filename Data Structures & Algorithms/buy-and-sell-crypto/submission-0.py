class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start = 0
        index = 1
        profit = 0

        while index < len(prices):
            while index < len(prices) and prices[index] > prices[start]:
                profit = max(profit, prices[index] - prices[start])
                index += 1

            start = index
            index += 1

        return profit