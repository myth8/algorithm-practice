#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
#
# @param nums int整型一维数组
# @return int整型
#
class Solution:
    # 把这道题想通了，以后遇到环形的 DP（比如环形石子合并等），你第一反应就应该是：“找个地方剪一刀，分情况讨论，化成直线来做！”
    """
    既然它们水火不容，我们干脆把它们拆开，分两种情况讨论，这样就把环形问题降维成了你最熟悉的“打家劫舍(一)”（直线问题）。
    情况一： 假设我们偷了第一家。
    那么问题就变成了：在 nums[0 : n-1] 这个不包含最后一家的数组里，求最大金额。
    情况二： 假设我们不偷第一家。
    那么问题就变成了：在 nums[1 : n] 这个不包含第一家的数组里，求最大金额。
    最后的结果，就是这两种情况求出的最大值：max(情况一, 情况二)。
    """

    def rob(self, nums: List[int]) -> int:
        # write code here
        if not nums: return 0
        n = len(nums)
        if n == 1: return nums[0]

        def rob_line(arr):
            if not arr: return 0
            m = len(arr)
            if m == 1: return arr[0]
            p1 = arr[0]
            p2 = arr[1]
            for i in range(2, m):
                cur = max(p1 + arr[i], p2)
                p1, p2 = p2, cur

            return p2

        res1 = rob_line(nums[:n - 1])
        res2 = rob_line(nums[1:])
        return max(res1, res2)
