class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanum_str = "".join(character for character in s if character.isalnum()).lower()
        print(alphanum_str, alphanum_str[::-1])
        return alphanum_str == alphanum_str[::-1]
        