class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            keys = "".join(sorted(word))
            if keys not in groups:
                groups[keys]= []
            groups[keys].append(word)
        return list(groups.values())    