class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # find max profit (biggest diff in: buy_low -> sell_high)
        
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)

            profit = price - min_price # price (curr sell) - min_price (prev buy)
            
            max_profit = max(max_profit, profit)

        return max_profit

        
        