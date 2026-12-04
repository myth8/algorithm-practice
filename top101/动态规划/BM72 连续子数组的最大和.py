#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param array int整型一维数组
# @return int整型
#
class Solution:
    def FindGreatestSumOfSubArray(self, array: List[int]) -> int:
        # write code here
        if not array:
            return 0

        ans = array[0]
        last_sum = array[0]
        n = len(array)

        for i in range(1, n):
            if last_sum > 0:
                last_sum += array[i]
            else:
                last_sum = array[i]
            ans = max(ans, last_sum)

        return ans
