class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        numbers = set(nums)

        for num in numbers:
            if num - 1 not in numbers:
                streak = 1
                while num + streak in numbers:
                    streak += 1
                longest = max(longest, streak)
        
        return longest