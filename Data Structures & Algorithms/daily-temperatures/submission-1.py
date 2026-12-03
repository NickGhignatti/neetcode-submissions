class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        arr_len = len(temperatures)
        stack = [(0, temperatures[0])]
        result = [0] * arr_len

        for i in range(1, arr_len):
            while len(stack) and temperatures[i] > stack[-1][1]:
                elem = stack.pop()
                result[elem[0]] = i - elem[0]
            stack.append((i, temperatures[i]))
        
        return result
