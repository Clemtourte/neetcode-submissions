class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        vus = {}
        for i,c in enumerate(nums):
            if target - c in vus:
                return [vus[target-c],i]
            vus[c] = i