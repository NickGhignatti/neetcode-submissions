class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        currentSum = numbers[left] + numbers[right]

        while currentSum != target:
            if currentSum < target:
                left += 1
            else:
                right -= 1
            currentSum = numbers[left] + numbers[right]

        return [left + 1, right + 1]