#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param prices int整型一维数组
# @return int整型
#


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # write code here
        if not prices: return 0
        max_profit = 0
        for i in range(1, len(prices)):
            # 只要今天比昨天高，就把差价算进利润
            if prices[i] > prices[i - 1]:
                max_profit += prices[i] - prices[i - 1]
        return max_profit
