class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        groups_duplicate = {}
        result = []
        for index, value in enumerate(strs):
            anogram = ''.join(sorted(value))
            groups[index] = anogram
        for i, v in groups.items():
          groups_duplicate.setdefault(v, []).append(i)
        for j, jv in groups_duplicate.items():
            groups_words = []   
            for h in jv:
                groups_words.append(strs[h])
            result.append(groups_words)
        return result