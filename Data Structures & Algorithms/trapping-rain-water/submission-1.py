class Solution:
    def trap(self, height: List[int]) -> int:
        arrLen = len(height) - 1
        contains = [0] * (arrLen + 1)
        
        currentMax = height[0]
        for idx in range(1, arrLen):
            currentMax = max(currentMax, height[idx])
            contains[idx] = currentMax - height[idx]
        
        currentMax = height[arrLen]
        for idx in range(arrLen, -1, -1):
            currentMax = max(currentMax, height[idx])
            currentLevel = currentMax - height[idx]
            contains[idx] = min(contains[idx], currentLevel)

        return sum(contains)