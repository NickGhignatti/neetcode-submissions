class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        elements = {}

        for num in nums:
            if not elements.get(num):
                elements[num] = 0
            elements[num] += 1
        
        return list(dict(sorted(elements.items(), key = lambda x: x[1], reverse = True)))[:k]