class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_s = {}
        counts_t = {}

        if len(s) != len(t):
            return False

        for i in range(0, len(s)):
            counts_s[s[i]] = counts_s.get(s[i], 0) + 1
            counts_t[t[i]] = counts_t.get(t[i], 0) + 1

        print(counts_s, counts_t)
        if counts_s == counts_t:
            return True
        else:
            return False

        # check each letter in s and track in dict how many times



        