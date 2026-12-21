class Solution:
    def isPalindrome(self, x: int) -> bool:
        string = str(x)
        if string.isdigit():
            palindrom = "".join(reversed(string))
            if string == palindrom:
                return True
        return False