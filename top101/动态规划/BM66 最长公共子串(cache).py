#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# longest common substring
# @param str1 string字符串 the string
# @param str2 string字符串 the string
# @return string字符串
#
class Solution:
    def LCS(self, str1: str, str2: str) -> str:
        # write code here
        m, n = len(str1), len(str2)
        from functools import cache
        @cache
        def dfs(i, j):
            if i == m or j == n or str1[i] != str2[j]:
                return 0
            return 1 + dfs(i + 1, j + 1)

        max_len = 0
        max_idx = -1
        for i in range(m):
            for j in range(n):
                cur_len = dfs(i, j)
                if cur_len > max_len:
                    max_len = cur_len
                    max_idx = i
        if max_len == 0:
            return '-1'
        return str1[max_idx:max_idx + max_len]
