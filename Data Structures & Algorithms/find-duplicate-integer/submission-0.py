class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        found = [0] * len(nums)

        for num in nums:
            if found[num]:
                return num
            found[num] += 1
        
        return -1