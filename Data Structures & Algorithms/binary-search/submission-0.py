class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            n = nums[(l + r) // 2]
            if n == target:
                return (l + r) // 2
            if n > target:
                r = (l + r) // 2 - 1
            else:
                l = (l + r) // 2 + 1
            # print((l + r) // 2, l, r)
        
        return -1