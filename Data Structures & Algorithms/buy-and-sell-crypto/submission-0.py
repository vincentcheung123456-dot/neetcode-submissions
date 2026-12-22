class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float("inf")
        sell = 0
        profit = 0
        for price in prices:
            if price < buy:
                buy = price
                sell = 0
            elif price > sell:
                sell = price
            if profit < sell - buy:
                profit = sell - buy
        return profit
            