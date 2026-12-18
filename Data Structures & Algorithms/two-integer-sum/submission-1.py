class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_idx = {num:idx for idx, num in enumerate(nums)}

        for i, num in enumerate(nums):
            if target - num in nums_idx and i != nums_idx[target-num]:
                return [i, nums_idx[target-num]]
        
        return [-1, -1]

        