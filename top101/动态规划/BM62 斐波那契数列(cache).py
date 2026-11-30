#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param n int整型
# @return int整型
#
from functools import cache


class Solution:
    @cache
    def Fibonacci(self, n: int) -> int:
        if n <= 2:
            return 1
        return self.Fibonacci(n - 1) + self.Fibonacci(n - 2)
