class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        arrLen = len(nums)
        
        nums.sort()
        triplets = set()
        
        for idx in range(arrLen):
            left = idx + 1
            right = arrLen - 1

            while left < right:
                currentSum = nums[idx] + nums[left] + nums[right]
                if currentSum == 0:
                    triplets.add((nums[idx], nums[left], nums[right]))
                    left += 1
                elif currentSum < 0:
                    left += 1
                else:
                    right -= 1
                
        return list(triplets)