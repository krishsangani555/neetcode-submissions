class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # make a dictionary
        # loop through each string and each char in string
        d = {}

        for i in range(0, len(strs)):
            word = [0]*26

            for j in range(0, len(strs[i])):
                char_idx = ord(strs[i][j]) - ord("a")
                word[char_idx] += 1

            key = tuple(word)

            if key not in d:
                d[key] = []

            d[key].append(strs[i])

        return list(d.values())

                



        