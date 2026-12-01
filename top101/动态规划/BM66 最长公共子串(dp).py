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
        if m == 0 or n == 0: return '-1'
        dp = [0] * (n + 1)  # 表示以i为结尾的最大公共子串长度
        max_len = 0
        end_idx = -1
        for i in range(1, m + 1):
            for j in range(n, 0, -1):
                if str1[i - 1] == str2[j - 1]:
                    dp[j] = dp[j - 1] + 1
                    if dp[j] > max_len:
                        max_len = dp[j]
                        end_idx = i
                else:
                    dp[j] = 0
        if max_len == 0:
            return '-1'
        return str1[end_idx - max_len: end_idx]
