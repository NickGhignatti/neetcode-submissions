class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = min(len(s), 1)
        maxLen = right - left

        while right < len(s):
            if not s[right] in s[left:right]:
                right += 1
            else:
                left += 1
            maxLen = max(maxLen, right - left)

        return maxLen
