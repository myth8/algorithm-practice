#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param nums int整型一维数组
# @return int整型
#
class Solution:
    def rob(self, nums: List[int]) -> int:
        # write code here
        if not nums: return 0
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        if n > 1: dp[1] = max(nums[0], nums[1])
        for i in range(2, n):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])

        return dp[n - 1]
