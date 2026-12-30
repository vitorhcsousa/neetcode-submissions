class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        passed_vals = {}
        
        for i, v in enumerate(nums):
            diff = target - v
            if diff in passed_vals:
                return [passed_vals[diff], i]
            passed_vals[v]=i

