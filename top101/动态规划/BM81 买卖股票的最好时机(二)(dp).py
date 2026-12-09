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
        dp0 = 0
        dp1 = -prices[0]

        for i in range(1, len(prices)):
            tmpdp0 = dp0
            dp0 = max(dp0, dp1 + prices[i])
            # 到了本题（可以买卖多次），因为你之前可能已经低买高卖赚过好几次钱了，你现在手里是有利润的。买一次利润是0
            # 所以，今天买入时的收益，应该是“昨天空仓的收益 - 今天的股价”。
            dp1 = max(dp1, tmpdp0 - prices[i])

        return dp0
