class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        start_prefix = strs[0]
        for i in reversed(strs):
           while i.startswith(start_prefix) == False:
               start_prefix = start_prefix[:-1]
               if start_prefix == "":
                   return ""
        return start_prefix