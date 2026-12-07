#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param s string字符串
# @return string字符串一维数组
#
class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        # write code here
        n = len(s)
        if n < 4 or n > 12: return []

        res = []

        def dfs(start, path):
            if len(path) == 4:
                if start == n:
                    res.append('.'.join(path))
                return

            for length in range(1, 4):
                if start + length > n:
                    break
                substr = s[start:start + length]
                if length > 1 and substr[0] == '0':
                    break
                if int(substr) > 255:
                    break
                path.append(substr)
                dfs(start + length, path)
                path.pop()

        dfs(0, [])
        return res
