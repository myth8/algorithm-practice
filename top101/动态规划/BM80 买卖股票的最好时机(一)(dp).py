#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param prices int整型一维数组
# @return int整型
#


class Solution:
    """
    我们定义两个状态：
    dp[i][0]：第 i 天手里没有股票时的最大收益。
    dp[i][1]：第 i 天手里持有股票时的最大收益（注意：持有不等于买入，可能是昨天买的留到了今天）。
    状态转移方程：
    今天没股票（dp[i][0]）：要么昨天也没股票，今天继续休息；要么昨天有股票，今天卖掉了（赚了钱）。
    dp[i][0] = max(dp[i-1][0], dp[i-1][1] + prices[i])
    今天有股票（dp[i][1]）：要么昨天就有股票，今天继续拿着；要么今天刚买入（因为只能买卖一次，所以买入前的收益一定是 0，相当于花掉了 prices[i] 的钱）。
    dp[i][1] = max(dp[i-1][1], -prices[i])
    """

    def maxProfit(self, prices: List[int]) -> int:
        # write code here
        if not prices: return 0
        dp0 = 0
        dp1 = -prices[0]

        for i in range(1, len(prices)):
            dp0 = max(dp0, dp1 + prices[i])
            dp1 = max(dp1, -prices[i])

        return dp0
