#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# longest common subsequence
# @param s1 string字符串 the string
# @param s2 string字符串 the string
# @return string字符串
#


class Solution:
    def LCS(self, s1: str, s2: str) -> str:
        # write code here
        m, n = len(s1), len(s2)
        from functools import cache
        @cache
        def dfs(i, j):
            if i == m or j == n:
                return ''
            if s1[i] == s2[j]:
                return s1[i] + dfs(i + 1, j + 1)

            res1 = dfs(i + 1, j)
            res2 = dfs(i, j + 1)

            if len(res1) > len(res2):
                return res1
            elif len(res1) < len(res2):
                return res2
            else:
                return min(res1, res2)

        ans = dfs(0, 0)
        return ans if ans else '-1'
