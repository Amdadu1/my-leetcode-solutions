class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        index_map = {}
        for idx, val in enumerate(nums):
            index_map[val] = idx
        for idx, val in enumerate(nums):
            compliment = target - nums[idx]
            if compliment in index_map and index_map[compliment] != idx:
                return [idx, index_map[compliment]]
        
