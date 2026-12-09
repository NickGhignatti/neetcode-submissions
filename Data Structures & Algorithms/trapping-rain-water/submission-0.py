class Solution:
    def trap(self, height: List[int]) -> int:
        arrLen = len(height)

        contains = [0] * arrLen
        currentMax = height[0]
        for idx in range(1, arrLen - 1):
            currentMax = max(currentMax, height[idx])
            contains[idx] = currentMax - height[idx]
        
        currentMax = height[arrLen - 1]
        for idx in range(arrLen - 1, -1, -1):
            currentMax = max(currentMax, height[idx])
            currentLevel = currentMax - height[idx]
            contains[idx] = min(contains[idx], currentLevel)

        return sum(contains)