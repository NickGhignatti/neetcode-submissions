class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxWater = 0

        while left < right:
            leftVal = heights[left]
            rightVal = heights[right]
            currentWater = (right - left) * min(leftVal, rightVal)
            maxWater = max(currentWater, maxWater)
            if leftVal > rightVal:
                right -= 1
            else:
                left += 1
        
        return maxWater