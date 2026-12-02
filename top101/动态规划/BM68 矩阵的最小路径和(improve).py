#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param matrix int整型二维数组 the matrix
# @return int整型
#
import sys

sys.setrecursionlimit(5000)  # 放宽递归深度


class Solution:
    def minPathSum(self, matrix: List[List[int]]) -> int:
        # write code here
        m, n = len(matrix), len(matrix[0])
        dp = [0] * n
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    dp[j] = matrix[0][0]
                elif i == 0:
                    dp[j] = dp[j - 1] + matrix[i][j]
                elif j == 0:
                    dp[j] = dp[j] + matrix[i][j]
                else:
                    dp[j] = min(dp[j], dp[j - 1]) + matrix[i][j]

        return dp[n - 1]
