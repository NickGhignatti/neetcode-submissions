class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start = 0
        index = 1
        profit = 0

        while index < len(prices):
            if prices[start] < prices[index]:
                profit = max(profit, prices[index] - prices[start])
            else:
                start = index
            index += 1

        return profit