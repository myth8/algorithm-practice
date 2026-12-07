#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param A string字符串
# @return int整型
#
class Solution:
    def getLongestPalindrome(self, A: str) -> int:
        # write code here
        if not A: return 0
        # 最长回文子串起始下标
        start = 0
        max_len = 0
        n = len(A)

        def expand(l, r):
            while 0 <= l and r < n and A[l] == A[r]:
                l -= 1
                r += 1

            # (r-1)-(l+1)+1=r-l-1
            return r - l - 1

        for i in range(n):
            len1 = expand(i, i)
            len2 = expand(i, i + 1)
            cur_max = max(len1, len2)
            if cur_max > max_len:
                max_len = cur_max
                start = i - (max_len - 1) // 2

        return max_len
