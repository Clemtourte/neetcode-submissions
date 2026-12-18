class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_values = {}
        for c in nums:
            count_values[c] = count_values.get(c,0)+1
        count_values_sorted = sorted(count_values.items(), key=lambda x: x[1], reverse = True)
        return [x[0] for x in count_values_sorted[:k]]