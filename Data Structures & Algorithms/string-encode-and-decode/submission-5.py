class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for string in strs:
            out += str(len(string)) + "#" + string + " "
        print(out)
        return out

    def decode(self, s: str) -> List[str]:
        len_to_parse = -1
        out = []
        current_state = 0
        curr_number = ""
        curr_str = ""
        for c in s:
            if current_state == 0:
                if c.isnumeric():
                    curr_number += c
                elif c == "#" :
                    len_to_parse = int(curr_number)
                    current_state = 1
            else:
                if len_to_parse > 0:
                    curr_str += c
                    len_to_parse -= 1 
                else:
                    current_state = 0
                    out.append(curr_str)
                    curr_number = ""
                    curr_str = ""
        return out
