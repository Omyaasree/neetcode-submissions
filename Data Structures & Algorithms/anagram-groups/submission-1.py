class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        check = {}

        for i in strs:
            word = "".join(sorted(i))
            if word not in check.keys():
                check[word] = []
            check[word].append(i)

        return list(check.values())