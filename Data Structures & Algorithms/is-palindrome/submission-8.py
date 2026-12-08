class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s_new = "".join(char.lower() for char in s if char.isalpha() or char.isdigit())
        print(s_new)
        return s_new == s_new[::-1]