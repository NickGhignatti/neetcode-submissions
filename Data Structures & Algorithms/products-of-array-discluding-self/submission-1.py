class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr_len = len(nums)
        right = [1] * (arr_len + 1)

        for idx in range(arr_len - 1, -1, -1):
            right[idx] = right[idx + 1] * nums[idx]

        output = [0] * arr_len
        current_mul = 1
        for i in range(arr_len):
            output[i] = current_mul * right[i+1]
            current_mul *= nums[i]
        
        return output
