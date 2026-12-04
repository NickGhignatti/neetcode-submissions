class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        arrLen = len(heights)

        stack = []
        leftMost = [-1] * arrLen
        for idx in range(arrLen):
            while stack and heights[stack[-1]] >= heights[idx]:
                stack.pop()
            if stack:
                leftMost[idx] = stack[-1]
            stack.append(idx)
        
        stack = []
        rightMost = [arrLen] * arrLen
        for idx in range(arrLen - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[idx]:
                stack.pop()
            if stack:
                rightMost[idx] = stack[-1]
            stack.append(idx)
        
        maxArea = 0
        for idx in range(arrLen):
            leftMost[idx] += 1
            rightMost[idx] -= 1
            maxArea = max(maxArea, heights[idx] * (rightMost[idx] - leftMost[idx] + 1))
    
        return maxArea