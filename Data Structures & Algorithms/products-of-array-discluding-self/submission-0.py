class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr_len = len(nums)
        left = [1] * (arr_len + 1)
        right = [1] * (arr_len + 1)

        for idx in range(arr_len):
            left[idx + 1] = left[idx] * nums[idx]
            right[arr_len - idx - 1] = right[arr_len - idx] * nums[arr_len - idx - 1]

        output = [0] * arr_len
        for i in range(arr_len):
            output[i] = left[i] * right[i+1]
        
        return output
