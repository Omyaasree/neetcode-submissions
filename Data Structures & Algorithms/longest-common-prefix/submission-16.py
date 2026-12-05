class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minimum = len(strs[0])

        lengths = {}
        for i in strs:
            lengths[i] = len(i)
            if len(i) < minimum:
                minimum = len(i)
        print(minimum)
        print(lengths)

        prefix = ""

        for i in range(minimum):
            check = strs[0][i]
            if all(word[i] == check for word in strs):
                prefix += check
            else:
                return prefix

        return prefix