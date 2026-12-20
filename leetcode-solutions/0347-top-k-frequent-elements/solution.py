class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        mapping = {}
        freqList = [[] for i in range(len(nums) + 1)]
        result = []
        for num in nums:
            mapping[num] = mapping.get(num, 0) + 1
        for num, freq in mapping.items():
            freqList[freq].append(num)
        for i in range(len(freqList) - 1, 0, -1):
            for j in freqList[i]:
                result.append(j)
                if len(result) >= k:
                    return result
