#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# 给定数组的最长严格上升子序列的长度。
# @param arr int整型一维数组 给定的数组
# @return int整型
#
class Solution:
    def LIS(self, arr: List[int]) -> int:
        # write code here
        if not arr:
            return 0

        n = len(arr)
        # dp[i] 表示以 arr[i] 结尾的最长严格上升子序列的长度
        dp = [1] * n
        ans = 1
        for i in range(1, n):
            for j in range(i):
                if arr[i] > arr[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
            ans = max(ans, dp[i])

        return ans
