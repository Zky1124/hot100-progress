class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}                       # 数值 -> 下标
        for i, x in enumerate(nums):
            if target - x in seen:      # 先查
                return [seen[target - x], i]
            seen[x] = i                 # 再存
