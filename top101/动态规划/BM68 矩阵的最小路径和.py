#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param matrix int整型二维数组 the matrix
# @return int整型
#
import sys
sys.setrecursionlimit(5000) # 放宽递归深度
class Solution:
    def minPathSum(self, matrix: List[List[int]]) -> int:
        # write code here
        from functools import cache
        m, n = len(matrix), len(matrix[0])
        @cache
        def dfs(i, j):
            if i == 0 and j == 0:
                return matrix[0][0]
            if i == 0:
                return matrix[i][j] + dfs(i, j - 1)
            if j == 0:
                return matrix[i][j] + dfs(i - 1, j)

            return matrix[i][j] + min(dfs(i - 1, j), dfs(i, j - 1))

        return dfs(m - 1, n - 1)
