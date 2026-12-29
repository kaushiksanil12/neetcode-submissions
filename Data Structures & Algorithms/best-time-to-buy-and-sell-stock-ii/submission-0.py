class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy=prices[0]
        profit=0
        for sell in prices[1:]:
            temp=0
            if sell>buy:
                profit+=sell-buy
            buy=sell
        return profit