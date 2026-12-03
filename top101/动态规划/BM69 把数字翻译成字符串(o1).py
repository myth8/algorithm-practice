#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# 解码
# @param nums string字符串 数字串
# @return int整型
#
class Solution:
    def solve(self, nums: str) -> int:
        # write code here
        n = len(nums)
        if n == 0:
            return 0
        # 表示前i个字符解码方案数量
        a = 1
        b = 1 if nums[0] != '0' else 0
        c = 0
        for i in range(2, n + 1):
            c = 0
            if nums[i - 1] != '0':
                c += b

            two = int(nums[i - 2:i])  # 左闭右开，本质 i-2 和 i-1
            if 10 <= two <= 26:  # 左侧是10
                c += a

            a, b = b, c
            
        # 因为如果 n == 1，循环不执行，c 是 0，但正确答案应该是 b (即判断首字母的结果)
        return b
