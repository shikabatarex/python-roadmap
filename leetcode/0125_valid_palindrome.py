class Solution:
    def isPalindrome(self, s: str) -> bool:
        symbols = []
        for i in s:
            low_i = i.lower()
            if low_i.isalnum():
                symbols.append(low_i)
        res = "".join(symbols)
        if res == res[::-1]:
            return True
        else:
            return False