class Solution:

    def encode(self, strs: List[str]) -> str:
        string_to_return = ""

        for string in strs:
            str_len = len(string)
            string_to_return += str(str_len) + "_" + string

        return string_to_return

    def decode(self, s: str) -> List[str]:
        idx = 0
        message = []

        while idx < len(s):
            num_of_char = 0
            while idx < len(s) and s[idx].isdigit():
                num_of_char = (num_of_char * 10) + int(s[idx])
                idx += 1
            idx += 1
            message.append(s[idx:idx+num_of_char])
            idx += num_of_char
        
        return message
