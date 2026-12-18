class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        groupes = defaultdict(list)
        for words in strs:
            groupes["".join(sorted(words))].append(words)
        return list(groupes.values())
            