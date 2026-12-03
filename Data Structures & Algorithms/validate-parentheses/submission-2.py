class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        def is_input(char: str) -> bool:
            return char == "(" or char == "[" or char == "{"

        for char in s:
            if is_input(char):
                stack.append(char)
            else:
                if len(stack) <= 0:
                    return False
                if char == ")" and stack[-1] == "(":
                    stack.pop()
                elif char == "]" and stack[-1] == "[":
                    stack.pop()
                elif char == "}" and stack[-1] == "{":
                    stack.pop()
                else:
                    return False
        
        return not len(stack)